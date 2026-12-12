# Mac screening-copy publisher

## Purpose, boundary and section map

Publish only the [Dot instructions](AGENTS.md) and the marked fields in the [preference template](../personal_preference.example.md#screening-export-fields) as filled and approved by the user. The private master stays local. Start with [capture and publish](#1-capture-publish-and-verify) and use [recovery](#2-triggers-and-recovery) if needed.

| Term | Reference |
| --- | --- |
| Revision | [Shared terms](../docs/documentation.md#shared-terms) |
| Compare-and-set | Write only if the current revision still matches the one read. See [dashboard contract](../docs/dashboard.md#coordination-contract). |
| Content hash | A fingerprint used to verify exact published text. See [exporter](../tools/export_screening.py). |

## 1. Capture, publish and verify

1. With Python 3.9+ installed (use `py -3` on Windows if `python3` is unavailable), run `python3 tools/export_screening.py --check-format`, then `python3 tools/export_screening.py`. Review the generated `local/screening-package.json`: no résumé, private form answers, contact info, secrets or private mail.
2. At initial setup, after approval, import the adopter's approved local source catalog through the [catalog operation](../docs/dashboard.md#coordination-contract) and verify its exact keys. Read the intended private Site's policy head and confirm dataset and expected revision. A failed read is not revision zero. If both content hashes match, do nothing; otherwise publish them together using compare-and-set.
3. Read back both hashes and the active revision. Recapture if local files changed during publication. Verify Dot can read the pair without the Mac.

## 2. Triggers and recovery

- Run after an authorized edit to screening instructions or published fields. Private-only edits do not require cloud publication; catalog changes use the separate [catalog operations](../docs/dashboard.md#coordination-contract).
- If verification fails or a revision conflicts, preserve the last known good pair, report synchronization pending, and reload before retrying. Never upload the full master.
