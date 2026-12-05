# Notes — Step 04: Second Opinion

## Session note (same as earlier steps)

This step ran in a Claude Code cloud session, not Claude Desktop, and there is no ChatGPT access in this session. Two deviations from the step as written:

- **"Writer thread" and "reviewer thread":** the step asks for two separate Claude Desktop threads (one that writes, one that only grades). This ran as one continuous session instead. In `work/rounds.md` I graded strictly against `goal.md` rather than anything I remembered about writing the draft, but that's a weaker guarantee than an actual second thread with no memory of the draft — noted there too.
- **"ChatGPT's second opinion":** with no ChatGPT access, I followed the step's own stated fallback for single-app learners (see the paste below instruction 5 of the README) and used a genuinely independent Claude agent instead — spawned with zero knowledge of this conversation, given only the four files, and told to critique cold. It is labelled honestly in `work/chatgpt-review.md` as not actual ChatGPT. The transfer plan a real ChatGPT run would follow: open a new ChatGPT chat, attach `work/goal.md`, `work/bank-summary.md`, `copperleaf/policies/credit-and-collections-policy.md` and `step-02-three-deliverables/work/claude/figures.csv`, and ask it to grade the summary against the goal's five criteria and flag anything it can't trace to a source — then paste its findings back in and mark each one accepted/rejected/no-change-needed, same as `work/chatgpt-review.md` does here.

## What this step actually was

Nisha's case (Case 1 in the book) shows a writer grading its own work round after round — and that catching real blind spots needs two more things a self-grading writer can't give itself: a genuinely different reviewer, and a human who checks facts against the actual source documents rather than trusting that the writing "sounds right." This step repeated that for Copperleaf: write a one-page receivables summary for the bank, grade it against a goal written *before* drafting, run it through an independent reviewer, then trace every single figure and policy claim back to `figures.csv` and the policy document by hand.

The deliverable mattered because a summary like this isn't a draft memo — it's effectively a statement to a lender, signed by Rosa. A wrong number here is a false statement, not a typo.

## Answers to the case's discussion questions

(Core questions 1–5, from [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/))

**1. What problem was Nisha really trying to solve: money, her career or the fear of AI? Can one book solve all three?**
In the Copperleaf version of this, the underlying problem wasn't really "write a summary" — it was "give the bank a number it can rely on without Rosa having to re-derive it herself." Money (get the summary out), career (do it credibly, as the person managing the AI Worker) and risk (don't let AI's fluency substitute for a checked fact) are all present in miniature. One draft can't solve all three at once — rounds against a grading guide handled quality, the independent review handled blind spots, and only the human fact-check handled the risk. No single pass does all three jobs.

**2. Claude gave its own work 9.5. ChatGPT gave the same work 8 and 7. Which score would you trust, and why?**
Neither score alone — the gap itself is the useful signal, not either number. My own Round 1/Round 2 self-grading (`work/rounds.md`) went 1,2,2,2,2 → 2,3,3,3,2, which is already a more skeptical read than a flat "9.5" would suggest is possible from one pass. But the independent reviewer still found two real problems (an uncited source, an unsupported claim about Harbourline's hold status) that my own self-grading missed entirely, because I was grading against the goal's wording, not re-checking every sentence against the raw sources. A self-score tells you whether the goal's checklist was met; it says nothing about whether a claim snuck in that nobody wrote down as a criterion. Trust the lower, more specific score, and go verify why the scores disagree.

**3. Which decisions in this case did Nisha make herself? Which of them made the biggest difference to the result?**
Here, the decisions that were mine (not a prompt's or a tool's) were: writing the grading guide's exact bars *before* seeing a draft (so "exceeds" meant something specific, not just "feels more complete"); deciding the stop rule was met after two rounds rather than pushing for a third; and, biggest, actually running the fact-check line by line instead of accepting that the independent review's "accepted" fixes were correct just because they sounded reasonable. That last one is the one that would have mattered if it had gone wrong — a wrong figure survives everything except someone actually re-adding the column.

**4. The AI tools kept adding more than Nisha asked for. Why might this happen? How did Nisha keep control?**
The independent reviewer's finding 5 is exactly this pattern: it suggested adding the overdue percentage even though nothing in `goal.md` strictly required it as a pass/fail bar — it's listed as a grade-3 "exceeds" item. I accepted it because it was cheap, true, and genuinely useful to a banker, but I could just as easily have let the review add things indefinitely under "this would help." The goal and grading guide, written first and treated as the actual bar, is what kept this from sprawling — every accepted change was checked against "does this make a stated criterion score higher," not "does this feel like an improvement."

**5. What should Nisha do next: write the whole book with the same method, change the method, or start the company?**
For the Copperleaf parallel: keep the method but be honest about where it's weaker running as one session instead of two real threads and one real second AI. The self-grading-plus-independent-review combination clearly caught real things (two genuine findings), so the shape of the method holds up. But it would be stronger with an actual second AI vendor and an actual separate reviewer thread with no memory of the draft — those aren't the same guarantee as what ran here, even though the output ended up correct after the fact-check.

## What each reviewer caught that the others didn't

- **Round 1 self-grading** (`work/rounds.md`) caught that the overdue total was never stated as its own figure — only the five band numbers were there, leaving the reader to add them up. Neither the independent review nor the fact-check flagged this, because by the time they ran, Round 2 had already fixed it.
- **The independent reviewer** (`work/chatgpt-review.md`) caught two things nothing else did: the 25,000 credit-limit figure was correct but came from `customers.csv`, a file the summary's own Sources line never named (an uncited-source gap); and the draft claimed Harbourline's hold "hasn't yet been actioned" — a fact neither `figures.csv` nor the policy actually states, so it was an unstated assumption presented as fact. My own self-grading had read right past both, because they weren't wrong by the grading guide's own five criteria — they were quieter problems a second, less familiar reader was built to notice.
- **The human fact-check** (`work/fact-check.md`) didn't catch anything new in the figures themselves — every number traced cleanly on the first pass — but it's the only step that actually re-summed the totals independently in Python rather than trusting that the earlier rounds' numbers were still correct after edits, and the only one that caught that the policy's section 6.2 says reminders stop for a disputed invoice, not that the invoice stops being "overdue" — a distinction the independent review's finding 3 raised, but which only the fact-check actually confirmed by rereading the policy text itself rather than taking the review's word for it.

## Hours spent

About 2 hours: writing the goal and grading guide (~20 min), two drafting/self-grading rounds (~40 min), the independent review and applying its fixes (~30 min), the fact-check trace (~20 min), and these notes (~10 min).
