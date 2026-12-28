# Job sheet: the Monday report

| | |
| --- | --- |
| **Purpose** | The aged-debt report, and a list of what needs a person |
| **Trigger** | Every Monday at 7:00, Copperleaf's local time |
| **Reads first** | `work/case-file.md` |
| **Then reads** | `work/brief.md` and the files it names, and `work/ksor/`. Nothing else |
| **May do** | Execute exact matches in its own folder. Recommend everything else. Draft reminders. No sending, no holds, no ledger changes (`work/authority-envelope.md`) |
| **Writes** | `work/runs/monday-report/<date>/`: the report, the matches, the drafts and the record |
| **Proposes** | New case-file entries, at the end of the report. Ben adds them |
| **Checked by** | Ben by 9:00, stage 1. Rosa by 11:00, the report and any hold |
| **Runs as** | An account the finance team controls, not one person's own |

**Done when** the report shows received, applied, unallocated, open and overdue totals, every unmatched payment has a case, and the first line names the files read and their dates.

**It stops and tells Ben when** the payments file is missing, empty or older than seven days; a total does not agree; or a file it needs is not approved.

**If it runs twice:** it checks whether today's folder already holds a report. If so, it stops and says so.

**How a failure shows:** the first line of every report is `RAN AND CHECKED`, or `STOPPED:` with the reason. A run that never starts cannot say anything, so **Ben looks for the report at 8:00 every Monday.** If it is not there, he tells Rosa and does the run by hand from `work/brief.md`.

## Review contract

| | |
| --- | --- |
| **Checked** | Totals, stages, holds, and that each open case is carried forward |
| **Evidence** | The record, with files and dates. A reason and a policy section on every row |
| **Success** | Applied plus unallocated equals received. Ledger open minus applied equals still open. The overdue total matches a separate add-up. No paid or disputed invoice has a reminder. All 11 cases appear or are closed with a reason |
| **Stops it** | The cases listed above |
