# Documentation standard

## Purpose and section map

This is the rulebook for writing and maintaining **every** document in this repo, including README, AGENTS files, templates and generated copies. Start with [structure](#1-structure-and-ownership), then use the [writing and evidence rules](#2-wording-and-evidence) and [review checks](#3-maintenance-check).

## 1. Structure and ownership

- Put **purpose, boundary, and section map first**, then the high-level workflow or concept, then the details.
- Group each meaningful responsibility into a few **deep modules**. Use subheadings for topics inside a module; don't scatter one responsibility across many sections.
- Keep repo-wide routing in the [README document map](../README.md#document-map). Put details in their owning document; use embedded links from higher-level documents instead of copying rules. Each file states what it owns and what it delegates.
- Preserve the heading order of both agent templates and the local agent's `When | Decision | Details` table. Put adopter-specific values in their ignored settings, not in AGENTS.md.
- Keep the numbered topics and heading order of each template when generating a private copy. Fill within topics; use `Unverified` for unknown facts and `Pending` for undecided permissions. Use `Not applicable` only when confirmed.

## 2. Wording and evidence

- Write for a first-time reader. Use short sentences and everyday words; spell out any tool label the reader needs and explain it the first time. Be highly concise without leaving out a rule, decision, step or stop condition. Use bullets for actions and tables for lookups and decisions.
- Use consistent terms and symbols. Include a short terms table for specialized labels the reader needs, linking shared terms to the canonical table below. Define document-specific terms where they are owned.
- Link each main rule, important term or factual claim to its authoritative source next to the point. Use repo-relative links (with section anchors where helpful), official references for external facts, and private evidence links only in ignored files. An unverified claim is not evidence.

### Shared terms

| Term or symbol | Meaning and owner |
| --- | --- |
| Fact / preference / permission | A verifiable statement / a choice / authorization to act. Their private home is the [preference template](../personal_preference.example.md). |
| Unverified / Pending | A fact not established / a decision or authorization not yet given. Neither grants permission. |
| Dot / Codex | The scheduled screening agent / the manually started application agent. See the [workflow](../README.md#workflow). |
| Dashboard / MCP | The private queue and source directory / the supported tool connection to it. See [dashboard data and views](dashboard.md#1-data-and-views). |
| Claim / revision / fence | A temporary right to work / the identifier for a published pair / a sequence number that blocks old writers. See the [coordination contract](dashboard.md#coordination-contract). |
| Requisition / receipt | Employer job ID / role-matched confirmation of submission. See the [application procedure](application.md). |
| `→` | Do the next step only after the preceding step's checks pass. |

## 3. Maintenance check

1. Find the owning file in the [document map](../README.md#document-map); change the rule only there. Update links and templates as needed.
2. Verify the structure, terms, embedded evidence and privacy. If a topic changes, update the template and its format checks together. Never commit a filled-in profile or private connection details.
3. Walk a new adopter through the changed prompt: check who runs it, what must already exist, how it proves success, and what to do if access is missing. Keep local previews, isolated tests and live proof distinct.
4. Run `python3 -m unittest discover -s tests` for the repo. For a filled-in local copy, also run `python3 tools/export_screening.py --check-format`. These check structure and the exporter; editorial review and [live acceptance tests](dashboard.md#isolated-acceptance-test) are separate.
