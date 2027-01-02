# Step 04: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 5

**How this run was done.** As with Step 03, this ran in a Claude Code cloud session on branch `claude/step-02-three-deliverables`, not in a local Claude Desktop project. The model is this session's configured Sonnet model (`claude-sonnet-5`), not picked from an app's model menu. The three deliverables were built with Python (`openpyxl`, `python-docx`, `python-pptx`) and verified by recalculating the spreadsheet in LibreOffice Calc and converting all three files to PDF to confirm they open cleanly — not the same workflow as Claude Desktop's own file-creation skills, but the output format (a real .xlsx/.docx/.pptx file in `work/claude/`) is the same.

**The figures.** Started from `copperleaf/invoices.csv`, applied the 34 "matched" payments from `step-03-first-whole-job/work/claude/payment-matches.csv`, plus three that `step-03-first-whole-job/work/my-checks.md` explains: PAY-9035, PAY-9036 and PAY-9038 (the other 5 "needs a person" payments were left unapplied), then built the aged receivables view as of Monday 2 November 2026:

- Total open: **36,878.25**
- Overdue (past due date, excluding the disputed invoice): **17,765.64**
- Not yet due: **18,028.55**
- Disputed, held separately: **1,084.06** (one invoice, INV-4199)
- Age bands: Not yet due 18,028.55 · 1-30 days 12,441.91 · 31-60 days 3,908.97 · 61-90 days 1,414.76 · Over 90 days 0.00

Two accounts have an invoice more than 30 days overdue: Harbourline Hotels Group (72 days — past the 60-day hold trigger in policy section 4.1) and Pocket Espresso Bar (37 days).

**ChatGPT run.** Not done — no ChatGPT access from this session. Transfer plan, *planned, not tested*: attach `copperleaf/invoices.csv`, `copperleaf/policies/credit-and-collections-policy.md`, and `step-03-first-whole-job/work/claude/payment-matches.csv` (or the ChatGPT-run equivalents) to a ChatGPT project, run the same four prompts (settle the figures, then the sheet, memo and slides) with `work/claude/` changed to `work/chatgpt/`, download the files, then run the same checks and compare every total.

**Second AI's review of the memo.** Also not done, for the same reason — recorded as a transfer plan in `work/memo-rounds.md`.

**Where each file would be saved:** in this session, everything was written directly into `step-04-three-deliverables/work/claude/` in the cloned repo. In Claude Desktop, the step says files are created directly in the project's folder the same way; in ChatGPT, files are made in its own workspace and must be downloaded manually into `work/chatgpt/`.

**Time:** roughly 2 hours for this run (figures, three deliverables, verifying each one, and the review round) — again faster than the 6–8 hour estimate mainly from skipping the two-app setup and reading-list overhead this run didn't need.

## Correction, 28 December 2026

Claude corrected the total from **40,048.40 to 36,878.25**, in `figures.csv`, the sheet, the memo and the slides. It now agrees with this step's "Check your answer".

The first version left out three payments whose invoices are known: PAY-9035 (part payment, 50.49), PAY-9036 (281.05 of an overpayment) and PAY-9038 (Westgate's payment for two invoices, 2,838.61). Together they are 3,170.15. **Ben should still confirm these three.**

Riverside's 495.46 (PAY-9037) stays unapplied here, because its reference names no invoice. Step 9 confirms it, and the total becomes 36,382.79.

The tag `step-02-done` still points to the first version.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 6 |
| 2 | 2 of 5 |
| 3 | 2 of 5 |
| 4 | not sent |
| **Cases 1 to 3, added up by Claude** | **7 of 16 (44%)** |

- Without AI help: not said.
- The page has a case 4, and no score was sent for it.
- What I will re-read, in my own words: *waiting for the learner.*
- No domain scores were sent, so the table below stays empty.

*Hours given above are Claude's, not the learner's.*

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 1 January 2027 (UTC). Claude had first given one thinking hint.*

- What I learned: Sheet, memo aur slides ke numbers ek hi source se hone chahiye.
- What was hard, and how I got past it: Purane aur naye totals ka farq source files se check kiya.
- What I will learn next on my own: Har jagah ek verified total use karungi.
