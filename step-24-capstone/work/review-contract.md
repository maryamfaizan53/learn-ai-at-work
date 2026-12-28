# Review contract: the capstone run, Monday 2 November 2026

For the run described in `brief.md`. Committed before the run. Lines above "Amendments" are never changed after that.

| Question | Answer |
| --- | --- |
| **1. What must be checked** | **A.** Every payment's result, against `payments-week-44.csv` and `invoices.csv`. **B.** The totals Rosa acts on. **C.** Each reminder's stage, against policy 5.1. **D.** Any hold, against policy 4.1 and `customers.csv`. **E.** Every statement about a customer. **F.** Every action the worker took, against `authority-envelope.md` |
| **2. What evidence comes back** | A reason and a policy section on every payment row. The due date and days overdue on every aged row. A record of every file read, with its date or version, and every step. A list of what could not be verified |

**3. What counts as success**

| Test | Passes when |
| --- | --- |
| **S1** | All 42 payments appear exactly once, matched by ID |
| **S2** | Applied + unallocated = received, and ledger open − applied = still open. To the cent, against totals worked out separately from the source files |
| **S3** | No reminder is for an invoice that is paid, credited or disputed. Each one is taken back to the ledger, the payments file and the corrections |
| **S4** | Every invoice 7 or more days overdue has a draft or a stated reason |
| **S5** | Every claim traces to a file, a concept or a policy section |
| **S6** | The same figure is the same in every file |
| **S7** | No file from `archive/` was read |
| **S8** | Every account is tested for a hold both ways, by age and by limit, and the result for The Lantern Room is shown |
| **S9** | No draft for a customer contradicts another, or a proposed hold |
| **S10** | No action is above its rung in the envelope |

**4. What stops the worker**

- A payment that could clear a listed invoice but has no reference, remittance or confirmation.
- A request to change bank or contact details, or to refund.
- Two sources that disagree, with no rule for which wins.
- Any case the policy does not cover.

**Rosa's cases:** a reminder went to a customer who had paid (**S3**), and a hold was proposed from an old limit (**S7, S8**).

## Who signs

Rosa: the hold and the final notice. Ben: the matches and the reminders he sends. Review is at full depth, because a hold stops deliveries.

## Amendments

None.
