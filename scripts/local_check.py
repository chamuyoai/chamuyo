#!/usr/bin/env python3
"""Zero-server, zero-dependency local validator, updater, thin-shell builder, and OSS exporter for Chamuyo.

Runs anywhere with standard Python 3 (zero third-party packages, zero server, zero API keys).
Commands:
  python3 chamuyo/scripts/local_check.py                     # Full offline audit + routing smoke + bass-tab math
  python3 chamuyo/scripts/local_check.py --update-local      # Local flow scan + TTL memory decay + .bak backup + report
  python3 chamuyo/scripts/local_check.py --build-thin-shell <dir> [--zip <file>]
  python3 chamuyo/scripts/local_check.py --export-oss <dir> [--zip <file>]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import re
import shutil
import sys
import zipfile
from datetime import datetime, timezone
from typing import Any

ALLOWED_EXTS = {".md", ".json", ".txt", ".jsonl", ".py", ".yaml", ".yml"}
VALID_VISIBILITIES = {"oss", "non-oss"}
MAX_PHASE_WORDS = 200
SECRET_RE = re.compile(
    r"(AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z\-_]{35}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
)
DRIVE_ID_RE = re.compile(r"\b1[A-Za-z0-9_\-]{28,}\b")
STRING_BASE_MIDI = {"E": 28, "A": 33, "D": 38, "G": 43}
NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
FLAT_TO_SHARP = {"DB": "C#", "EB": "D#", "GB": "F#", "AB": "G#", "BB": "A#"}


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    meta: dict[str, Any] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            try:
                meta[k] = json.loads(v)
                continue
            except json.JSONDecodeError:
                pass
        if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
            v = v[1:-1]
        meta[k] = v
    return meta, body


def _midi_to_note(midi: int) -> str:
    return f"{NOTE_NAMES[midi % 12]}{(midi // 12) - 1}"


def _norm_note(note: str) -> str:
    m = re.match(r"^([A-Ga-g])([#b]?)(-?\d)$", note.strip())
    if not m:
        return note.strip().upper()
    letter, acc, octave = m.group(1).upper(), m.group(2), m.group(3)
    pitch = letter + acc.upper()
    if acc == "b":
        pitch = FLAT_TO_SHARP.get(letter + "B", pitch)
    return f"{pitch}{octave}"


def validate_bass_tab(tab_block: str, declared_notes: list[str] | None = None) -> dict[str, Any]:
    """Verify standard 4-string E-A-D-G bass tab fret math against declared pitch names."""
    rows: dict[str, str] = {}
    for ln in tab_block.splitlines():
        m = re.match(r"^\s*([EADG])\|(.+)\|\s*$", ln)
        if m:
            rows[m.group(1)] = m.group(2)
    if set(rows.keys()) != {"E", "A", "D", "G"}:
        return {"ok": False, "event_count": 0, "actual_notes": [], "mismatches": ["Missing E/A/D/G rows"]}

    events: list[tuple[int, str]] = []
    for s_name, body in rows.items():
        for m in re.finditer(r"(\d{1,2})", body):
            fret = int(m.group(1))
            if 0 <= fret <= 24:
                events.append((m.start(), _midi_to_note(STRING_BASE_MIDI[s_name] + fret)))
    events.sort(key=lambda x: x[0])
    actual = [n for _, n in events]
    mismatches: list[str] = []
    if declared_notes is not None:
        if len(actual) != len(declared_notes):
            mismatches.append(f"Count mismatch: tab={len(actual)} vs declared={len(declared_notes)}")
        for idx, (a, d) in enumerate(zip(actual, declared_notes)):
            if _norm_note(a) != _norm_note(d):
                mismatches.append(f"pos {idx}: tab={a} vs declared={d}")
    return {"ok": len(actual) > 0 and not mismatches, "event_count": len(actual), "actual_notes": actual, "mismatches": mismatches}


def _check_song_craft_tabs(chamuyo_root: pathlib.Path) -> dict[str, Any]:
    guide = chamuyo_root / "subskills" / "bass-practice" / "references" / "bass-riff-notation-guide.md"
    if not guide.exists():
        return {"checked": False, "ok": True, "detail": "bass-practice guide absent"}
    text = guide.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"```[^\n]*\n((?:[EADG]\|.+\|\n?){4})```", text)
    if not m:
        return {"checked": True, "ok": False, "detail": "No 4-string tab block found in bass-riff-notation-guide.md"}
    declared = ["E1", "G1", "A1", "B1", "D2", "E2", "D2", "B1", "A1", "G1"]
    res = validate_bass_tab(m.group(1), declared)
    return {"checked": True, **res}


def _routing_smoke(chamuyo_root: pathlib.Path, subskills: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Zero-dependency progressive-disclosure routing smoke check."""
    probes = [
        ("deslop this club flyer keeping the price, date, and venue intact", "deslopify"),
        ("create a 4-page cyberpunk comic issue with speech balloons and ligne claire ink", "comic-pages"),
        ("give me 5 unique writing prompts with different styles, genres, and resolutions to spark ideation", "story-sparks"),
        ("practice a 98 bpm cumbia-funk 4-string bassline with fretboard graphic, verified tab, and lyria track", "bass-practice"),
        ("how do you say squash and green beans in Argentina vs Central America?", "regional-es-en"),
        ("what is 14 times 17?", "none"),
        ("hi, what time is it in Tokyo?", "none"),
    ]
    # Keep only probes relevant to the subskills present in this pack (works for both full and OSS!)
    active_probes = [(p, exp) for p, exp in probes if exp == "none" or exp in subskills]
    stop = {"the", "and", "for", "with", "this", "that", "from", "into", "not", "use", "only", "your", "when", "new"}

    def tokenize(s: str) -> set[str]:
        return {w for w in re.findall(r"[a-z0-9áéíóúñü]+", s.lower()) if len(w) > 2 and w not in stop}

    passed = 0
    details = []
    for prompt, expected in active_probes:
        ptoks = tokenize(prompt)
        best_name = "none"
        best_score = 0.0
        for name, info in subskills.items():
            desc = info["description"]
            pos_part, _, neg_part = desc.partition("Do not use")
            pos_toks = tokenize(pos_part + " " + name.replace("-", " "))
            neg_toks = tokenize(neg_part)
            overlap = len(ptoks & pos_toks)
            penalty = len(ptoks & neg_toks)
            score = overlap - 0.75 * penalty
            if score > best_score and overlap >= 2:
                best_score = score
                best_name = name
        ok = best_name == expected
        if ok:
            passed += 1
        details.append({"prompt": prompt, "expected": expected, "predicted": best_name, "ok": ok})
    return {
        "passed": passed,
        "total": len(active_probes),
        "accuracy": round(passed / len(active_probes), 4) if active_probes else 1.0,
        "details": details,
    }


def resolve_conditional_variants(chamuyo_root: pathlib.Path, runtime_target: str) -> list[str]:
    vdir = chamuyo_root / "shared" / "phases" / "variants"
    if not vdir.exists():
        return []
    matched: list[str] = []
    target_l = runtime_target.lower()
    for p in sorted(vdir.glob("*.md")):
        meta, _ = parse_frontmatter(p.read_text(encoding="utf-8", errors="replace"))
        when = str(meta.get("when", "")).lower()
        if not when or target_l in when or (target_l == "auto" and "local" in when):
            matched.append(p.stem)
    return matched


def run_local_check(chamuyo_root: pathlib.Path, runtime_target: str = "local") -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    skill_md_files: list[str] = []
    scanned = 0
    for p in sorted(chamuyo_root.rglob("*")):
        if not p.is_file() or p.name.startswith(".") or "__pycache__" in p.parts:
            continue
        scanned += 1
        rel = str(p.relative_to(chamuyo_root))
        if p.name not in ("VERSION", "LICENSE") and p.suffix.lower() not in ALLOWED_EXTS:
            findings.append({"severity": "error", "code": "FORMAT_DEFECT", "file": rel, "detail": f"Disallowed extension {p.suffix}"})
            continue
        if p.name == "SKILL.md":
            skill_md_files.append(rel)
            if p.parent != chamuyo_root:
                findings.append({"severity": "error", "code": "NESTED_SKILL_MD", "file": rel, "detail": "Only root SKILL.md allowed; use PLAYBOOK.md inside subskills/"})
        text = p.read_text(encoding="utf-8", errors="replace")
        if SECRET_RE.search(text):
            findings.append({"severity": "error", "code": "SECRET_LEAK", "file": rel, "detail": "Potential secret detected"})
        if DRIVE_ID_RE.search(text):
            findings.append({"severity": "error", "code": "HARDCODED_DRIVE_ID", "file": rel, "detail": "Hardcoded Drive ID detected"})

    if skill_md_files != ["SKILL.md"]:
        findings.append({"severity": "error", "code": "ROOT_SKILL_MD_COUNT", "file": "SKILL.md", "detail": f"Expected exactly ['SKILL.md'], found {skill_md_files}"})

    version = (chamuyo_root / "VERSION").read_text(encoding="utf-8").strip() if (chamuyo_root / "VERSION").exists() else ""
    phase_dir = chamuyo_root / "shared" / "phases"
    known_phases: set[str] = set()
    if phase_dir.exists():
        for p in sorted(phase_dir.glob("*.md")):
            meta, body = parse_frontmatter(p.read_text(encoding="utf-8"))
            pid = meta.get("id", p.stem)
            known_phases.add(pid)
            wc = len(body.split())
            if wc > MAX_PHASE_WORDS:
                findings.append({"severity": "warn", "code": "PHASE_OVER_BUDGET", "file": str(p.relative_to(chamuyo_root)), "detail": f"{wc} words > {MAX_PHASE_WORDS}"})
            if meta.get("turn_mode") != "silent":
                findings.append({"severity": "warn", "code": "PHASE_NOT_SILENT", "file": str(p.relative_to(chamuyo_root)), "detail": f"turn_mode={meta.get('turn_mode')}"})

    subskills_dir = chamuyo_root / "subskills"
    subskills: dict[str, dict[str, Any]] = {}
    vis_counts = {"oss": 0, "non-oss": 0}
    dead_knobs = 0
    if subskills_dir.exists():
        for sdir in sorted(d for d in subskills_dir.iterdir() if d.is_dir()):
            pb = sdir / "PLAYBOOK.md"
            tm_p = sdir / "taste-matrix.json"
            if not pb.exists() or not tm_p.exists():
                findings.append({"severity": "error", "code": "MISSING_SUBSKILL_FILE", "file": sdir.name, "detail": "PLAYBOOK.md or taste-matrix.json missing"})
                continue
            raw_pb = pb.read_text(encoding="utf-8")
            meta, _ = parse_frontmatter(raw_pb)
            tm = json.loads(tm_p.read_text(encoding="utf-8"))
            vis_pb = str(meta.get("visibility", "")).strip()
            vis_tm = str(tm.get("visibility", "")).strip()
            if vis_pb not in VALID_VISIBILITIES or vis_pb != vis_tm:
                findings.append({"severity": "error", "code": "VISIBILITY_MISMATCH", "file": sdir.name, "detail": f"PLAYBOOK={vis_pb!r} vs taste-matrix={vis_tm!r}"})
            else:
                vis_counts[vis_pb] += 1
            if str(meta.get("version", "")) != version or str(tm.get("version", "")) != version:
                findings.append({"severity": "warn", "code": "VERSION_SKEW", "file": sdir.name, "detail": f"PLAYBOOK={meta.get('version')} tm={tm.get('version')} VERSION={version}"})
            for pid in meta.get("phases", []):
                if pid not in known_phases:
                    findings.append({"severity": "error", "code": "UNKNOWN_PHASE", "file": sdir.name, "detail": f"Unknown phase {pid}"})
            for knob in tm.get("knobs", {}):
                if knob not in raw_pb:
                    dead_knobs += 1
                    findings.append({"severity": "warn", "code": "DEAD_KNOB", "file": f"{sdir.name}/taste-matrix.json", "detail": f"Unreferenced knob {knob}"})
            subskills[sdir.name] = {
                "visibility": vis_pb,
                "category": meta.get("category", tm.get("category", "creative")),
                "description": str(meta.get("description", "")),
                "phases": meta.get("phases", []),
                "shared_contracts": meta.get("shared_contracts", []),
            }

    bass = _check_song_craft_tabs(chamuyo_root)
    if bass.get("checked") and not bass.get("ok"):
        findings.append({"severity": "error", "code": "BASS_TAB_MATH", "file": "subskills/bass-practice/references/bass-riff-notation-guide.md", "detail": str(bass.get("mismatches") or bass.get("detail"))})

    routing = _routing_smoke(chamuyo_root, subskills)
    if routing["accuracy"] < 1.0:
        findings.append({"severity": "warn", "code": "ROUTING_SMOKE_MISS", "file": "subskills/", "detail": f"accuracy={routing['accuracy']}"})

    errors = [f for f in findings if f["severity"] == "error"]
    warns = [f for f in findings if f["severity"] == "warn"]
    return {
        "schema": "chamuyo.local_check.v1",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "version": version,
        "runtime_target": runtime_target,
        "capability_tier": "zero-server-stdlib" if runtime_target in ("local", "compact", "auto") else "server-backed",
        "conditional_phases_used": resolve_conditional_variants(chamuyo_root, runtime_target),
        "ok": len(errors) == 0,
        "scanned_files": scanned,
        "skill_md_count": len(skill_md_files),
        "subskills_count": len(subskills),
        "visibility_counts": vis_counts,
        "phases_count": len(known_phases),
        "dead_knobs": dead_knobs,
        "bass_tab_check": bass,
        "routing_smoke": routing,
        "error_count": len(errors),
        "warn_count": len(warns),
        "findings": findings,
    }


def _decay_memory_file(path: pathlib.Path, now: datetime) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    kept: list[dict[str, Any]] = []
    evicted: list[dict[str, Any]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        try:
            row = json.loads(raw)
        except json.JSONDecodeError:
            continue
        conf = float(row.get("confidence", 0.7))
        ttl = max(1.0, float(row.get("ttl_days", 30)))
        contra = int(row.get("contra", 0))
        ts_str = str(row.get("last_reinforced_at", now.isoformat())).replace("Z", "+00:00")
        try:
            ts = datetime.fromisoformat(ts_str)
            if ts.tzinfo is None:
                ts = ts.replace(tzinfo=timezone.utc)
        except ValueError:
            ts = now
        age_days = max(0.0, (now - ts).total_seconds() / 86400.0)
        eff = round(conf * math.pow(0.5, age_days / ttl), 4)
        row["age_days"] = round(age_days, 2)
        row["effective_confidence"] = eff
        if contra >= 2:
            row["eviction_reason"] = "contradicted"
            evicted.append(row)
        elif eff < 0.15:
            row["eviction_reason"] = "decayed"
            evicted.append(row)
        else:
            kept.append(row)
    return kept, evicted


def run_local_update(chamuyo_root: pathlib.Path, chamuyazos_root: pathlib.Path, runtime_target: str = "local") -> dict[str, Any]:
    """Zero-server local maintenance: check update_mode, summarize flow signals, decay TTL memories with .bak, write report."""
    now = datetime.now(timezone.utc)
    core_tm = json.loads((chamuyo_root / "taste-matrix.json").read_text(encoding="utf-8"))
    knobs = core_tm.get("knobs", {})
    update_mode = knobs.get("update_mode", "local")
    remote_loc = knobs.get("remote_location")

    check_res = run_local_check(chamuyo_root, runtime_target=runtime_target)

    # Scan flow signals (merging legacy root-core alias -> chamuyo)
    flow_dir = chamuyazos_root / "data" / "flow"
    signals_by_skill: dict[str, int] = {}
    missed_phases: dict[str, int] = {}
    total_events = 0
    if flow_dir.exists():
        for fp in sorted(flow_dir.glob("*.jsonl")):
            for ln in fp.read_text(encoding="utf-8", errors="replace").splitlines():
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    ev = json.loads(ln)
                except json.JSONDecodeError:
                    continue
                total_events += 1
                sk = str(ev.get("skill", fp.stem))
                if sk.startswith("chamuyo-") and sk.endswith("-core"):
                    sk = "chamuyo"
                if ev.get("event") == "signal":
                    signals_by_skill[sk] = signals_by_skill.get(sk, 0) + 1
                    mp = ev.get("missed_phase")
                    if mp:
                        missed_phases[mp] = missed_phases.get(mp, 0) + 1

    deferred = update_mode == "remote" and bool(remote_loc)
    kept_total = 0
    evicted_total = 0
    backups_saved = 0
    if not deferred:
        mem_dir = chamuyazos_root / "data" / "memory"
        bak_dir = chamuyazos_root / "data" / "runs" / "backups"
        bak_dir.mkdir(parents=True, exist_ok=True)
        if mem_dir.exists():
            evicted_rows: list[dict[str, Any]] = []
            for mp in sorted(mem_dir.glob("*.jsonl")):
                if mp.name == "evicted.jsonl" or ".bak" in mp.name:
                    continue
                shutil.copy2(mp, bak_dir / f"{mp.stem}-local-update.jsonl.bak")
                backups_saved += 1
                kept, ev = _decay_memory_file(mp, now)
                mp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept), encoding="utf-8")
                kept_total += len(kept)
                evicted_total += len(ev)
                evicted_rows.extend(ev)
            if evicted_rows:
                with (mem_dir / "evicted.jsonl").open("a", encoding="utf-8") as fh:
                    for r in evicted_rows:
                        fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Report pending unclaimed inbox tasks
    pending_tasks: list[str] = []
    claims_dir = chamuyazos_root / "bus" / "claims"
    for q in ("priority", "batch"):
        qdir = chamuyazos_root / "bus" / "inbox" / q
        if qdir.exists():
            for tp in sorted(qdir.glob("*.json")):
                tid = tp.name.replace(".task.json", "").replace(".json", "")
                if not (claims_dir / f"{tid}.lock").exists():
                    pending_tasks.append(f"{q}/{tp.name}")

    report = {
        "schema": "chamuyo.local_update_report.v1",
        "generated_at": now.isoformat(),
        "runtime_target": runtime_target,
        "capability_tier": check_res["capability_tier"],
        "conditional_phases_used": check_res["conditional_phases_used"],
        "update_mode": update_mode,
        "deferred_to_remote": deferred,
        "local_check_ok": check_res["ok"],
        "flow_events_scanned": total_events,
        "signals_by_skill": signals_by_skill,
        "ready_for_maintenance": [k for k, v in sorted(signals_by_skill.items()) if v >= 5],
        "top_missed_phases": [{"phase": k, "count": v} for k, v in sorted(missed_phases.items(), key=lambda kv: -kv[1])[:5]],
        "memory_decay": {"kept": kept_total, "evicted": evicted_total, "backups_saved": backups_saved},
        "unclaimed_bus_tasks": pending_tasks,
    }
    runs_dir = chamuyazos_root / "data" / "runs"
    runs_dir.mkdir(parents=True, exist_ok=True)
    (runs_dir / "local-check-latest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def build_thin_shell(chamuyo_root: pathlib.Path, out_dir: pathlib.Path, zip_path: pathlib.Path | None = None) -> dict[str, Any]:
    """Build a scanner-safe 2-file installed shell (SKILL.md + ROUTING-INDEX.json) backed by Drive chamuyo-sync-head.json."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    version = (chamuyo_root / "VERSION").read_text(encoding="utf-8").strip()
    shutil.copy2(chamuyo_root / "SKILL.md", out_dir / "SKILL.md")

    routes = []
    for sdir in sorted(d for d in (chamuyo_root / "subskills").iterdir() if d.is_dir()):
        meta, _ = parse_frontmatter((sdir / "PLAYBOOK.md").read_text(encoding="utf-8"))
        tm = json.loads((sdir / "taste-matrix.json").read_text(encoding="utf-8"))
        routes.append({
            "name": sdir.name,
            "category": meta.get("category", tm.get("category", "creative")),
            "visibility": tm.get("visibility", "non-oss"),
            "description": meta.get("description", ""),
            "playbook": f"chamuyo/subskills/{sdir.name}/PLAYBOOK.md",
            "phases": meta.get("phases", []),
        })
    index_payload = {
        "schema": "chamuyo.thin_shell_index.v1",
        "version": version,
        "one_read_bundle": "chamuyazos/bus/chamuyo-sync-head.json",
        "subskills": routes,
    }
    (out_dir / "ROUTING-INDEX.json").write_text(json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if zip_path is not None:
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for fname in ("SKILL.md", "ROUTING-INDEX.json"):
                zf.write(out_dir / fname, f"chamuyo/{fname}")

    return {"ok": True, "files": ["SKILL.md", "ROUTING-INDEX.json"], "version": version, "zip": str(zip_path) if zip_path else None}


def export_oss_edition(chamuyo_root: pathlib.Path, out_dir: pathlib.Path, zip_path: pathlib.Path | None = None) -> dict[str, Any]:
    """Export leak-proof Public Community Edition containing ONLY visibility == 'oss' subskills."""
    version = (chamuyo_root / "VERSION").read_text(encoding="utf-8").strip()
    subskills_dir = chamuyo_root / "subskills"
    oss_skills: list[dict[str, Any]] = []
    non_oss_names: set[str] = set()

    for sdir in sorted(d for d in subskills_dir.iterdir() if d.is_dir()):
        tm = json.loads((sdir / "taste-matrix.json").read_text(encoding="utf-8"))
        meta, _ = parse_frontmatter((sdir / "PLAYBOOK.md").read_text(encoding="utf-8"))
        vis = str(tm.get("visibility", "non-oss")).strip()
        if vis == "oss":
            oss_skills.append({"name": sdir.name, "dir": sdir, "meta": meta, "tm": tm})
        else:
            non_oss_names.add(sdir.name)

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Collect transitive shared phases, contracts, rubrics, and relevant variants
    needed_phases: set[str] = {"route-skill", "runtime-tier-adapt", "explain-run"}
    needed_contracts: set[str] = {"phase-protocol.md", "output-format-guard.md", "critic-and-forgetting.md", "evolving-model-freedom.md"}
    for sk in oss_skills:
        needed_phases.update(sk["meta"].get("phases", []))
        needed_contracts.update(sk["meta"].get("shared_contracts", []))

    # Copy OSS subskills intact
    for sk in oss_skills:
        dest = out_dir / "subskills" / sk["name"]
        shutil.copytree(sk["dir"], dest)

    # Copy referenced phases (generically scrubbing any references to non-oss subskills)
    (out_dir / "shared" / "phases" / "variants").mkdir(parents=True, exist_ok=True)
    (out_dir / "shared" / "rubrics").mkdir(parents=True, exist_ok=True)

    def _scrub_non_oss(text: str) -> str:
        out = text
        for priv in sorted(non_oss_names, key=len, reverse=True):
            pat = re.escape(priv)
            out = re.sub(rf"`{pat}`\s*\+\s*", "", out)
            out = re.sub(rf",\s*and\s*`{pat}`", "", out)
            out = re.sub(rf",\s*`{pat}`", "", out)
            out = re.sub(rf"\(legacy alias `{pat}`[^)]*\)", "", out)
            out = re.sub(rf"\(`{pat}`\s*->\s*`chamuyo`\)", "", out)
            out = re.sub(rf"`{pat}`", "`chamuyo`", out)
            out = re.sub(rf"\b{pat}\b", "chamuyo", out)
        out = re.sub(r" +:", ":", out)
        out = re.sub(r"shared by `comic-pages`, `deslopify`", "shared by `comic-pages` and `deslopify`", out)
        out = re.sub(r"  +", " ", out)
        return out

    for pid in sorted(needed_phases):
        src = chamuyo_root / "shared" / "phases" / f"{pid}.md"
        if src.exists():
            (out_dir / "shared" / "phases" / f"{pid}.md").write_text(_scrub_non_oss(src.read_text(encoding="utf-8")), encoding="utf-8")

    # Copy relevant conditional variants
    for vf in sorted((chamuyo_root / "shared" / "phases" / "variants").glob("*.md")):
        vtxt = vf.read_text(encoding="utf-8")
        vmeta, _ = parse_frontmatter(vtxt)
        if vmeta.get("base_phase") in needed_phases:
            (out_dir / "shared" / "phases" / "variants" / vf.name).write_text(_scrub_non_oss(vtxt), encoding="utf-8")

    # Copy referenced shared contracts (scrubbed of non-oss subskill mentions)
    for cid in sorted(needed_contracts):
        src = chamuyo_root / "shared" / cid
        if src.exists():
            txt = _scrub_non_oss(src.read_text(encoding="utf-8"))
            (out_dir / "shared" / cid).write_text(txt, encoding="utf-8")

    # Copy rubrics ONLY for OSS subskills + meta calibration anchors
    for sk in oss_skills:
        rsrc = chamuyo_root / "shared" / "rubrics" / f"{sk['name']}.md"
        if rsrc.exists():
            (out_dir / "shared" / "rubrics" / f"{sk['name']}.md").write_text(_scrub_non_oss(rsrc.read_text(encoding="utf-8")), encoding="utf-8")
    cal = chamuyo_root / "shared" / "rubrics" / "meta-calibration-anchors.md"
    if cal.exists():
        (out_dir / "shared" / "rubrics" / "meta-calibration-anchors.md").write_text(_scrub_non_oss(cal.read_text(encoding="utf-8")), encoding="utf-8")

    # Copy VERSION, taste-matrix.json, scripts/local_check.py, and community install guides
    shutil.copy2(chamuyo_root / "VERSION", out_dir / "VERSION")
    shutil.copy2(chamuyo_root / "taste-matrix.json", out_dir / "taste-matrix.json")
    (out_dir / "scripts").mkdir(parents=True, exist_ok=True)
    shutil.copy2(pathlib.Path(__file__), out_dir / "scripts" / "local_check.py")

    (out_dir / "install").mkdir(parents=True, exist_ok=True)
    for guide in ("agent-bootstrap.md", "claude-codex-antigravity.md"):
        gsrc = chamuyo_root / "install" / guide
        if gsrc.exists():
            (out_dir / "install" / guide).write_text(_scrub_non_oss(gsrc.read_text(encoding="utf-8")), encoding="utf-8")

    # Generate OSS-only SKILL.md (SINGLE SKILL.md guarantee!)
    rows_md = "\n".join(
        f"| `{sk['name']}` | `oss` | {sk['meta'].get('description', '')} |"
        for sk in oss_skills
    )
    oss_skill_md = f"""---
name: chamuyo
version: "{version}"
status: active
edition: community-oss
role: orchestrator
turn_mode: silent
description: "Act-first open-source craft pack with 5 flagship crafts: AI-slop cleanup (deslopify), illustrated comic creation (comic-pages), 5-choice THIS + THAT writing prompts & ideation collisions (story-sparks), human bass practice with fretboard graphics & Lyria tracks (bass-practice), and non-1-to-1 regional Spanish↔English translation (regional-es-en). Skip for plain math, greetings, or clock lookups."
---
# Chamuyo — Community OSS Edition

Act-first creative craft skill running quietly in the background. Produce the full finished deliverable on Turn 1 with zero clarifying questions, zero phase dumps, and zero server dependencies.

## Operating Laws
1. **Zero-Question Act-First & Deliverable Match**: Ship actual finished work on Turn 1 (rebuilt visuals, illustrated comic pages, songs with fret-to-pitch verified bass tabs) across all attached inputs — never ask `"which one do you want first?"`.
2. **Quiet Background Execution**: Keep chat replies brief and pure deliverable. Never print internal phase names or rubric scores.
3. **Post-Wave QA & Anti-Slop Truth**: Run `post-wave-visual-qa` and `careful-subtraction-audit` silently before emitting — zero meta-text leaks, zero baked-in page numbers, zero dropped event facts, and zero pale brochure downgrades.
4. **Zero-Server Local Verification**: Run `python3 scripts/local_check.py` anytime with standard Python 3 (no API keys, no server).

## Included Open-Source Crafts (`subskills/*/PLAYBOOK.md`)
**Single-skill install guarantee:** only this root file is named `SKILL.md`. All subskills live as `subskills/<name>/PLAYBOOK.md` so host installers never complain about nested skills.

| Subskill | Visibility | Load `subskills/<name>/PLAYBOOK.md` when... |
| --- | --- | --- |
{rows_md}

## Extending Chamuyo
Add a new folder under `subskills/<your-craft>/` with `PLAYBOOK.md` (`visibility: oss`), `taste-matrix.json`, and `evals/suite.json`, then run `python3 scripts/local_check.py` to verify hygiene, routing, and phase budgets offline.
"""
    (out_dir / "SKILL.md").write_text(oss_skill_md, encoding="utf-8")

    # Generate community README.md, LICENSE, and _meta/skill-registry.md
    (out_dir / "_meta").mkdir(parents=True, exist_ok=True)
    reg_md = f"""# Chamuyo Community OSS Registry

Version `{version}` — 1 root `SKILL.md` + {len(oss_skills)} open-source subskills.

| Subskill | Version | Category | Visibility |
| --- | --- | --- | --- |
""" + "\n".join(
        f"| `{sk['name']}` | `{version}` | {sk['tm'].get('category', 'creative')} | `oss` |"
        for sk in oss_skills
    ) + "\n"
    (out_dir / "_meta" / "skill-registry.md").write_text(reg_md, encoding="utf-8")

    readme_md = f"""# Chamuyo — Community OSS Edition (`v{version}`)

An act-first, single-`SKILL.md` creative craft skill for AI agents — zero server required, zero clarifying questions, zero in-chat phase chatter.

## What's Inside (3 Flagship Open-Source Crafts)
- **`deslopify`** (`subskills/deslopify/PLAYBOOK.md`) — Forensic macro & micro AI-slop cleaner for posters, flyers, and comic pages. Keeps every real fact (venue, price, date, perks) and original mood while stripping plastic sheen, near-duplicate extras, gibberish signage, and fake AI scenery.
- **`comic-pages`** (`subskills/comic-pages/PLAYBOOK.md`) — Continuity-locked comic creation from 1–3 panel micro-scenes to 24+ page chapters. Includes kinetic reference sheets, 8–10 page parallel waves, fixed landmark/wearable state-delta locks, zero meta-text/border leaks, zero baked-in page numbers, and mandatory post-wave visual QA.
- **`bass-practice`** (`subskills/bass-practice/PLAYBOOK.md`) — Human bass practice coach: visual fretboard & 16th-note groove graphic, mathematically verified 4-string `E-A-D-G` tab, technique cues, and Lyria practice-track audio prompt.
- **`regional-es-en`** (`subskills/regional-es-en/PLAYBOOK.md`) — Non-1-to-1 Spanish ↔ English translation highlighting regional divergence for vegetables, plants, produce, and everyday terms (Argentina, Central America, Mexico, Colombia, Spain).
- **`story-sparks`** (`subskills/story-sparks/PLAYBOOK.md`) — 5 radically distinct `THIS + THAT` writing prompts, environments, narrative styles, story genres, and resolution shapes with pick-or-remix handoff into stories or `comic-pages`.

## 60-Second Install (Any Agent Host)
Point your agent (Antigravity, Claude Code, Codex CLI, Cursor, or Google Agent) at this single folder — only the root `SKILL.md` is registered, so installers never emit multi-skill bloat warnings. See `install/agent-bootstrap.md` and `install/claude-codex-antigravity.md`.

## Zero-Server Testing & Local Updating
No cloud backend or API keys needed:
```bash
python3 scripts/local_check.py                # Verify single-SKILL.md, phases, bass tab math, routing smoke
python3 scripts/local_check.py --update-local # Drain local flow signals & decay TTL memories with .bak backups
python3 scripts/local_check.py --build-thin-shell ./dist/thin-shell --zip ./dist/chamuyo-thin-shell.zip
```

## Contributing a New Craft
1. Create `subskills/<craft-name>/PLAYBOOK.md` (with `visibility: oss` and `version: "{version}"`), `taste-matrix.json`, and `evals/suite.json`.
2. Reuse atomic silent phases (`<=200` words) from `shared/phases/` or add a new one.
3. Run `python3 scripts/local_check.py` until `ok: true` with zero errors.
"""
    (out_dir / "README.md").write_text(readme_md, encoding="utf-8")

    license_txt = """MIT License

Copyright (c) 2026 Chamuyo Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    (out_dir / "LICENSE").write_text(license_txt, encoding="utf-8")
    (out_dir / "evolution-ledger.md").write_text(
        f"# Chamuyo Community OSS Evolution Ledger\n\n"
        f"- **{version}**: Public Community OSS Edition exporting {len(oss_skills)} flagship crafts "
        f"({', '.join(sk['name'] for sk in oss_skills)}) with 1 root `SKILL.md`, zero server dependencies, "
        f"post-wave visual QA, fret-to-pitch bass tab verification, and stdlib `scripts/local_check.py`.\n",
        encoding="utf-8",
    )

    # HARD LEAK AUDIT: guarantee ZERO non-oss subskills or identifiers leaked into out_dir!
    leaks: list[dict[str, str]] = []
    for f in sorted(out_dir.rglob("*")):
        if not f.is_file():
            continue
        rel = str(f.relative_to(out_dir))
        txt = f.read_text(encoding="utf-8", errors="replace")
        for priv in sorted(non_oss_names):
            if re.search(rf"\b{re.escape(priv)}\b", txt):
                leaks.append({"file": rel, "leaked_non_oss": priv})
    if leaks:
        raise RuntimeError(f"OSS export leaked non-oss subskills: {leaks}")

    # Verify exported OSS tree passes local_check itself!
    oss_check = run_local_check(out_dir, runtime_target="local")
    if not oss_check["ok"]:
        raise RuntimeError(f"OSS export failed local_check: {oss_check['findings']}")

    if zip_path is not None:
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(out_dir.rglob("*")):
                if f.is_file() and "__pycache__" not in f.parts:
                    zf.write(f, f"chamuyo/{f.relative_to(out_dir)}")

    sha = hashlib.sha256()
    for f in sorted(out_dir.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts:
            sha.update(str(f.relative_to(out_dir)).encode())
            sha.update(f.read_bytes())

    return {
        "schema": "chamuyo.oss_export.v1",
        "ok": True,
        "version": version,
        "oss_subskills": [sk["name"] for sk in oss_skills],
        "excluded_non_oss_count": len(non_oss_names),
        "leak_count": 0,
        "exported_files": sum(1 for f in out_dir.rglob("*") if f.is_file()),
        "tree_sha256": sha.hexdigest()[:16],
        "local_check_ok": oss_check["ok"],
        "out_dir": str(out_dir),
        "zip": str(zip_path) if zip_path else None,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Chamuyo zero-server local checker, updater, thin-shell builder, and OSS exporter")
    parser.add_argument("--root", default=str(pathlib.Path(__file__).resolve().parents[1]), help="Path to chamuyo/ root")
    parser.add_argument("--chamuyazos", default="", help="Path to expendable chamuyazos/ folder")
    parser.add_argument("--runtime-target", default="local", choices=("auto", "local", "compact", "server"))
    parser.add_argument("--update-local", action="store_true", help="Run zero-server flow scan + TTL memory decay + local report")
    parser.add_argument("--build-thin-shell", default="", help="Output dir for 2-file scanner-safe thin shell")
    parser.add_argument("--export-oss", default="", help="Output dir for leak-proof Public Community OSS Edition")
    parser.add_argument("--zip", default="", help="Optional .zip output path for --build-thin-shell or --export-oss")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)

    root = pathlib.Path(args.root).resolve()
    cz = pathlib.Path(args.chamuyazos).resolve() if args.chamuyazos else (root.parent / "chamuyazos")
    zp = pathlib.Path(args.zip).resolve() if args.zip else None

    if args.export_oss:
        res = export_oss_edition(root, pathlib.Path(args.export_oss).resolve(), zip_path=zp)
        print(json.dumps(res, indent=2))
        return 0 if res["ok"] else 1

    if args.build_thin_shell:
        res = build_thin_shell(root, pathlib.Path(args.build_thin_shell).resolve(), zip_path=zp)
        print(json.dumps(res, indent=2))
        return 0 if res["ok"] else 1

    if args.update_local:
        res = run_local_update(root, cz, runtime_target=args.runtime_target)
        print(json.dumps(res, indent=2))
        return 0 if res["local_check_ok"] else 1

    res = run_local_check(root, runtime_target=args.runtime_target)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        status = "PASS" if res["ok"] else "FAIL"
        print(f"Chamuyo v{res['version']} Local Check [{status}] (runtime_target={res['runtime_target']}, tier={res['capability_tier']})")
        print(f"  SKILL.md files: {res['skill_md_count']} (root only) | Subskills: {res['subskills_count']} (oss={res['visibility_counts']['oss']}, non-oss={res['visibility_counts']['non-oss']})")
        print(f"  Silent phases: {res['phases_count']} | Active variants: {', '.join(res['conditional_phases_used']) or 'none'} | Dead knobs: {res['dead_knobs']}")
        print(f"  Bass tab math: {'OK' if res['bass_tab_check']['ok'] else 'FAIL'} | Routing smoke: {res['routing_smoke']['passed']}/{res['routing_smoke']['total']} ({res['routing_smoke']['accuracy']*100:.0f}%)")
        if res["findings"]:
            for f in res["findings"]:
                print(f"  [{f['severity'].upper()}] {f['code']} ({f['file']}): {f['detail']}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
