# Role Contract, the detail

Part of the [Role Contract](role-contract.md), which stays on one page. If the two ever disagree, the contract wins, and Rosa is told. Approval by Rosa: pending.

## Words

- **Payment problem:** any payment that does not agree with one open invoice on payer, invoice and amount: unmatched, unreferenced, part-paid, overpaid, duplicated, or covering several invoices.
- **Exact match:** payer, invoice and amount all agree.
- **Newly on the hold list:** not on the last run's saved list.

## What to draft at each stage (5.1)

The worker drafts for the highest stage an invoice has reached.

| Days overdue | What it prepares |
| --- | --- |
| 7 | A friendly reminder |
| 21 | A second reminder, with a statement of the account |
| 35 | A call note for Ben, not an email |
| 45 | A final notice, which Rosa signs and sends (11) |
| Past the hold rule (4.1) | A hold recommendation |

If no earlier reminder is on record, the draft says so at the top. Ben decides whether to start at an earlier stage.

## What a hold recommendation shows (4.1, 4.3)

- The oldest invoice, its due date and its days overdue.
- The balance, and the limit from `customers.csv`.
- Which trigger is met: an invoice more than 60 days overdue, or a balance more than 10 percent over the limit.
- That Amira must be told the same day, if the limit is above 10,000.

Ben proposes the hold and Rosa approves it.

## Records and emails

- **Corrections:** a row counts only if it names who confirmed it and the date. It settles which invoice a payment belongs to. It never changes the ledger, and never sets a credit limit (3.2).
- **Customer emails:** the person who starts the run gives the worker the email as a file. It has no inbox.
- **Data it may see** (10.1, 10.2): never bank details. Before the worker gets an email, a person takes them out and replaces contact names with the account number.
- **History:** a **record of reminders sent** and a **dispute log** do not exist yet. Until they do, the worker asks Ben for both at the start of a run, and writes "history not checked" on the output if it gets no answer.
- **Files:** the ledger, customer list, payments (`payments-week-NN.csv`) and policy are in `copperleaf/`. `corrections.csv` is in `step-09-month-end-setup/work/month-end/`.

## Who does what after the worker

| Case | First | Then |
| --- | --- | --- |
| Payment problem | Ben contacts the customer within 5 working days (8.2) | |
| Overpayment to refund | Ben proposes (11) | Rosa approves (8.3) |
| Hold | Ben proposes (4.3) | Rosa approves (4.3) |
| Change of bank details, accounts email address or refund destination | Ben calls back on the number on file (9.2) | Rosa approves (9.3) |
| Credit note or write-off | The people named in 6.3, 7.2 and 11 | |
| Reminder | Ben checks the latest ledger and payments again, then sends it | A final notice goes to Rosa, who signs and sends it (11) |

## Runtime

Effort for each job is in step 1's `model-choices.md`.

## Open questions
- How will its matching and report outputs be checked against a trusted baseline over time, once Rosa trusts it enough to check less often?
- Should any of its weekly jobs move from person-started to a real schedule, and if so, who reviews each run and when?
- Should escalations also reach Ben and Rosa somewhere they check without opening the app?
- Should it run on one AI vendor's surface by default, given Copperleaf uses two different ones in this bootcamp, and what would moving it cost later?
- **Has Amira approved this AI tool for contact names (10.2)?** No file says so. Until Amira does, contact names stay out.
- **Hold at 60 days, or more than 60?** Policy 4.1 says more than 60, and the table in 5.1 says 60. Rosa decides. Until then the worker uses 4.1, and marks any account at exactly 60 days for Rosa.
- **Who keeps the record of reminders sent and the dispute log, and where?**
- **Where are the approved reminder templates (5.2)?** They are not in Copperleaf's files.
- **Who may confirm a row in `corrections.csv`?** Rosa confirmed the only one so far.
- **Whose public holidays count for "first working day"?** No file names a country.
- **Who takes Rosa's escalations, and who approves, when Rosa is away** (the learner asked for this on 31 December 2026), and what happens if nobody starts Monday's run?
