# Move test: the Receivables Worker

> **Approved by the learner on 1 January 2027.** Asked "Move test save kar doon", they answered "haan". Claude wrote the text from the learner's changed prompt, which is in [`NOTES.md`](../NOTES.md). The learner first held it back until the Keep list's files and the app's memory had been checked. An earlier version by Claude is in this file's history.

*Written on 1 January 2027. **Confirmed** = found in a file or setting. **To verify** = nobody has checked it yet.*

**The test (4.6):** replace the vendor tomorrow. What carries across with its meaning unchanged, and what must be rebuilt? Copperleaf owns a thing if it controls its policies, versions, permissions and exports.

## 1. Keep: Copperleaf owns it

Every path below exists in the repo (confirmed by Claude, 1 January 2027).

| What | Path |
| --- | --- |
| Role Contract | `step-24-capstone/work/role-contract.md` |
| Approved policy, v4.0 | `copperleaf/policies/credit-and-collections-policy.md` |
| Five approved concepts | `step-24-capstone/work/ksor/` |
| Limits on its authority | `step-24-capstone/work/authority-envelope.md` |
| Brief | `step-24-capstone/work/brief.md` |
| Review contract | `step-24-capstone/work/review-contract.md` |
| Case file | `step-21-recurring-work/work/case-file.md` |
| Confirmed payment matches | `step-09-month-end-setup/work/month-end/corrections.csv` |
| Customer, invoice and payment files | `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv` |
| Job sheets | `step-21-recurring-work/work/jobs/` |
| Text of the two skills | `step-08-shared-worker/work/skills/`, `step-09-month-end-setup/work/month-end/skill/` |
| Run records and review | `step-24-capstone/work/runs/`, `step-24-capstone/work/review.md` |
| Governance Record | `step-22-governance/work/governance-record.md` |

**Old folder names:** the brief still gives the earlier `step-07-month-end-setup/…` path for `corrections.csv`, because the steps were renumbered after the run. `step-24-capstone/work/path-changes.md` lists the old and new names, and what to change before the next run.

## 2. Lose: it lives in the app

- Threads and chat history. Anything decided only in a chat is lost unless it was copied to a file.
- App memory. Nothing about Copperleaf would be lost: the learner looked at Claude's memory on 1 January 2027 and found nothing about it (confirmed by the learner). The contract allows only preferences there.
- Claude itself as the runtime, and its way of working directly in the folder.

## 3. Set up again

| What | Rebuild it from | Status today |
| --- | --- | --- |
| Project and its instructions | `step-20-knowledge-and-state/work/project-setup.md` | That page says "Not set up yet". **To verify** in the app |
| Knowledge in the project | The five concepts | **To verify:** whether they were ever loaded |
| Skills | The two `SKILL.md` files | Not found in this account's enabled skills. The reminder skill's approval has no date |
| Monday and new-payment triggers | The job sheets | This project has no scheduled task. Both saved runs were simulated |
| Access and permissions | The authority envelope | **To verify** in the new app |
| Approval to put customer data in the new tool | Policy 10.2: Amira approves the tool for contact names. The Governance Record proposes the same for emails | No tool is approved yet |

There is no governed door to the bank, ledger or email (DSoR), so there is none to move. People do those actions.

## 4. Has a move been tested?

**Only in part.** ChatGPT did the weekly job on 31 December 2026. Payments, open amounts and the hold result agreed with Claude's run.

- The uploaded files did not open, so the text was pasted in.
- The overdue total was 18,354.24, against 17,270.18. ChatGPT included the disputed invoice, and the brief does not say which to use.
- It was given decisions already made on Claude's run.

**Not tested there:** the project, skills and triggers. After a move, run the same job again and check it against the same review contract.

## 5. When Ben and Rosa use it too (4.10)

| | Only I use it | Ben and Rosa use it |
| --- | --- | --- |
| Who it acts for | Rosa, its owner | Still Rosa. Ben may ask, but only Rosa may widen its authority |
| Whose login it runs on | Mine | Its own, controlled by the finance team. The Monday job sheet already asks for this |
| Where it runs | My private project, which nobody else can join | A shared project or a runtime the team controls |
| Approvals | I play Rosa | Rosa approves from her own login. "Rosa here" in a chat proves nothing |
| Shared state | I remember some of it | Everyone reads the case file. Ben adds the entries |
| Who answers for it | Rosa | Still Rosa. Whoever uses a draft must check it (policy 10.4) |

**Unchanged:** the contract, records, limits and checks.

**To verify:** which plan allows sharing, who gets access, and how the worker gets its own login.
