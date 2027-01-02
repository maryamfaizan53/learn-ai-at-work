# Step 01 notes — What AI Actually Is

Route: Core path
Hours: in class ___ · at home ___ · total 2

## My answer to Rosa

*The learner's words, sent on 31 December 2026.*

- **How "90 days" happened:** "q k usn file s nahi dkha tha" (because it had not looked in the file)
- **How we stop it:** "fil upload karni chahy thi" (the file should have been uploaded)

### Claude's earlier draft

*Written by Claude in December. It is not the learner's answer.*

`work/field-notes.md` has the full table, but the short version: a model answering **cold, with no file attached**, has nothing real to predict Copperleaf's own rules from — it's a made-up company that doesn't exist in any training data, so a confident-sounding answer (e.g. "typically 60–90 days") is a plausible guess dressed up as a fact, and two cold runs can even disagree with each other. The moment the actual policy file is **attached**, the model's answer becomes checkable against a real source (section 4.1, 60 days or 10% over limit) and holds up even under pushback. The same split showed up with counting: asked to count C001's open invoices by eye, the no-tool answer didn't match a real filter of the CSV; asked to run code over the same file, it matched exactly. **The lesson for Rosa:** trust what the model says about Copperleaf only when you can see it's grounded in an attached file or a tool run over real data — not when it's answering from "common knowledge," because Copperleaf's specific rules aren't common knowledge anywhere.

## How many hours this step took

About 1.5 hours. *This is Claude's estimate for its own session. The learner's reading (chapter 0.1) and Check yourself round are not in it, and are still to do.*

## ChatGPT comparison

Not run — this step was done in Claude only. The same cold-vs-grounded pattern should hold in ChatGPT too, since it follows from how any LLM works (training vs. context window), not from a Claude-specific quirk — but I haven't tested that claim, so treat it as expected, not verified.

## My own runs in new chats

They are in [`work/field-notes.md`](work/field-notes.md), under "The learner's own runs". Six are done, and the verdicts are still to come. The rest are listed there.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 4 |
| 2 | 2 of 4 |
| 3 | 2 of 4 |
| **Total, added up by Claude** | **7 of 12 (58%)** |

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

- What I learned: AI kabhi yaqeen se ghalat jawab bhi de sakta hai.
- What was hard, and how I got past it: Pata karna mushkil tha ke jawab file se hai ya andaze se; file se mila kar check kiya.
- What I will learn next on my own: Har important jawab ka source check karungi.
