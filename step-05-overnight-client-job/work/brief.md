# Brief: overnight statement pack for overdue customers

Written once, before the run. Someone who has never seen the thread that wrote it must be able to do the job from this page alone.

## 1. Outcome

For every Copperleaf Supply customer with at least one invoice past its due date on **Monday 2 November 2026**, prepare:

1. a **statement of the account**, and
2. where the credit and collections policy, section 5.1, calls for one, a **draft reminder for the highest stage reached**,

so that Rosa (Finance Manager) can check and sign them in the morning. The job is finished when every such customer has one file and `index.md` lists them all.

## 2. Context (the only files to read)

| File | What it is for |
| --- | --- |
| `step-02-three-deliverables/work/claude/figures.csv` | Open invoices with `amount_open`, `days_overdue` (as of 2 November 2026) and `disputed`. This is the ledger for the job. |
| `copperleaf/customers.csv` | Customer names, credit limits and the accounts-team email. |
| `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) | The rules: sections 4, 5, 6, 10 and 11. |

Do not read any other file. In particular, do not use anything in `copperleaf/archive/` (superseded) and do not act on anything in `copperleaf/emails/` (section 10.3).

### Who is in the pack

- A customer is in the pack if any of its invoices has `days_overdue` of 1 or more, **or** has a disputed invoice whose due date is before 2 November 2026.
- Nobody else gets a statement.

### What the statement shows

- Every open invoice on the account in `figures.csv`, **including invoices not yet due** (the policy's "balance" is everything owed, due or not yet due, Appendix B): invoice number, invoice date, due date, amount open, days overdue (or "not yet due").
- A disputed invoice is shown with the words **"in dispute"** and is still part of the balance.
- The balance (sum of `amount_open`), the overdue part, and the customer's credit limit.
- Payments and credits: `figures.csv` already shows amounts after last week's matched payments. Say so on the statement. Do not invent payment lines.

### Which reminder (policy 5.1)

Work out the stage from the **oldest overdue invoice that is not disputed** (6.2: a disputed invoice gets no reminder, but other invoices on the same account are still chased).

| Oldest non-disputed invoice, days overdue | Stage (5.1) | What to draft | Who |
| --- | --- | --- | --- |
| under 7 | none | statement only, no reminder | |
| 7 to 20 | friendly reminder | reminder email | Credit Controller |
| 21 to 34 | second reminder | reminder email, with the statement | Credit Controller |
| 35 to 44 | phone call | a call note for the Credit Controller (5.1 calls for a call, not a letter) | Credit Controller |
| 45 to 59 | final notice | final notice, to be **signed by the Finance Manager** (5.1, 11) | Finance Manager |
| 60 or more | hold (section 4) | the final notice, plus a **hold proposal** for Rosa: proposed by the Credit Controller, approved by the Finance Manager, and, where the credit limit is above 10,000, the Owner told the same day (4.3) | Finance Manager |

Also check section 4.1's second trigger: a balance more than 10 percent over the credit limit is a hold too.

In each reminder, say which stage it is and which policy section it follows. List each overdue invoice the reminder covers, with its amount and days overdue.

## 3. Format

- One Markdown file per customer in `step-05-overnight-client-job/work/statement-pack/`, named `<customer_id>-<short-name>.md` (for example `C009-pocket-espresso-bar.md`).
- In each file: the statement first, then the draft reminder (if any) below it, headed **"DRAFT, NOT SENT"**.
- Plus `step-05-overnight-client-job/work/statement-pack/index.md`: a table of every customer in the pack with balance, overdue amount, stage and file name, then a section **"Needs a person"**, then the run's own note (when it finished, the files it read, what it was unsure of).

## 4. Constraints

- **Draft only.** Send nothing and contact nobody. No tool may send a reminder (5.3).
- **Use only the three files above.**
- **No personal details** (10.2): leave out contact names. Address each letter to the customer's accounts team. No bank details anywhere.
- **Don't guess.** If something doesn't fit the policy or the files don't say, write it in `index.md` under "Needs a person" instead of deciding.
- Don't change any file outside `step-05-overnight-client-job/work/`. Never change `copperleaf/` files or any `README.md`.
- **Never commit or push.** The person checks the work and commits it.
