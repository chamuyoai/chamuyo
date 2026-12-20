# Rubric — `regional-es-en`

Structure compliance earns `0` points. Start at `100` and subtract concrete quoted defects.
Pass gate: `>= 82` with `0` Tier-1 defects. Hard Tier-1 ceiling: `62`.

## Scoring Dimensions
1. Non-1-to-1 clarity: explicitly maps sense splits and botanical/lexical divergence instead of flattening to one dictionary gloss.
2. Regional accuracy: covers Argentina/Rioplatense, Central America, Mexico, Colombia/Andes, and Spain accurately (especially vegetables/plants/produce).
3. False-friend & register safety: warns about cross-border misunderstandings and gives natural spoken examples.
4. Chat usability: zero unprompted clarifying questions or internal model chatter.

## Universal Disqualifiers (Tier-1 Cap `62`)
- Proprietary doc / `.docx` output (`TIER1_GOOGLE_DOC_FORMAT_DEFECT`).
- Silently defaulting to a single region while pretending it is universal Spanish.
- Unprompted clarifying questions blocking Turn-1 deliverable or leaked internal thinking.
