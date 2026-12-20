# Shared Contract — Plain-Text Output Format Guard

**Layer Justification**: *Owns* strict plain UTF-8 format hygiene across every skill and companion artifact. *Failure prevented*: silent auto-conversion to proprietary cloud docs (`TIER1_GOOGLE_DOC_FORMAT_DEFECT`) and corrupted double extensions.

## Allowed Formats
Only plain UTF-8 text files: `.md`, `.json`, `.txt`, `.jsonl`, and `.py` (for deterministic scripts under `scripts/`).

## Hard Bans (`TIER1_GOOGLE_DOC_FORMAT_DEFECT`, ceiling `62/100`)
- Never emit or upload `application/vnd.google-apps.document` or extensionless proprietary docs.
- Never write `.docx`, `.doc`, `.pdf` stubs masquerading as text specs, or double extensions (`.md.docx`).
- When syncing markdown/text to external object stores or cloud drives, specify explicit non-converting MIME types (`application/octet-stream` or `text/markdown; charset=utf-8` verified post-upload; `application/json` for JSON) and reject any response whose stored MIME starts with `application/vnd.google-apps.`.

## Pre-Flight Check
Before completing any file-writing task, verify filename extension, UTF-8 encoding, and absence of legacy `DEFECT_GDOC_` artifacts.
