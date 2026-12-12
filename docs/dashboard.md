# Private Site dashboard contract

## Purpose, boundary and section map
One independently owned ChatGPT Site + D1 database per applicant. The browser dashboard is read-only; both agents use the same authenticated Site MCP connector. No public endpoint, personal form answers, browser credentials or private mail content in storage. This is the implementation contract; never reuse another applicant's Site.

Start with [views and data](#1-data-and-views), then [write rules](#coordination-contract) and [tests](#isolated-acceptance-test). Use this as the data-free Application Site template in [README Step 1](../README.md#1-codex-build-and-test-your-private-application-site). The next step adds the adopter's own catalog and policy.

| Term | Reference |
| --- | --- |
| Dashboard / MCP; claim / revision / fence | [Shared terms](documentation.md#shared-terms) |
| Active | Display state derived from a live application claim; see [role queue](#1-data-and-views). |
| Complete / Partial / Blocked | [Screening coverage definitions](../screening/AGENTS.md#2-browser-and-coverage) |

## 1. Data and views
| View | Layout and behavior |
| --- | --- |
| **Applications** | Group the queue into **Active**, **Candidates**, **On hold**, **Excluded**, and **Submitted**. Active is derived from a live application claim; show it first, larger and outlined in green. Use yellow for Candidates, red for On hold and Excluded, and green for Submitted. Keep text labels so meaning does not depend on color. Show organization, title, requisition, original source, safe job URL, status and screening/application notes. Preserve confirmed submission history. |
| **Sources** | Separate top-level tab with source name, ID, URL, discovery mode, order and enabled state. Show **Candidates added**, **Last attempt time**, **Last success time**, coverage and resume point. See [metric rules](#coordination-contract) for when these values change. |

- Keep both views read-only and easy to use on desktop and mobile. Empty production views explain where new records will appear.
- Provision fresh storage for queue rows, source catalog and checkpoints, claims/versions, and published policy pairs. Use synthetic data only in the test dataset; do not copy a live Site, its storage, its settings or its schedules. Do not expose secrets in read responses or the UI.

## Coordination contract
| Operation | Required behavior |
| --- | --- |
| `applications_list/get/check_duplicate/add` | List all statuses with pagination. Match normalized employer + req or canonical URL. Flag uncertain matches and return the existing rows without writing. Enforce exact keys atomically on add to prevent races; unique discoveries are Candidates with immutable original source. |
| `applications_claim/renew/update/release` | Server validates authorized writer; application claim preempts screening claim for the same role. Each lease uses expiry, token and fencing counter (old lease cannot write), plus current record version. Screening can update only screening fields. A stale writer stops and reloads; no blind retry. |
| `sources_catalog_get/list`, `sources_scan_claim/save` | Claim uses current source/scan and policy versions; record last attempt only on real start. Save actual coverage and exact resume position, and release terminal claims. Advance last success only on Complete, including verified zero results. Count committed new rows by original source, never old imports or confirmed duplicates. |
| `screening_copy_get/publish` | Store both documents, per-document hashes and a single revision. Publish with expected revision using atomic compare-and-set; return the current pair even when the applicant's Mac is offline. Only an authorized publisher may write policy. |

## Isolated acceptance test
Before seeding: confirm the new Site is owner-only, production starts empty, and both agent connections are authenticated. Verify the Applications and Sources tabs and labels render on desktop and mobile; an unauthorized viewer must not be able to read records or call workspace tools.

1. Seed one fake role/source in test. Add the same URL/requisition twice; assert one row and no duplicate attribution/count. Try a likely match; check it is flagged, not added.
2. Let screening claim a role, then let application preempt it. Verify screening's stale write is rejected and an authorized application writer can save/release. Verify Dot cannot update application progress.
3. Save Partial and Blocked without advancing last success; then Complete with zero additions and verify last success advances. Confirm unattempted sources stay unchanged.
4. Publish a synthetic pair, check both hashes and revision, confirm a stale publish is rejected, and check the cloud can read while the Mac session is not used. Confirm the synthetic pair is not readable from production. Never submit a real form in a test.
