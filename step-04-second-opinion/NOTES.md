# Step 04: Notes

## What this step is about, in plain words

Copperleaf's bank wants a one-page summary of what Copperleaf's customers owe before it renews the overdraft. Rosa will sign it, so a wrong number would be a false statement to a lender. This step follows Nisha's method from the book's Case 1: write down what "good" means first (the goal and grading guide), let the AI draft and then grade the draft in a few short rounds, get a second opinion from a different AI, and finish with a person checking every single figure against the files. The lesson is that each reviewer catches different things, and only the human check can honestly say "this number is right".

## What was built

All in `work/`:

- `goal.md`: the goal and a five-criterion grading guide (1 not yet, 2 meets, 3 exceeds), written before any drafting, with the stopping rule.
- `bank-summary.md`: the final one-page summary. Total owed **40,048.40**; overdue **19,442.38** (1-30 days 12,722.96, 31-60 days 5,304.66, 61-90 days 1,414.76, over 90 days 0.00); not yet due 19,521.96; disputed 1,084.06 held separately; largest exposure Harbourline Hotels Group at 10,211.79 (25.5% of the total, 41% of its 25,000 limit, oldest invoice 72 days overdue, which meets the policy's 60-day hold trigger). It also says that eight week-44 payments (5,583.37) are still unallocated and not deducted.
- `rounds.md`: two rounds of grading. Round 1 graded two criteria at 2; round 2 brought every criterion to at least 2, so the rounds stopped.
- `fact-check.md`: all 17 figures and 9 policy claims, each with its source and a re-computed result. The "Checked by" line is left blank on purpose (see below).
- `chatgpt-review.md` was **not** made, because there was no ChatGPT run (see the transfer plan).

## How this run was done

Like steps 01 to 03, this ran in a Claude Code cloud session on the fork, not in Claude Desktop. Two honest gaps:

1. **Writer and reviewer weren't separate threads.** Both roles were done in one session, one after the other. The reviewer pass re-read the files and re-computed every figure, but it had seen the drafting, which is exactly the blind spot the step's two-thread set-up is meant to avoid. The grades in `rounds.md` are an opinion.
2. **The human check isn't done.** Every figure was traced and re-computed in `fact-check.md`, but that is still the AI checking. The step says the last check is a person's, so the "Checked by" line is blank for the learner to fill in after confirming the figures themselves in a spreadsheet.

## Second opinion: transfer plan (*planned, not tested*)

No ChatGPT access from this session, and no fresh Claude thread that had never seen the summary.

- Attach `work/goal.md`, `work/bank-summary.md`, `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` to a ChatGPT project (or a new chat), or to a brand-new Claude thread.
- Paste the step's second-reviewer prompt unchanged.
- Save the answer as `work/chatgpt-review.md`, mark each point *accepted*, *rejected (why)* or *checked, not a problem*, and give only the accepted points to the writer.
- Things worth watching for: whether it questions the unallocated-payments paragraph (a source outside `figures.csv`), whether it suggests adding detail the goal says to keep out, and whether it notices that nothing in the files says a hold on Harbourline was actually placed.

## What each reviewer caught

- **Claude as reviewer (round 1)** caught that the summary called the total "owed" without saying eight payments received in week 44 (5,583.37) were still unallocated, so a bank could over- or under-read the balances. It also caught "two thirds" stated as if exact (it's 65.4%).
- **ChatGPT** did not run, so it caught nothing in this run.
- **The fact check** confirmed that Harbourline's 25,000 limit comes from the current `customers.csv`, not the superseded archive sheet, and that the summary never claims a hold was placed, because no file shows one. A person still needs to repeat the check.

## The case's questions for discussion

1. **What problem was Nisha really trying to solve?** Mostly money (her bills were higher than her salary and her AI subscriptions cost about Rs 60,000 a month), with the career question close behind: had AI replaced accountants, or changed the job? One book can't solve all three; at best it shows she can lead AI work, which helps the career question, and maybe the money question later.
2. **Claude's 9.5 or ChatGPT's 8 and 7?** I'd trust neither as a number. ChatGPT's lower score came with specific, checkable findings (IFRS 18 missing, a US rule in the wrong place), so its review was more useful. A grade from the writer grading itself is the weakest evidence; in this step Claude's round-1 review was also of its own drafting, which is why `fact-check.md` matters more than `rounds.md`.
3. **Which decisions did Nisha make herself?** What to accept from the review (20 points), what to change her way (keeping her personal story), what to postpone, the rule to leave out any fact she couldn't verify, her own edits, the checklist check, and when to stop. Stopping and the "only verified facts" rule made the biggest difference: they kept the rounds from turning into endless polishing and kept unchecked facts out.
4. **Why did the tools keep adding more?** A model asked to "improve" something tends to add, because more looks like more help, and reviews reward completeness. Nisha kept control with written rules, by accepting points one by one, and by declaring the final version and forbidding further grading. Here, the goal's "nothing a bank would need explained" criterion did the same job.
5. **What should Nisha do next?** Improve the method first, then write: one evening produced a plan, not a book, and 25 chapters with the same method will repeat its weak spots (self-grading, facts that need checking) 25 times. The risk is spending the three months on method and earning nothing; the client-conversion option earns sooner but puts unchecked AI work in front of a paying client, which is a bigger risk than a book draft.

## Time

About 1.5 hours for this run (goal, draft, two rounds, fact check and notes), against the step's 5 to 6 hour estimate. Most of the difference is skipping the reading, the second app and the separate threads.
