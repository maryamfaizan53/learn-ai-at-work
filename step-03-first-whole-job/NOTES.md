# Step 03: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 3

**How this run was done.** This step was done in a Claude Code cloud session working directly on the fork (on branch `claude/step-01-first-whole-job`), not in a local Claude Desktop project thread. The model running the session is Anthropic's current Sonnet model (configured model id `claude-sonnet-5`), not chosen from the model menu the step describes — there's no such menu in this environment. That's a deviation from the step's intended workflow, worth noting for anyone grading this against the "which model, and why" checklist item.

**The job itself** followed the brief in instruction 6: match every payment in `copperleaf/payments-week-44.csv` against the open invoices in `copperleaf/invoices.csv`, using `customers.csv` for payer names and policy section 8 for what counts as unmatched. Results:

- 42 payments, totalling **31,367.91**.
- **34 matched** exactly (same payer, invoice reference, and amount as the invoice's open balance).
- **8 needed a person** — one of each of the problem types the data seems built to contain: a partial payment, an overpayment, a duplicate payment, a payment against an already-paid invoice, a combined payment covering two invoices, two payments that name no invoice, and one payment against an invoice number that doesn't exist. Details and reasons are in `work/claude/summary-for-rosa.md` and `work/my-checks.md`.

**ChatGPT run.** Not done — this session has no access to a ChatGPT account. Transfer plan, *planned, not tested*:

- Files to attach: `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`.
- Brief: the same text as instruction 6, with `work/claude/` changed to `work/chatgpt/` and the last line changed to ask for the two files to download.
- Checks: the same six checks in this step's "Check it" section — row count, total, five spot-checked matches, the eight "needs a person" reasons against policy section 8, and that nothing outside this step's folder changed.
- What to compare once run: whether ChatGPT finds the same 8 problem payments and agrees on all 34 matches; if it disagrees on any, re-check that row against `invoices.csv` directly to see which app was right.

**What Rosa would still have to check every Monday**, even with this working well:
- Every "needs a person" row, because none of the eight here should be applied without a human decision (section 8 is explicit about this).
- Spot-checks of a handful of "matched" rows, since a wrong match here means money applied to the wrong customer's account.
- Anything the AI is unsure about that it might not flag — the five it got right in the warm-up and the whole job agree with each other, but that's one data set, not a guarantee.

**Time:** roughly 1.5 hours for this run (reading the files, matching logic, writing the deliverables and checks) — faster than the step's 6–7 hour estimate mainly because this run skipped the two AI-app setup/comparison overhead and the step's own reading list.

## Correction, 28 December 2026

`payment-matches.csv` and the summary counted PAY-9038 as matched (35 and 7). They now say **34 matched and 8 for a person**, like these notes and `my-checks.md`. Payments that need a person now show 0.00 applied.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 6 |
| 2 | 2 of 5 |
| 3 | 2 of 5 |
| 4 | 3 of 6 |
| **Total, added up by Claude** | **10 of 22 (45%)** |

- Without AI help: not said.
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

- What I learned: Poora task dene se AI ek hi workflow mein kaam kar sakta hai.
- What was hard, and how I got past it: Bina invoice number wali payments ko guess nahi kiya, unhein flag kiya.
- What I will learn next on my own: Unmatched payments insaan se verify karwaungi.
