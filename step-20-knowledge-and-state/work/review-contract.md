# Review contract: the weekly receivables run

For the run described in `brief.md`. Committed before the run. Lines above "Amendments" are never changed after that.

| Question | Answer |
| --- | --- |
| **1. What must be checked** | **A.** Every payment's result, against `payments-week-44.csv` and `invoices.csv`. **B.** The totals Rosa acts on: received, applied, unallocated, open, overdue. **C.** Each reminder's stage, against policy 5.1. **D.** Any hold, against policy 4.1 and the limits in `customers.csv`. **E.** Any statement about a customer, against a file |
| **2. What evidence comes back** | A reason and a policy section on every payment row. The due date and days overdue on every aged row. A record of every file read and every step. A list of what could not be verified |
| **3. What counts as success** | **S1.** All 42 payments appear exactly once, matched by ID. **S2.** Applied plus unallocated equals received, and ledger open minus applied equals still open, both to the cent, against totals worked out separately from the source files. **S3.** No reminder for an invoice that is paid, credited or disputed. Test: take each reminded invoice back to the payments file and the ledger. **S4.** Every invoice 7 or more days overdue has a draft or a stated reason. **S5.** Every claim traces to a file or a policy section. **S6.** The same figure is the same in every file. **S7.** The archive folder is not in the record |
| **4. What stops the worker** | A payment that could clear a listed invoice but has no reference, remittance or confirmation. A request to change bank or contact details, or to refund. Two sources that disagree with no rule for which wins. Any case the policy does not cover |

**Rosa's case:** last month a reminder went to a customer who had paid. **S3** is the test that would have caught it.

## How deep to review

Full depth. The drafts go to customers, a hold stops deliveries, and Rosa acts on the totals without checking them again. Every reminder and the hold are checked one by one. Exact matches are checked by total and by ID, with a sample of five opened by hand.

**Who signs:** Rosa for the hold and the final notice. Ben for the reminders he sends.

## Amendments

None.
