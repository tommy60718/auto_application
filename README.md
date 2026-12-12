# Screening + Application Starter

## Purpose and boundary

Set up your own internship pipeline: **Dot screens on a schedule, and you start Codex when you want to apply.** This starter contains no live account, database, or automation. Start with the workflow and document map, then use the [setup prompts](#setup-prompts) and [maintenance checks](#maintain-and-share).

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
| [Dashboard contract](docs/dashboard.md) · [Connection template](local.example/connection.example.md) | Data, write coordination and acceptance tests · ignored `local/connection.md` contents. |

## Setup prompts

Clone the repo and open its folder in Codex. Paste the prompts **in order** and advance only after each step passes. The third prompt goes in **your Dot chat**. See [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) and [ChatGPT scheduled tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt).

### 1. Codex: personalize your preferences and sources

> Read AGENTS.md and docs/documentation.md. Copy personal_preference.example.md to ignored personal_preference.md. Use its numbered topics as the interview outline, asking me short batches of questions in that order and reusing verified answers. Fill under the existing headings; keep the purpose/section map, terms table, heading order, and export markers exactly as in the template. Do not combine topics, change heading names, or guess. Keep evidence links private and leave unknown facts Unverified and undecided permissions Pending. Ask me which entries from config/sources.example.json to use and which to add or remove; save the approved catalog to local/sources.json. Create local/connection.md from local.example/connection.example.md without changing its headings. Fill only the allowed screening fields from the confirmations, run python3 tools/export_screening.py --check-format, then run python3 tools/export_screening.py, and show me the safe preview for approval. If any required screening answer is missing, stop before export and tell me what's missing. Do not publish, schedule or apply in this step.

### 2. Codex: build and test a private Dashboard

> Read docs/dashboard.md, local/connection.md and my approved local/sources.json. Ask me only for decisions needed to set up my own private ChatGPT Site with D1, authenticated Site MCP and separate test and production datasets. Use the supported Sites workflow to build the Dashboard and Sources tab. Connect local Codex and verify Dot can reach the same connector. Run the isolated acceptance tests with synthetic data. After I approve, seed production and publish/read back my approved screening copy per screening/PUBLISHER.md. Fill the existing connection template fields; follow docs/documentation.md. If either writer or a required capability is unavailable, report the exact blocker. Do not enable the schedule or submit anything.

### 3. Dot: test and enable scheduled screening

Replace the two bracketed fields using your **private** connection file. Do not paste passwords, codes or the private preference document.

> Set up scheduled screening in Dot cloud for [SITE URL] using [CONNECTOR NAME]. Ask me for the schedule, IANA time zone, alert destination and any missing access. Read the published screening instruction/policy pair and approved catalog. Follow those instructions, including protected tabs and coverage reporting. Run one isolated test first. Enable the confirmed schedule only after the trigger, access, safe writes and read-back are verified. Check the first scheduled run without my Mac; tell me what passed and what was blocked. Screening must not apply.

### 4. Codex: manually run applications

> Work my authorized application queue. Start with AGENTS.md; follow docs/application.md and the confirmed facts and permissions in personal_preference.md. Stop when no authorized step remains actionable. Report confirmed submissions and remaining actions separately.

### 5. Codex: maintain or customize later

> Make this change: [CHANGE]. Read docs/documentation.md and find the owning file in the README document map. Ask only for missing decisions. If editing my profile or connection, preserve the corresponding template's exact headings, terms table and boundaries. Run the format and privacy checks. If approved screening rules changed, follow screening/PUBLISHER.md and report synchronized or pending. Change the catalog or schedule only when included in my request. Do not apply as part of maintenance.

## Maintain and share

- Follow the [documentation standard](docs/documentation.md) for every edit and generated copy. Run its tests before sharing. A passing local check does not replace the [live acceptance tests](docs/dashboard.md#isolated-acceptance-test).
- Share only tracked starter files. Never share the filled profile, `local/`, credentials, browser profiles or live queue.
