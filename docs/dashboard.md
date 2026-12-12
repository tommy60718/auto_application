# Private Site dashboard contract

## Purpose, boundary and section map
One independently owned ChatGPT Site + D1 database per applicant. The browser dashboard is read-only; both agents use the same authenticated Site MCP connector. No public endpoint, personal form answers, browser credentials or private mail content in storage. This is the implementation contract; never reuse another applicant's Site.

Start with [views and data](#1-data-and-views), then [write rules](#coordination-contract) and [tests](#isolated-acceptance-test). The [README setup prompts](../README.md#setup-prompts) guide deployment.

| Term | Reference |
| --- | --- |
| Dashboard / MCP; claim / revision / fence | [Shared terms](documentation.md#shared-terms) |
| Active | Display state derived from a live application claim; see [role queue](#1-data-and-views). |
| Complete / Partial / Blocked | [Screening coverage definitions](../screening/AGENTS.md#2-browser-and-coverage) |

## 1. Data and views
- Role queue: Active (derived while application claim held), Candidates, On hold, Excluded, Submitted. Preserve confirmed submission history. Show organization, title, requisition, source, safe job URL, status, and screening/application notes.
- Separate Sources tab: configurable ID, URL, discovery mode, order, enabled state, cumulative Candidates added, Last attempt, Last success, coverage status and resume point.
- Store source directory and scan checkpoints, queue rows, leases/versions, and published policy pairs. Isolate explicitly synthetic test data from production. Do not expose secrets in read responses or UI.

## Coordination contract
| Operation | Required behavior |
| --- | --- |
| `applications_list/get/check_duplicate/add` | List all statuses with pagination. Match normalized employer + req or canonical URL. Flag uncertain matches and return the existing rows without writing. Enforce exact keys atomically on add to prevent races; unique discoveries are Candidates with immutable original source. |
| `applications_claim/renew/update/release` | Server validates authorized writer; application claim preempts screening claim for the same role. Each lease uses expiry, token and fencing counter (old lease cannot write), plus current record version. Screening can update only screening fields. A stale writer stops and reloads; no blind retry. |
| `sources_catalog_get/list`, `sources_scan_claim/save` | Claim uses current source/scan and policy versions; record last attempt only on real start. Save actual coverage and exact resume position, and release terminal claims. Advance last success only on Complete, including verified zero results. Count committed new rows by original source, never old imports or confirmed duplicates. |
| `screening_copy_get/publish` | Store both documents, per-document hashes and a single revision. Publish with expected revision using atomic compare-and-set; return the current pair even when the applicant's Mac is offline. Only an authorized publisher may write policy. |

## Isolated acceptance test
1. Seed one fake role/source in test. Add the same URL/requisition twice; assert one row and no duplicate attribution/count. Try a likely match; check it is flagged, not added.
2. Let screening claim a role, then let application preempt it. Verify screening's stale write is rejected and an authorized application writer can save/release. Verify Dot cannot update application progress.
3. Save Partial and Blocked without advancing last success; then Complete with zero additions and verify last success advances. Confirm unattempted sources stay unchanged.
4. Publish a synthetic pair, check both hashes and revision, confirm a stale publish is rejected, and check the cloud can read while the Mac session is not used. Confirm the private Site, separate Sources view, and isolated synthetic dataset. Never submit a real form in a test.
