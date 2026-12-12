# Screening + Application Starter

Give this repo to another applicant. They customize their own criteria and connect **their own private Dashboard**. Use **Dot** for scheduled screening and **local Codex** for manual application runs. No production account, database, or automation is bundled.

```text
Your Mac → approved screening rules → private ChatGPT Site + D1 ← Dot schedule
                                              ↑                    finds roles
                                  local Codex, started by you
                                  claims, applies, verifies
```

## Document map

| File | Owns |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Local Codex entry point. |
| [personal_preference.example.md](personal_preference.example.md) | Template for ignored `personal_preference.md`, the applicant's facts, preferences and permissions. Only the marked subset can go to Dot. |
| [screening/AGENTS.md](screening/AGENTS.md) · [publisher](screening/PUBLISHER.md) | Dot's workflow and how to publish its revision. |
| [sources seed](config/sources.example.json) | 37 public seed sources, including LinkedIn, Handshake, Jobright and Gmail. The adopter chooses their own approved list. |
| [dashboard contract](docs/dashboard.md) · [application procedure](docs/application.md) | Shared data, write coordination and local execution. |
| [connection example](local.example/connection.example.md) | Checklist for the adopter's ignored `local/connection.md`. |

## Setup prompts

Unpack or clone this repo, then open its folder in Codex. Paste each prompt **in order**, answer Codex's questions, and advance only when that step's checks pass. A Dot can screen with the Mac off once its tools and cloud policy have been verified. Codex applications remain manually started.

### 1. Codex: personalize the profile and sources

> Start with README.md and AGENTS.md. Interview me in short batches for every applicable field in personal_preference.example.md. Ask about role priorities and exclusions, region and dates, education and verified work authorization, résumé/evidence paths, and separate application permissions. Never infer an unknown fact or ask me to paste a password. Ask which entries in config/sources.example.json I want to approve and which to add or remove. Write the confirmed answers to ignored personal_preference.md and my approved sources to local/sources.json. Create local/connection.md from the example. Run the screening exporter, show me only the safe exported criteria, and ask me to review them. Do not publish, schedule, or apply yet.

### 2. Codex: provision a private Dashboard and test it

> Read docs/dashboard.md and my approved local/sources.json. Ask for the one decision you need to provision my own private ChatGPT Site with D1, authenticated Site MCP, and separate test and production datasets. Build the Dashboard and a separate Sources tab to the contract; never use another applicant's deployment, credentials, or data. Use the supported Sites build and publish workflow. Connect local Codex and verify that my Dot can reach the same connector through my account. Run every isolated acceptance test with synthetic data and report what passed. Only after I approve, seed my production catalog and publish/read back my approved screening copy using screening/PUBLISHER.md. Save safe connection details in local/connection.md. If private Site/D1/MCP capability or either writer is missing, stop and explain the exact blocker. Do not enable the schedule or submit anything.

### 3. Dot: create and test the schedule

Paste this one in your **Dot chat**, not in local Codex. Copy your own Site URL and connector name from the connection checklist. Keep passwords, codes and the private preferences file out of the prompt.

> Set up automated screening in Dot cloud using my private Dashboard at [SITE URL] and [CONNECTOR NAME]. Ask me for my IANA time zone, screening hours, days, destination for alerts, and missing platform access. Read the published screening/AGENTS.md and exported policy through the connector; use my approved catalog, not a hard-coded source count. Use Dot cloud Chrome and the Gmail connector; protect my signed-in tabs. First run one isolated test and report coverage and any blockers. Enable the confirmed schedule only once the test proves the trigger, tool access, safe writes and read-back. Check the first real scheduled run without my Mac session. Notify me only about genuine new candidates or new actionable blockers. Screening does not apply or alter application status.

Example schedule: every three hours in the evening/overnight at **15:00, 18:00, 21:00, 00:00, 03:00, 06:00** in your chosen time zone. Confirm weekdays/weekends and the after-midnight behavior.

### 4. Codex: manually work the application queue

> Run my application queue from AGENTS.md and docs/application.md. Follow my verified personal_preference.md and its permissions. Work only actionable roles in my private Dashboard. Verify employer confirmation before marking Submitted, checkpoint anything blocked, and continue until no authorized step is actionable. Report confirmed submissions and remaining actions separately.

### 5. Codex: update preferences later

> Ask only what is needed to clarify this change: [CHANGE]. Update the correct file under the document map. If the screening subset or Dot instructions changed, build, publish and verify the new pair under screening/PUBLISHER.md; otherwise keep the cloud copy unchanged. Verify no private facts were exported. If the approved catalog or schedule changed, update only that independently confirmed configuration. Report synchronized versus pending; do not apply during maintenance.

## Verify before sharing

- Run `python3 -m unittest discover -s tests`. This checks the local template/exporter, not a live deployment. Run the [isolated tests](docs/dashboard.md#isolated-acceptance-test) in the adopter's Site before production.
- Share a clean copy of tracked files only. Don't share `personal_preference.md`, `local/`, browser profiles, cloud data, or credentials. Do not alter the owner's existing Site.
- Further reading: [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [ChatGPT scheduled tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt) · [D1 database](https://developers.cloudflare.com/d1/).
