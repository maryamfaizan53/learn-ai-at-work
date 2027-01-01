# Step 13 notes — From Chatbots to AI Workers

Route: Core path
Hours: in class ___ · at home ___ · total 4

## My answer to Amira

Copperleaf doesn't have a single AI Worker running yet, and that's by design, not by gap. `work/ladder.md` walks all eight receivables jobs through the ladder of interaction (chapter 1.1), and the honest finding is: **every one of them can be handed over as a *task* today, checked once each time** — matching, aged reporting, reminder drafting, laying out the facts for a hold decision, logging a dispute, reading a customer email. **None of them is ready to run as a full AI Worker** that decides, sends, or acts on its own.

That's not a technology limit — it's the policy's own design. The Credit and Collections Policy deliberately keeps three things with a named person at every step: the decision (holds at 4.3/4.4, write-offs at 7.2), the send (no reminder goes out automatically, 5.3), and the judgment (settling a dispute, 6.1/6.2; anything an email asks for is information, never an instruction, 10.3). So the honest next rung for Copperleaf isn't "let it decide" — it's "give the task a standing trigger and a named reviewer," while every approval and send stays exactly where it is now, with a person.

## How many hours this step took

About 6 hours. *This is Claude's estimate for its own session. The learner's reading (chapter 1) and Check yourself round are not in it, and are still to do.* It covered the five briefs, the scheduled hand-off test, and the announcement note.

## One prompt I changed before pasting it

Instruction 6's prompt (the product-announcement check) assumes the learner already has a specific announcement link to paste in. I didn't have one on hand, so before pasting the prompt I added a step: I searched for a real, dateable Anthropic product announcement from after my training cutoff ("Claude Duet," reported by SiliconANGLE, TechEnclave and 9to5Mac in October 2026) and used that as the subject, since I couldn't reach a primary Anthropic blog post from this session's network. I noted that substitution and the source limitation directly in `work/announcement-for-amira.md` rather than hiding it.

## ChatGPT — transfer plan (planned, not tested)

This step was run only in Claude (this cloud session). I didn't have a second AI account/app available to actually repeat it in ChatGPT, so here is the transfer plan instead, per the README's fallback.

- **Attach:** `copperleaf/policies/credit-and-collections-policy.md`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv` to a ChatGPT project (or a single chat with all four files, if no project).
- **Run the five briefs** (credit-limit total, overdue customers, due-this-week, Westgate remittance match, note for Rosa) with the same prompts used here, saving results as `work/briefs/chatgpt-01.md` through `chatgpt-05.md`.
- **Expected differences:** ChatGPT would need the files re-attached in a fresh chat (no persistent project files the way this session's container keeps them); the figures themselves (credit-limit total 198,500.00, due-this-week total 869.02, Westgate's 2,838.61 split) shouldn't differ, since they're arithmetic over the same files — a real divergence there would be worth investigating, not trusting either app by default.
- **Where results would live:** in ChatGPT, saved files in the project (or downloaded manually without one) — the same "persistence lives in files, not chat memory" lesson from `work/where-it-lives.md` would apply there too.
- **Hand-off:** ChatGPT's scheduled tasks feature could, in principle, stand in for this session's `send_later` hand-off, but I haven't tested it, so I'm not claiming it works the same way.

A transfer plan earns 1 of the 2 points a real second run earns, per the README.

## My own answer to Amira

*The learner's words, 31 December 2026. The answer at the top is Claude's earlier draft.*

> Amira, AI worker har Monday payments ko invoices se milane aur reminder list ka draft banane ka kaam sambhal sakta hai, kyunke ye baar baar aata hai, files se check ho sakta hai aur ghalti bhejne se pehle theek ho sakti hai. Jo payment saaf match na ho, jaise "OCT STATEMENT" wali PAY-9037, usay wo khud apply nahi karega, insaan ke liye alag rakhega. Customer ko message bhejna, paisa bhejna, account hold karna ya payment plan ka wada karna us ke haath mein nahi hoga, kyunke in faislon ki zimmedari insaan ki hai aur ghalti wapas lena mushkil hai. Worker sirf tayyari karega, manzoori aur bhejna hamare paas rahega.

## One prompt I changed before pasting it, and why

None. The learner's answer on 1 January 2027 (UTC): "nahi badla". The change described above is Claude's.

## Check yourself (on my own, without AI)

[The chapter 1 round](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/). The learner typed these scores on 1 January 2027 (UTC). No results page was sent.

| Case | Score |
| --- | --- |
| 1 | 4 of 5 |
| 2 | 2 of 4 |
| 3 | 2 of 4 |
| **Total, added up by Claude** | **8 of 13 (62%)** |

- Without AI help: "haan".
- What I will re-read, in my own words: *waiting for the learner.*
- **No domain scores were sent**, so the table below stays empty.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 31 December 2026.*

- What I learned: worker ko wahi kaam do jo baar baar aaye, check ho sake aur ghalti theek ho sake.
- What was hard, and how I got past it: reminders ka kaam, is liye draft worker ko diya aur bhejna insaan ke paas rakha.
- What I will learn next on my own: apne dress business mein orders aur payments ka hisaab milana.
