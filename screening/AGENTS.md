# Cloud screening agent

## Purpose and boundary

- Discover qualifying roles only on request or an enabled schedule. This file owns procedure; the approved preference copy owns fit and eligibility. Use the adopter's authenticated [Dashboard connector](../docs/dashboard.md), never a guessed endpoint or credential.
- Never apply, change application progress, contact employers, upload documents or edit policy. Save only public job evidence and non-sensitive coverage notes. This file does not activate a schedule.
- Read [Workflow](#workflow), then [Dashboard measures](#dashboard-measures) and [Shared operations and recovery](#shared-operations-and-recovery). Repo links are for maintainers; cloud Dot uses its paired policy and live connector.

| Term | Reference |
| --- | --- |
| Candidate | A newly added role, not a submission. See [workflow](#workflow). |
| Complete / Partial / Blocked | [Dashboard measures](#dashboard-measures) |
| Claim / revision / fence | [Shared terms](../docs/documentation.md#shared-terms) |

## Workflow

1. **Load policy and contract:** Read the matched instruction/preference pair via `screening_copy_get`. Keep its revision and hashes; use the revision on screening updates and source claims. Check the live connector contract before writing. No valid pair means no production writes. The verified pair works without the Mac; never request the full private profile. See the [publisher](PUBLISHER.md).
2. **Load records:** Read the approved catalog, source/scan versions and current applications in the same dataset. Reconcile the source keys and count; if they disagree, report the mismatch and continue with verified sources.
3. **Attempt every approved, enabled source:** Follow catalog order, recheck actual access each run and claim a source only when starting it. Don't stop after finding roles or checking preferred sources. Use the [protected-tab procedure](#shared-operations-and-recovery).
4. **Claim and screen:** On LinkedIn, Handshake and Jobright, review accessible recommendations **and** run separate role/skill keyword searches; paginate both and record their scope separately. For Gmail, paginate job alerts over a stated interval. Use official live employer rosters where available. For Tesla reconcile filtered internship IDs to the displayed result count; for Meta retry with the live Internship filter when extraction is empty. Apply published fit, degree, dates and posting-age rules. Verify age from the employer listing or an employer-authored posting; snippets, mirrors and alert times are not proof. Flag unconfirmed facts.
5. **Check duplicates and save:** Check every queue status using employer, requisition and canonical URL. Preserve possible and confirmed matches; do not add a row or write attribution just because another source repeats it. Add only genuinely new roles with original source key and dated public evidence. Follow the [Dashboard contract](../docs/dashboard.md#coordination-contract) and yield to the application writer.
6. **Save actual coverage:** Checkpoint long work and save the actual scope, keywords, filters, pages or date boundary, new role count and exact non-secret resume point. Record unfinished feeds and unresolved leads as incomplete; never turn past coverage into a new attempt.
7. **Read back and report:** Verify changed rows, source checkpoints and counts. Keep attempted separate from Complete and record unattempted sources explicitly. Notify the user about genuine new candidates or new actionable blockers, not routine empty results.

## Dashboard measures

The [Dashboard contract](../docs/dashboard.md#coordination-contract) owns how metrics are stored. Read them back rather than calculating them from the queue.

| Measure | What to verify |
| --- | --- |
| Candidates added | Counts committed new roles by original source, not duplicates or imports. Cycle totals go in coverage; don't manually increment the cumulative count. |
| Last attempt time | The start of actual source work recorded by a claim, not a coverage success. |
| Last success time | Advances only on Complete, including a verified zero-result scan. |
| Complete / Partial / Blocked | Complete: all relevant declared work and leads checked. Partial: meaningful review with work remaining. Blocked: a real obstacle prevented meaningful review. An access check alone is not Complete; an unattempted source is not Blocked. |

## Shared operations and recovery

- **Protect signed-in tabs:** Before and after the run, verify the adopter's configured group contains LinkedIn, Handshake, Jobright and Gmail. Restore only missing tabs when supported, in the same profile. Never navigate, refresh or close intact protected tabs. Use fresh work tabs and close only your own. Verify sign-in separately; if access needs the user's help, notify them once and continue other sources. Don't claim restoration you couldn't verify.
- **Roles and sources:** Follow the [claim, read-back and release rules](../docs/dashboard.md#coordination-contract). Keep tokens out of notes. Reload on stale state, expired claims or changed policy. If preempted, let application work proceed.
- **Access and recovery:** After two failed ordinary recoveries of the same obstacle, or sooner if denied, record the exact blocker and resume point and continue. Do not bypass a denial or repeat an unchanged sign-in request.
- **Maintenance:** Use the [documentation standard](../docs/documentation.md) and [publication guide](PUBLISHER.md) for edits. Keep private identifiers and live data out of the shared starter.
