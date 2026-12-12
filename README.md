# Screening + Application Starter

## Purpose and boundary

Set up your own internship pipeline: **Dot screens on a schedule, and you start Codex when you want to apply.** This starter includes an offline [Site layout](site/index.html), not a hosted dashboard, live account, database or schedule. Each adopter makes their own. Start with the workflow and document map, then use the [setup prompts](#setup-prompts) and [maintenance checks](#maintain-and-share).

## Workflow

```text
Your approved screening rules → Private Dashboard ← Dot (scheduled screening)
                                       ↑
                              Codex (you start applications)
```

| Term | Reference |
| --- | --- |
| Dot / Codex; Dashboard / MCP; `→` | [Shared terms](docs/documentation.md#shared-terms) |
| D1 | The database behind the private Site; see [Cloudflare D1](https://developers.cloudflare.com/d1/). |

### Document map

| File | Owns |
| --- | --- |
| [Documentation standard](docs/documentation.md) | Format, shared terms, evidence, privacy and maintenance checks for **all** documents. |
| [Local AGENTS.md](AGENTS.md) · [Application guide](docs/application.md) | Local agent's reading order · application steps and recovery. |
| [Screening AGENTS.md](screening/AGENTS.md) · [Publication guide](screening/PUBLISHER.md) | Dot's screening workflow · how to publish and verify its rules. |
| [Personal preference template](personal_preference.example.md) | Numbered topics for ignored `personal_preference.md`: screening rules, application facts and permissions, evidence. |
| [Source seed](config/sources.example.json) | Starter source list; the adopter's approved copy is `local/sources.json`. |
| [Dashboard contract](docs/dashboard.md) · [Site layout](site/index.html) · [Connection template](local.example/connection.example.md) | Backend rules and tests · offline visual reference · ignored `local/connection.md` contents. |

## Setup prompts

Clone the repo and open its folder in Codex. **Build your private Site first → personalize your rules and sources → test and enable Dot → start applications when ready.** Paste the prompts in order. Step 3 goes in **your Dot chat**. For Sites availability, see [OpenAI’s Sites guide](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites). An account without Sites can still preview the layout and prepare a local profile, but cannot run this hosted workflow.

### 1. Codex: build and test your private Application Site

> Read AGENTS.md and docs/dashboard.md. Check whether your built-in **Sites** tool is available in this session. If it is, use it to build and privately publish my dashboard, using site/index.html as the design reference and docs/dashboard.md as the backend and test contract. Verify the local Codex checks and save results using local.example/connection.example.md. If only installation or sign-in is missing, give me that exact step and resume the same Site afterward. If Sites or a required capability is unavailable, show the local reference, tell me what is missing, and don't switch to external hosting. Leave production empty.

### 2. Codex: personalize and publish your rules and sources

> Read docs/documentation.md, personal_preference.example.md and config/sources.example.json. Interview me in short batches in template order. Keep the exact heading order, terms table and export markers; create the ignored profile and approved catalog without guessing. Run the checks in screening/PUBLISHER.md and show me the safe preview. After I approve it, use only the verified connection from Step 1 to seed and publish; read both back. If the connection is pending, prepare the files locally and stop before publishing. Do not schedule or apply.

### 3. Dot: test and enable scheduled screening

In **your Dot chat**, replace the bracketed fields using your ignored connection file. Keep the [Dot checks](docs/dashboard.md#dot-checks-before-recurring-screening-step-3) handy. Do not paste credentials or your private profile.

> Connect to my private Site [SITE URL] using [CONNECTOR NAME]. Verify that you can read the published screening pair and catalog from Dot cloud. Read the “Dot checks before recurring screening” section of docs/dashboard.md. If you cannot open it, ask me to paste just that public section. Ask for my time zone, schedule and alert destination, then test the schedule as described there. Only enable recurring screening after the checks pass. Follow the published screening instructions; don't apply. Tell me what passed and which access still needs my help.

### 4. Codex: manually run applications

> Start from AGENTS.md and work only my authorized queue. Follow docs/application.md and the confirmed facts and permissions in personal_preference.md. Stop when no authorized step remains actionable. Report confirmed submissions separately from unresolved roles. If the shared queue cannot be verified, do not submit.

### 5. Codex: maintain or customize later

> Make this change: [CHANGE]. Start with docs/documentation.md and edit only the owning source in the README document map. Preserve the template structure, terms and evidence links. Run the format and privacy checks. If screening rules changed, follow screening/PUBLISHER.md and report the verified revision or blocker. Keep unrelated catalog, schedule and application state unchanged.

## Maintain and share

- Follow the [documentation standard](docs/documentation.md) for every edit and generated copy. Run its tests before sharing. A passing local check does not replace the [live acceptance tests](docs/dashboard.md#isolated-acceptance-test).
- Share only tracked starter files. Never share the filled profile, `local/`, credentials, browser profiles or live queue.
