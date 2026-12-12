# Application run guide

## Purpose, boundary and section map

Codex owns role preparation, submission and reconciliation when the user starts a run. This guide does not define the user's facts or permissions. Follow [the run sequence](#1-prepare-and-submit) then [reconcile and recover](#2-reconcile-recover-and-report).

| Term | Reference |
| --- | --- |
| Requisition / receipt; claim | [Shared terms](documentation.md#shared-terms) |
| Candidates / On hold / Submitted | [Queue states](dashboard.md#1-data-and-views) |
| Pending-submit checkpoint | A saved record of what was verified and what is about to be submitted. See [step 3](#1-prepare-and-submit). |

## 1. Prepare and submit

1. **Read → select → claim.** Read the request, the [private preference topics](../personal_preference.example.md) as filled by the user, the [connection settings](../local.example/connection.example.md) as configured, and all queue pages. Recheck the live employer posting, eligibility, caps and duplicates. Claim the role as the application writer per the [Dashboard contract](dashboard.md#coordination-contract). Start with Candidates newest-first, then resumable On hold. Never reapply to Submitted.
2. **Fill the form.** Use the official portal and only verified answers and authorized files. Use a clearly matching account via trusted browser autofill; focus the credential field to surface it if needed. If authorized, create an account with the browser's generated-password flow, save it there and verify only the relevant email. Never expose credentials or codes. Do not guess, make false declarations or bypass human-only gates. Follow employer terms, including assessment rules.
3. **Check → checkpoint → submit.** Before submitting, verify the role, authorization, uploads and final answers. Write and read back the pending-submit checkpoint. Submit only within the user's confirmed permission.

## 2. Reconcile, recover and report

- **Confirmed:** verify a role-matched receipt before setting Submitted. If uncertain after Submit, reconcile with the portal before any retry; an empty inbox is not proof of failure.
- **Blocked:** save On hold with role link, last good step, submit state, blocker, next action and owner. After two failed ordinary recovery attempts, or earlier if denied, move on. Preserve handoff tabs and release the claim. If the shared queue is unavailable, pause external application actions.
- **Done:** stop when no authorized step remains actionable. Report confirmed submissions separately from unresolved roles and human actions.
