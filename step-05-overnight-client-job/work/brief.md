# Brief: overnight statement pack

**Outcome:** for every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where section 5.1 of the policy calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

**Context:** open invoices and days overdue are in `step-02-three-deliverables/work/claude/figures.csv`. Customer names are in `copperleaf/customers.csv`. Use `copperleaf/policies/credit-and-collections-policy.md` section 5.1 for the reminder schedule (7/21/35/45/60 days). Leave disputed invoices out of reminders (6.2) but show them on the statement marked "in dispute". The 45-day final notice is signed by the Finance Manager (5.1, 11). A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3).

**Format:** one Markdown file per customer in `work/statement-pack/`, named `<customer_id>-<short-name>.md`, with the statement first and the draft reminder (if any) below it, marked "DRAFT, NOT SENT". Plus `work/statement-pack/index.md`, a table of every customer in the pack, balance, stage and file name.

**Constraints:** draft only; send nothing and contact nobody. Use only the files named above. Leave out contact names (policy 10.2). Anything that doesn't fit the policy goes under "Needs a person" in `index.md`, not guessed. Never commit or push.
