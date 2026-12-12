# Private Site dashboard contract

## Purpose, boundary and section map
One independently owned ChatGPT Site + D1 database per applicant. The browser dashboard is read-only; both agents use the same authenticated Site MCP connector. No public endpoint, personal form answers, browser credentials or private mail content in storage. This is the implementation contract; never reuse another applicant's Site.

Start with [build and connect](#build-and-connect), [views and data](#1-data-and-views), then [write rules](#coordination-contract) and [tests](#isolated-acceptance-test). Use this as the data-free Application Site template in [README Step 1](../README.md#1-codex-build-and-test-your-private-application-site). The next step adds the adopter's own catalog and policy.

| Term | Reference |
| --- | --- |
| Dashboard / MCP; claim / revision / fence | [Shared terms](documentation.md#shared-terms) |
| Active | Display state derived from a live application claim; see [role queue](#1-data-and-views). |
| Complete / Partial / Blocked | [Screening coverage definitions](../screening/AGENTS.md#dashboard-measures) |

## Build and connect

| Gate | Action and proof |
| --- | --- |
| Find Sites | Use the native **Sites** feature if this Codex session exposes it. Read its available skill/tool guidance for building and publishing. Do not assume the plugin is available on every account or in every chat. See the [OpenAI Sites guide](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites). |
| Build and publish privately | Use [site/index.html](../site/index.html) as the visual reference. Open it locally to compare the layout; its five fake rows and sample source are not production data. Build a server-backed Site with fresh [D1 storage](https://developers.cloudflare.com/d1/) and the Site tool interface below. Verify owner-only access. A static preview alone does not pass. Ask before choosing anything that costs money. |
| Connect local Codex | Publish first so Sites can create its private plugin. Discover that exact plugin from the published Site. If it is not loaded, show the install/connect card when available, or have the owner open **Plugins → Personal → Created by you** and select that Site's plugin. Start a new Codex chat if the connected tools still aren't visible. Verify with a real read call against test and empty production. Do not run a separate MCP registration or invent endpoints. |
| Save the result | Create the ignored connection checklist from its [template](../local.example/connection.example.md) without changing its headings. Record the exact published Site URL, plugin name, dataset labels, and tests or blockers. Keep secrets out of both the repo and the prompts. Dot proves its own access later in the owner's Dot chat, not from local Codex. |

## 1. Data and views
| View | Layout and behavior |
| --- | --- |
| **Applications** | Group the queue into **Active**, **Candidates**, **On hold**, **Excluded**, and **Submitted**. Active is derived from a live application claim; show it first, larger and outlined in green. Use yellow for Candidates, red for On hold and Excluded, and green for Submitted. Keep text labels so meaning does not depend on color. Show organization, title, requisition, original source, safe job URL, status and screening/application notes. Preserve confirmed submission history. |
| **Source directory** | Separate top-level tab with source name, ID, URL, discovery mode, order and enabled state. Show **Candidates added**, **Last attempt time**, **Last success time**, coverage and resume point. See [metric rules](#coordination-contract) for when these values change. |

- Match the [offline layout](../site/index.html): green-on-off-white header, view-only banner, tabs, overview and searchable queue, plus the screening preferences card. Stack cards on small screens. Use real counts, loading, empty and error states; don't use sample results as a fallback. Both views are read-only.
- Provision fresh storage for queue rows, source catalog and checkpoints, claims/versions, and published policy pairs. Use synthetic data only in the test dataset; do not copy a live Site, its storage, its settings or its schedules. Do not expose secrets in read responses or the UI.

## Coordination contract
| Operation | Required behavior |
| --- | --- |
| `applications_list/get/check_duplicate/add` | List all statuses with pagination. Match normalized employer + req or canonical URL. Flag uncertain matches and return the existing rows without writing. Enforce exact keys atomically on add to prevent races; unique discoveries are Candidates with immutable original source. |
| `applications_claim/renew/update/release` | Server validates authorized writer; application claim preempts screening claim for the same role. Each lease uses expiry, token and fencing counter (old lease cannot write), plus current record version. Screening can update only screening fields. A stale writer stops and reloads; no blind retry. |
| `sources_catalog_import/get`, `sources_list`, `sources_scan_claim/save` | Authorized setup or maintenance imports an approved catalog; read back exactly the approved keys. Claim uses current source/scan and policy versions; record last attempt only on real start. Save actual coverage and exact resume position, and release terminal claims. Advance last success only on Complete, including verified zero results. Count committed new rows by original source, never old imports or confirmed duplicates. |
| `screening_copy_get/publish` | Store both documents, per-document hashes and a single revision. Publish with expected revision using atomic compare-and-set; return the current pair even when the applicant's Mac is offline. Only an authorized publisher may write policy. |

- Enforce dataset and write scopes on the server using verified identity or separately scoped credentials delivered through a supported secure setup; never put credentials in a prompt. Follow the native Sites tool instructions for identity and tool setup. In particular, a caller typing a different writer label must not gain rights. If the host cannot provide or securely bind distinct write roles, report that blocker; don't turn on unattended writes. Use atomic database changes for claims and duplicates; see [D1 batch operations](https://developers.cloudflare.com/d1/worker-api/d1-database/#batch).
- Read API arguments from the deployed tool list rather than guessing them. Exact tool names may have a plugin prefix. No access check may expose tokens or private user inputs.

## Isolated acceptance test

### Codex checks before real data (Step 1)

1. Verify owner-only access, empty production, both tabs at desktop and mobile sizes, and the actual plugin read path. A signed-out viewer must not be able to read records. Test denied operations with a supported test identity or fixture, not another real account.
2. In test only, add a fake role/source. Repeat exact and possible-duplicate adds; verify no second row or attribution write. Let the application writer take over a screening claim and verify that stale and wrongly scoped writes are rejected.
3. Save Partial, Blocked, then Complete with zero additions. Verify that only Complete advances Last success. Verify that unattempted sources don't change.
4. Publish a fake policy pair and read back both hashes. Reject a stale revision. Confirm that fake rows, counters and rules never appear in production. No real forms, job records or account emails are needed. Report any check you could not actually run.

### Dot checks before recurring screening (Step 3)

1. In your own Dot chat, use the Site's private plugin, installed and enabled for your account. Verify real read calls for the approved production catalog and policy. Verify read and permitted screening writes in test and reject application-progress updates. Use only cloud-side tools.
2. Run one isolated scheduled check with fake test data. Confirm the trigger actually fired, the Mac was not used, and Dot read back its test write. Only then enable the confirmed recurring schedule and verify its first run. Record exact coverage and mark inaccessible individual job sources honestly. Do not enable if the Site connection, approved production policy, isolation or safe-write checks fail. See [Dot computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps) and [scheduled tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt).
