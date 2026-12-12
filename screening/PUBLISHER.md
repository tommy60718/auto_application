# Publish the screening copy

## Purpose and boundary
Publish only [screening instructions](AGENTS.md) and the explicitly approved screening fields in [personal preferences](../personal_preference.example.md). The Mac's private master stays local. Publish after authorized screening edits; use the last verified cloud copy offline.

## Workflow
1. Run `python3 tools/export_screening.py` from the repo. It creates `local/screening-package.json` with the payload and per-document hashes. Review it before publishing: no résumé, form answers, contact info, secrets, or private email.
2. Connect to the user's private Site, read the current policy head and confirm the dataset and expected revision. A failed read is not revision zero. If both content hashes already match, no-op. Otherwise publish the pair as one revision using compare-and-set (write only if the revision still matches).
3. Read back and compare both hashes and the active revision; recapture local files if modified during publication. Verify Dot can read the pair without the Mac. On error or conflict stop, preserve the last good copy, and report synchronization pending. Never upload the full master.
