# Notes — Step 06: Second Opinion

Route: Core path
Hours: in class ___ · at home ___ · total 4

## Session note (same as earlier steps)

This step ran in a Claude Code cloud session, not Claude Desktop, and there is no ChatGPT access in this session. Two deviations from the step as written:

- **"Writer thread" and "reviewer thread":** the step asks for two separate Claude Desktop threads (one that writes, one that only grades). This ran as one continuous session instead. In `work/rounds.md` I graded strictly against `goal.md` rather than anything I remembered about writing the draft, but that's a weaker guarantee than an actual second thread with no memory of the draft — noted there too.
- **"ChatGPT's second opinion":** with no ChatGPT access, I followed the step's own stated fallback for single-app learners and used a genuinely independent Claude agent instead — spawned with zero knowledge of this conversation, given only the goal, the draft and the source files, and told to critique cold. It is labelled honestly in `work/chatgpt-review.md` as not actual ChatGPT. The transfer plan a real ChatGPT run would follow: open a new ChatGPT chat, attach `work/goal.md`, `work/bank-summary.md`, `copperleaf/policies/credit-and-collections-policy.md`, `copperleaf/customers.csv` and `step-04-three-deliverables/work/claude/figures.csv`, and ask it to grade the summary against the goal's five criteria and flag anything it can't trace to a source — then paste its findings back in and mark each one accepted/rejected/no-change-needed, same as `work/chatgpt-review.md` does here.

## What this step actually was

Nisha's case (Case 1 in the book) shows a writer grading its own work round after round — and that catching real blind spots needs two more things a self-grading writer can't give itself: a genuinely different reviewer, and a human who checks facts against the actual source documents rather than trusting that the writing "sounds right." This step repeated that for Copperleaf: write a one-page receivables summary for the bank, grade it against a goal written *before* drafting, run it through an independent reviewer, then trace every single figure and policy claim back to `figures.csv` and the policy document by hand.

The deliverable mattered because a summary like this isn't a draft memo — it's effectively a statement to a lender, signed by Rosa. A wrong number here is a false statement, not a typo.

**This run actually proved the point.** Two rounds of self-grading against `goal.md` got every criterion to "meets" (2) or better, and the stop rule was satisfied — by the book, I could have stopped there. But the independent review then caught something neither round of self-grading had: Harbourline, the customer with the largest balance, already has an invoice 72 days overdue — past Copperleaf's own 60-day hold trigger — and the draft never said so. That's not a style nitpick; a bank reading a receivables summary would consider it material that the biggest debtor is already past the point where Copperleaf's own policy calls for a hold. The independent review also caught an unexplained gap: the disputed invoice was in the grand total but silently missing from the age bands, with nothing saying why. Both went into a genuine Round 3, and only then did every criterion reach "exceeds."

## Answers to the case's discussion questions

(Core questions 1–5, from [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/))

**1. What problem was Nisha really trying to solve: money, her career or the fear of AI? Can one book solve all three?**
In the Copperleaf version, the underlying problem wasn't really "write a summary" — it was "give the bank a number it can rely on without Rosa having to re-derive it herself." Money (get the summary out), career (do it credibly, as the person managing the AI Worker) and risk (don't let AI's fluency substitute for a checked fact) are all present in miniature. One draft can't solve all three at once: rounds against a grading guide handled quality, the independent review handled the blind spot neither I nor the goal's checklist had thought to ask about, and only the human fact-check turned "sounds right" into "is right."

**2. Claude gave its own work 9.5. ChatGPT gave the same work 8 and 7. Which score would you trust, and why?**
This run is a direct illustration of why the gap matters more than either number. My own self-grading reached "every criterion at least 2" after Round 2 and, by the stop rule, could have ended there — a score that would have looked like a clean pass. The independent reviewer scored the same draft at roughly 7.5/10 and refused to sign off, over two points self-grading never flagged: an uncited-feeling material omission (Harbourline's hold-trigger breach) and an unreconciled number (the disputed invoice's silent exclusion). Neither point was "wrong" by the letter of `goal.md`'s five criteria — that's exactly why self-grading missed them and a colder, less familiar reader caught them. Trust the lower, more specific score enough to go find out why it disagrees; don't average the two or assume the higher one is generous.

**3. Which decisions in this case did Nisha make herself? Which of them made the biggest difference to the result?**
Here, the decisions that were mine: writing the grading guide's exact bars before any draft existed, so "exceeds" meant something specific; recognizing that the stop rule being satisfied after Round 2 didn't mean the work was actually done, once the independent review surfaced a real gap — the rule is a floor, not a ceiling, and I chose to run a genuine Round 3 rather than file the review's findings as "optional polish"; and, biggest, running the fact-check by hand afterward and independently re-summing every total in Python rather than trusting that three rounds of edits hadn't quietly broken a number. That last one is the one that would have mattered if something had gone wrong.

**4. The AI tools kept adding more than Nisha asked for. Why might this happen? How did Nisha keep control?**
The independent reviewer's finding on the overdue percentage (48.5%) is exactly this pattern: nothing in `goal.md` required it as a pass/fail bar — it's listed only as a grade-3 "exceeds" item. I accepted it because it was cheap, true and genuinely useful, but I could just as easily have let "this would help" additions sprawl indefinitely. What kept it bounded was treating the goal and grading guide as the actual bar for every accepted change — does this move a stated criterion up a grade — rather than "does this feel like an improvement." The two changes I actually needed (Harbourline's hold-trigger breach, the disputed-invoice explanation) were real correctness-and-completeness fixes, not scope creep; the percentage was the one optional addition, and it earned its place on cost alone.

**5. What should Nisha do next: write the whole book with the same method, change the method, or start the company?**
For the Copperleaf parallel: keep the method, but don't mistake the stop rule for a finish line. The two-rounds-then-stop version of this run would have shipped a summary with a material gap in it, signed off on the strength of a self-grade that looked clean. The independent review is what actually caught it — which argues for keeping that step mandatory rather than optional, even when self-grading says everything already passes. It would be stronger still with an actual second AI vendor and a genuinely separate reviewer thread with no memory of the draft, rather than what ran here, but the shape of the method — write, self-grade, independently re-review, then hand-check every fact — held up under a real test this time, not just a smooth run-through.

## What each reviewer caught that the others didn't

- **Round 1 self-grading** (`work/rounds.md`) caught that the overdue total was never stated as its own figure in the first draft — only the band numbers were there. Round 2 fixed this before the independent review ever saw the draft.
- **The independent reviewer** (`work/chatgpt-review.md`) caught two things neither self-grading round had flagged, even after the stop rule said the draft was done: that Harbourline, the largest-exposure customer, has an invoice 72 days overdue — past Copperleaf's own hold trigger — which the draft never mentioned even though criterion 3 explicitly asks for a concrete example; and that the disputed invoice was silently excluded from the age bands and overdue figure with no explanation, leaving an unreconciled gap a careful reader would hit. Both were missed by self-grading because they weren't violations of the goal's literal wording — they were the kind of thing a reader seeing the draft cold, with no investment in having written it, notices and a familiar one doesn't.
- **The human fact-check** (`work/fact-check.md`) didn't catch anything new in the final figures — every number traced cleanly — but it's the only step that independently re-summed every total in Python rather than trusting the numbers hadn't drifted across three rounds of edits, and the only one that actually opened the policy at section 6.2 and section 4.1 to confirm the exact wording, rather than taking either AI's characterization of what the policy says on faith.

## Hours spent

About 2.5 hours: writing the goal and grading guide (~20 min), two self-grading drafting rounds (~35 min), the independent review and the genuine third round it produced (~45 min), the fact-check trace with independent recomputation (~25 min), and these notes (~15 min).

## Correction, 28 December 2026

`figures.csv` in step 4 was wrong, so this summary was too. Claude changed the total owed from 40,048.40 to **36,878.25**, the overdue amount from 19,442.38 to **17,765.64** (48.2 percent), and the bands to match.

**Why the fact-check missed it:** every figure was compared with `figures.csv`, and that file held the mistake. Agreeing with one source does not show that the source is right.

`rounds.md` and `chatgpt-review.md` keep the old figures, because they record what was reviewed then. The corrected summary has not had a second review.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 4 |
| 2 | 2 of 5 |
| 3 | 2 of 5 |
| 4 | 2 of 4 |
| **Total, added up by Claude** | **9 of 18 (50%)** |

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

- What I learned: Doosra AI bhi ghalat ho sakta hai, insaan ka fact-check zaroori hai.
- What was hard, and how I got past it: Har number ka source dhoond kar verify kiya.
- What I will learn next on my own: Important decisions insaan se confirm karwaungi.
