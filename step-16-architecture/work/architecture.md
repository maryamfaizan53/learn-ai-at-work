# What the Receivables Worker is made of

As it is today, 28 December 2026. **Rented** means the vendor controls it. **Owned** means Copperleaf controls its rules, versions, permissions and exports, wherever it is stored.

| Layer | Verb | What it is at Copperleaf today | Where it lives | Rented or owned |
| --- | --- | --- | --- | --- |
| Channels | Connect | Chat threads that Rosa and Ben open. No email or team chat is wired in | The AI app | Rented |
| Runtime | Executes | The app that reads files, runs the arithmetic and writes drafts | The AI vendor's service | Rented |
| Memory | Remembers | Nothing the worker may rely on. The contract allows no memory outside files. What your own app has saved still needs a look | The AI app's memory setting | Rented, so no rule may live there |
| KSoR | Knows | One approved policy, version 4.0, with an owner, approver and dates. Not yet split into concepts (step 20) | `copperleaf/policies/credit-and-collections-policy.md` | Owned |
| SSoR | Tracks | A beginning only: one confirmed allocation. No case file for each matter | `step-09-month-end-setup/work/month-end/corrections.csv` | Owned, but mostly missing |
| DSoR | Acts | **Does not exist.** The worker writes files. People act on the bank, the ledger and email themselves | Nowhere | Must be owned when it is built |

The worker itself is not a seventh layer. It is the role in `role-contract.md`, carried out through these six.

## KSoR: every copy of the rules in the repo

| Copy | What it is | Risk |
| --- | --- | --- |
| `copperleaf/policies/credit-and-collections-policy.md` v4.0 | **The one that wins** (policy 1.3) | None: owner, approver, effective and review dates are all stated |
| Policy Appendix A | Old rules, marked "do not apply" | An AI can quote an old rule from it |
| `copperleaf/archive/credit-limits-2025.csv` | Old limits and 45-day terms | Nothing in the file says it is out of date. Step 23 shows the damage |
| `step-02-markdown/work/credit-policy-summary.md` | One-page summary of v4.0. It says the full policy wins | Goes stale when the policy changes |
| `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` | Repeats the five reminder stages | Goes stale if a stage changes |
| `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` and `build_report.py` | Repeat the matching and hold rules | Had drifted from the policy. Fixed on 28 December 2026. See below |
| Your Claude project's instructions | Written in step 05, outside the repo | Check them yourself |

**One copy had already drifted.** Policy 4.1 says a hold needs an invoice *more than* 60 days overdue. The month-end script and skill used 60 days *or more*. It changed nothing this week, because no invoice is exactly 60 days overdue. Both were fixed on 28 December 2026.

## Memory: what it may keep

- **May keep:** preferences, such as "Rosa likes the hold list first", and where files are.
- **May not keep:** any limit, term, stage, approval or customer balance.
- **If memory and the policy disagree, the policy wins,** and the memory is corrected or deleted.

## SSoR: where the work stands

| Question | Answered today by | Gap |
| --- | --- | --- |
| Was PAY-9037 confirmed? | `corrections.csv`: confirmed by Rosa for INV-4220 | Step 09's test says the customer confirmed. It does not say who called or on what number |
| Is INV-4199 in dispute? | `invoices.csv` says "Disputed", and email 02 gives the reason | No record that it was logged within 2 working days (6.1) or of the credit note's progress |
| Was a final notice sent for INV-4141? | Nothing | No history of reminders at all |

## DSoR: the door it acts through

Today the worker cannot act on the bank, the ledger or a mailbox in the way the contract describes it, because it only writes files. That is a missing tool, which protects Copperleaf, but it is not a governed door. A real one would read the ledger itself, check that the person approving has the authority, take the approval from that person's own login, refuse a repeat, and keep the evidence.
