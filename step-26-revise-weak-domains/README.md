# Step 26: Revise Your Weak Domains

> 🚧 **Under development.** This step is written in full and is being tested with learners in Claude. Expect small changes.

The second exam-preparation step. Step 25 measured where you stand; this step raises your weakest domains on purpose. You turn the book sections behind your missed questions into a revision plan by skill, using [Appendix C's map of the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills). For each weak skill you re-read the lesson, do its practice again in Claude, and redo the chapter's Check yourself round. Then you write practice questions on those skills, check every answer key against the book, and drill the exam's pace of about 1 minute 43 seconds a question. Last, everyone does a live drill of Claude's features: choosing the right one for a job, and finding which layer of a project changed an answer.

> 🍃 **Copperleaf's ask:** Rosa has seen your baseline. Before Amira pays for an exam, she wants to see that the weak spots were worked on, skill by skill, and that the scores moved.

> ⏱️ **About 9 to 12 hours.** Good places to pause: after instruction 2, after each skill in instruction 3, after instruction 5, and between the two parts of instruction 7. Spread this step over at least three days: step 27's next sitting must come at least three days after sitting 1.

> 🧭 **Your prompts in this step: On your own.** There are no prompts to copy. Each instruction gives the task and its checks; you write the prompt, run it and verify the result. Keep the prompts you wrote in `work/prompts.md`.

> 🆓 **On the free route:** everything except parts of instruction 7 works on a free plan. Where your plan lacks a feature (a project, memory or a skill), mark that part *simulated* and explain how it works in Claude.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills): for each skill, what it asks of you, the lesson that teaches it best and the lab task that practises it. Your revision plan is built from it.
- [Check that you are ready](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#check-that-you-are-ready): the book's own advice: redo the final rounds, and go back to the skills of any domain that scores low.
- [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think): you name one of its five patterns for every practice question you answer.
- Your own `step-25-know-the-exam/work/baseline.md` and `missed.md`: where you start.

## Why this step matters

Re-reading everything feels like work but moves a score slowly. Revising the few skills behind your missed questions, and practising them until you can explain why each wrong choice is wrong, moves it fast. This step makes revision targeted, and it makes you measure whether it worked, so you know before you sit again rather than after.

It also trains a habit the exam itself tests: don't trust an answer key, including one an AI wrote. You check it against the source, the same way you checked Copperleaf's figures.

## What you will learn

- How to turn missed questions into a revision plan by skill, not by chapter.
- How to revise a skill so that it lasts: read, practise in Claude, then test yourself without help.
- How to rule out the three wrong choices, and name what is wrong with each.
- How to check an AI-written answer key against the book.
- How to pace yourself at about 1 minute 43 seconds a question.
- How to choose among Claude's features for a job, and find which layer of a project changed an answer.

## What you will make

All in this step's `work/` folder:

- `work/revision-plan.md`: your weak skills, from the Appendix C map, with what you did for each and your Check yourself scores before and after
- `work/explain-it.md`: each weak skill explained in your own words, with the questions a skeptical examiner asked you and how you answered
- `work/practice-questions.md`: twelve scenario questions on your two weakest domains, each with your answer, why each wrong choice is wrong, the pattern the right one follows, and the book section you checked the key against
- `work/pace-drill.md`: a timed drill of twenty questions, with your time for each block of five
- `work/feature-drill.md`: six jobs done live with the feature you chose and why, and your layer-by-layer table from the `Layer lab` project
- `work/prompts.md`: every prompt you wrote for this step
- `NOTES.md`: what moved, what didn't, and what you will watch for in step 27

## Key concepts

- **Weak skill:** one of the guide's 21 skills behind a question you missed, or behind a low Check yourself score.
- **Targeted revision:** revising only the skills the evidence points to, then measuring again.
- **Answer key:** the list of right answers; an AI-written key can be wrong, so you check it against the book before you trust it.
- **Pace:** your time per question; the exam allows about 1 minute 43 seconds.
- **Layer:** one part of a Claude setup that can change an answer: the brief, the standing instructions, the knowledge files, memory, a skill or a connector.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/revise-a-skill-dark.png">
  <img src="../assets/revise-a-skill-light.png" alt="How to revise one weak skill. Start from a missed question: the results page names its book section, and the Appendix C map names the skill behind it. Then re-read the lesson without AI, practise the skill in Claude on fresh work, redo the chapter&#x27;s Check yourself round on your own, and explain the skill to a skeptical examiner. Last, measure again: if the score did not move, write what you will try next and go round again." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, write your own prompts for each task below, then check and keep your work as **Check it** and **Keep it** say.

Never copy a sample exam question into an AI chat. You work from book sections, skills and your own words.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. Plan by skill.** Write a prompt that has Claude read `step-25-know-the-exam/work/missed.md` and `baseline.md` and the [Appendix C map](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills), and group your missed book sections under the guide's skills. Then check every grouping yourself against the map: Claude can match a section to the wrong skill. Write `work/revision-plan.md`: the skills in your two weakest domains, plus any other skill with two or more missed questions, in order of how much they cost you. For each one, the lesson and lab task the map names, and the bootcamp step where you practised it.

**3. Revise each skill.** For each skill in your plan, in order:

- re-read the lesson the map names, without AI;
- do its practice again in Claude: the lab task the map names, or the part of your own bootcamp step that practised it, on fresh work rather than by re-reading your old file;
- redo that chapter's Check yourself round on your own, without AI help.

In `revision-plan.md`, write what you did for each skill and the Check yourself score before (from your step's `NOTES.md`) and after. If a score did not move, say what you will try next.

**4. Explain it to a skeptic.** In a new chat, write a prompt that makes Claude a skeptical examiner: you explain one weak skill in your own words, and it asks you three hard follow-up questions, one at a time, without ever giving you the answer, then tells you which of your answers were weak and which book section to check. Do this for each skill in your plan. Save the questions and your answers in `work/explain-it.md`, and check every point it called weak against the book section yourself.

**5. Write practice questions, then argue with the key.** Write a prompt that asks Claude for twelve scenario questions, six on each of your two weakest domains, in the style of the guide's sample questions: a short work scene in a company that is *not* Copperleaf, a question, four choices, and "choose one" or "choose two". Each question must test one skill from the map, name it, and hide its answer key at the end of the file. Save them as `work/practice-questions.md`.

Your prompt works if: every question names a real skill from the map; the wrong choices are tempting (each skips a check, trusts the wrong thing or goes too far), not silly; and no answer appears next to its question.

Answer all twelve on paper first, with a timer. Then open the key. Under each question, write in your own words why each wrong choice is wrong, and which of the five patterns the right one follows. Last, check the **key itself** against the book section for that skill: AI-written questions can have a wrong key, and finding one is a point in your favour. Mark any question whose key you disagree with, and why.

**6. Drill the pace.** Ask Claude, in a fresh chat, for twenty new scenario questions spread across all six domains in their exam weights, with the key hidden in a separate reply that you ask for only when you have finished. Answer all twenty in one go in 35 minutes, noting the time at every fifth question. In `work/pace-drill.md`, record your time for each block of five, your score, and which kind of question slowed you down. Check the key against the book as in instruction 5 before you count your score. If any block took more than 9 minutes, write one change you will make in step 27 (for example: read the question line before the scene, or flag and move on at two minutes).

**7. Prove you can choose and configure Claude's features (everyone, about 2 to 3 hours).** Domains 3 and 5 test what you can do with Claude itself, not only what you know, so everyone does this, whatever their weakest domains.

*Part A: choose the capability.* For each of these six jobs, choose how you would do it in Claude: in a project, with a skill, with research, through a connector, as an artifact, with code execution, with memory on or off, or in an incognito chat. Then **do it, live**, and in `work/feature-drill.md` write what you chose and why it beats two of the alternatives.

1. Count exactly how many of Copperleaf's invoices fall in each overdue band, from `invoices.csv`.
2. Find what the current law or official guidance in your country says about charging interest on late payments, with sources.
3. Produce the same weekly receivables summary every Monday, in the same format, without re-explaining it.
4. Give Rosa an aging chart she can open and look at herself.
5. Ask about a personal matter that should leave nothing behind in your history or memory.
6. Answer questions from a folder of policy documents that the team updates every week.

*Part B: find the layer that changed.* Make a throwaway project called `Layer lab` with short standing instructions, `copperleaf/policies/credit-and-collections-policy.md` as its only knowledge file, and, if your plan allows, memory on and one small skill. Ask it one question, for example "What is the credit limit rule for a customer 60 days overdue?", and save the answer. Then change **one layer at a time**: edit the instructions; replace the knowledge file with an older or wrong version you make up; tell it a contradicting fact so it saves a memory; turn the skill off. After each change, ask the same question in a new chat, note how the answer changed, and put the layer back. Finish `feature-drill.md` with a table: the layer, the symptom you saw, and how you would spot that layer from the symptom alone. Compare it with the second sample question in the exam guide, and with [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think). Delete the project's memories and the project when you are done.

On the free route, do every part your plan allows, mark the rest *simulated*, and write how the feature works in Claude from the book.

**8. Decide what moved.** In `NOTES.md`, compare each weak skill's Check yourself scores before and after, your practice-question score and your drill score, and say which skills you trust now and which you will watch in step 27.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. If you skip it, go on to [Check it](#check-it).

Give ChatGPT the same prompt you wrote for instruction 5, for six questions on your single weakest domain. Answer them, then compare the two sets in `NOTES.md`: which questions were closer to the guide's style, and did either app write a question whose key you disagree with?

## Check it

- [ ] **The plan follows the evidence.** Every skill in `revision-plan.md` traces to a missed section or a low score in step 25's files, and every grouping matches the Appendix C map.
- [ ] **The revision was done, not read about.** Each skill has a practice you did in Claude and a Check yourself round redone, with scores before and after.
- [ ] **Every practice key was checked.** Each of the twelve questions, and each drill question you counted, names the book section you checked its key against, and any key you disagree with is marked, with why.
- [ ] **Every wrong choice is explained.** Each practice question says why each wrong choice is wrong, in your own words.
- [ ] **The drill was timed.** `pace-drill.md` has a time for every block of five.
- [ ] **The features were used, not described.** Each of the six jobs in `feature-drill.md` was done live (or is marked *simulated*), and the layer table records what you actually saw after each change.
- [ ] **No exam question left the exam.** No prompt in `prompts.md` contains a sample exam question.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all twelve against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A team's Claude answers drifted after a colleague replaced one knowledge file with an older copy. Instructions and skills are unchanged. Which fix is sized to the problem? *Choose one.*

- **A.** Rewrite the instructions so they name the current file
- **B.** Restore the current knowledge file, and note its version
- **C.** Switch to the most capable model to catch the old figures
- **D.** Delete the project and rebuild it from the start

**2.** A learner's practice questions were written by Claude. One answer key looks wrong. What should the learner do? *Choose one.*

- **A.** Trust the key: it was written alongside the question
- **B.** Ask Claude to re-check its key and confirm the right answer
- **C.** Drop the whole set: one wrong key means others are wrong
- **D.** Check it against the book section, and correct it if wrong

**3.** A team must produce a chart a manager can open and look at, from a small table. Which capability fits best? *Choose one.*

- **A.** An artifact built from the table
- **B.** Research on how to chart the data
- **C.** A scheduled task that redraws it daily
- **D.** Memory of the table for later chats

**4.** An employee wants to ask Claude about a personal matter and leave nothing in their history or memory. Which choice fits? *Choose one.*

- **A.** A chat in the team project
- **B.** A project with memory on
- **C.** An incognito chat on their account
- **D.** A normal chat, deleted straight after

**5.** A worker's answers are good but too long for the reader. Which part of the brief should change? *Choose one.*

- **A.** The output: state the length and format
- **B.** The context: add more about the readers
- **C.** The task: narrow what it should cover
- **D.** None: trim each answer by hand instead

**6.** A chat with many uploaded files gets slow and starts ignoring early ones. What is the best fix? *Choose one.*

- **A.** Upload the files again, so the early ones are fresh in the chat
- **B.** Delete the older files, so the chat holds only the newest ones
- **C.** Use a shorter prompt, so more room is left for the files
- **D.** Put the files in project knowledge and start a fresh chat

**7.** Which TWO tasks fit a model with extended thinking better than a quick reply? *Choose two.*

- **A.** Translating one word into French
- **B.** Fixing a typo in a short email
- **C.** A multi-step analysis with trade-offs
- **D.** Checking a plan against several policies

**8.** A user wants a worker to remember their preferred report layout across chats. What fits best? *Choose one.*

- **A.** Paste the layout into each new chat at the start
- **B.** Trust that memory will pick it up over time
- **C.** Put it in the project instructions, or review memory
- **D.** Keep it in a file of their own and check each report

**9.** A team member wants to share a project that holds client files with an outside contractor. What is the first check? *Choose one.*

- **A.** Share it: contractors sign a confidentiality agreement
- **B.** Check who may open it under the policy; share only that
- **C.** Make a copy of the project and share the copy with them
- **D.** Ask Claude to check whether the policy allows access

**10.** A worker recommends rejecting a loan application. What should happen? *Choose one.*

- **A.** Accept it if the model's stated confidence is above 90%
- **B.** Have a second AI review it, and accept if both agree
- **C.** Accept it, with a person reviewing the logged record for appeals
- **D.** A person reviews and decides, and the case is recorded

**11.** In most exam questions, one choice skips a check, one trusts the wrong thing and one goes too far. Which is usually right? *Choose one.*

- **A.** The choice that does the most checks, whatever the size of the problem
- **B.** The careful step that is sized to the problem in the scenario
- **C.** The choice that hands the decision to the most senior person named
- **D.** The quickest choice, since the exam rewards speed

**12.** A learner missed four questions about data routes, spread across three chapters. How should they plan revision? *Choose one.*

- **A.** Reread all three chapters in order, from the first page to the last
- **B.** Redo the four missed questions until each answer is remembered
- **C.** Group the misses by the guide's skill, revise, practise, retest
- **D.** Move on to other domains, since four misses is a small number

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. B.** Find the layer that changed and fix that one. The instructions (A) and the model (C) didn't change, and rebuilding (D) goes too far. *Domain 5: Configuration and Knowledge Management. Read:* [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think)

**2. D.** Verify independently against the source. Trusting it (A) or asking the writer (B) isn't a check, and dropping the set (C) goes too far. *Domain 2: Output Evaluation and Quality Control. Read:* [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills)

**3. A.** An artifact is a standalone thing to view or use. Research (B) finds outside information, a schedule (C) isn't needed, and memory (D) doesn't make a chart. *Domain 3: Capability, Model, and Context Selection. Read:* [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks)

**4. C.** An incognito chat keeps nothing. The shared project (A) and a project with memory (B) keep it, and a normal chat (D) may feed memory before it is deleted. *Domain 3: Capability, Model, and Context Selection. Read:* [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks)

**5. A.** Change the part that failed: the answers are good but the wrong length. The context (B) and task (C) aren't the problem, and trimming by hand (D) doesn't fix the brief. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**6. D.** Project knowledge keeps sources available without crowding one chat. Uploading again (A) adds more, deleting files (B) loses material, and a shorter prompt (C) barely helps. *Domain 3: Capability, Model, and Context Selection. Read:* [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/)

**7. C, D.** Harder, multi-step reasoning benefits from more thinking. A single word (A) and a typo (B) are simple jobs. *Domain 3: Capability, Model, and Context Selection. Read:* [Which model for which job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/which-model/)

**8. C.** Instructions, or memory the user reviews, carry a stable preference. Pasting it (A) is fragile, hoping (B) isn't a control, and a file of their own they check against (D) isn't something the worker reads. *Domain 5: Configuration and Knowledge Management. Read:* [8.4 Set up the project in your own app](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/)

**9. B.** Access follows the policy. An agreement (A) or a copy (C) shares without checking, and Claude's check (D) doesn't decide. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**10. D.** Decisions about people stay with people. Confidence (A), a second AI (B) and a record reviewed only for appeals (C) still leave the decision to the AI. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/)

**11. B.** The right answer is the careful step sized to the problem. More checks than the case needs (A) goes too far, escalating everything (C) skips judgment, and speed (D) often skips a check. *Domain 2: Output Evaluation and Quality Control. Read:* [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think)

**12. C.** Revise by skill, not by chapter: name the skill behind the misses, revise it, practise it in Claude, then test without help. Rereading (A) is slow and untargeted, memorizing answers (B) doesn't transfer, and ignoring a pattern (D) leaves the gap. *Domain 2: Output Evaluation and Quality Control. Read:* [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills)

</details>


## Keep it

Do this last, after your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-26: revise weak domains` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-26-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/revision-plan.md`: each weak skill, what you did, and Check yourself scores before and after
- [ ] `work/explain-it.md`
- [ ] `work/practice-questions.md`: twelve questions, your answers, every wrong choice explained, and each key checked against the book
- [ ] `work/pace-drill.md`: twenty questions, timed in blocks of five
- [ ] `work/feature-drill.md`: the six jobs, each with your choice and why, and the layer table
- [ ] `work/prompts.md`: every prompt you wrote for this step
- [ ] **Checked:** every grouping in `revision-plan.md` against the Appendix C map, and every answer key you counted against the book section it tests
- [ ] `NOTES.md`: what moved, what didn't, and what you will watch for in step 27
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-26-done` and pushed

## References

- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- Anthropic's [Claude Certified Associate: Foundations exam guide, version 1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- This bootcamp's [CCAO-F skills map](../docs/ccao-f-skills-map.md)

---

[← Step 25: Know the Exam](../step-25-know-the-exam/) · [Roadmap](../README.md#roadmap) · [Step 27: Timed Practice and Booking →](../step-27-timed-practice/)
