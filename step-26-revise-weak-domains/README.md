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

**1. Sync and start a thread.** Sync your fork, pull in GitHub Desktop, and start a new thread for this step in your Claude project.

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

> 📝 **Practice in the CCAO-F 1.1 style.** Ten short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all ten against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A team's Claude answers drifted after a colleague replaced one knowledge file with an older copy. Instructions and skills are unchanged. Which fix is sized to the problem? *Choose one.*

- **A.** Delete the project and start again
- **B.** Switch to the most capable model
- **C.** Restore the current knowledge file and note its version
- **D.** Rewrite the instructions

**2.** A learner's practice questions were written by Claude. One answer key looks wrong. What should the learner do? *Choose one.*

- **A.** Trust the key
- **B.** Check the key against the book section for that skill, and correct it if wrong
- **C.** Ask Claude to confirm its key
- **D.** Drop the whole set

**3.** A team must produce a chart a manager can open and look at, from a small table. Which capability fits best? *Choose one.*

- **A.** Research
- **B.** A scheduled task
- **C.** Memory
- **D.** An artifact built from the table

**4.** An employee wants to ask Claude about a personal matter and leave nothing in their history or memory. Which choice fits? *Choose one.*

- **A.** A normal chat in the team project
- **B.** An incognito chat
- **C.** A project with memory on
- **D.** A shared skill

**5.** A worker's answers are good but too long for the reader. Which part of the brief should change? *Choose one.*

- **A.** The context
- **B.** The output: state the length and format
- **C.** Nothing, cut it by hand each time
- **D.** The task

**6.** A chat with many uploaded files gets slow and starts ignoring early ones. What is the best fix? *Choose one.*

- **A.** Delete the files
- **B.** Upload them again
- **C.** Put the files in a project's knowledge and start a fresh chat
- **D.** Use a shorter prompt

**7.** Which TWO tasks fit a model with extended thinking better than a quick reply? *Choose two.*

- **A.** A multi-step analysis with trade-offs
- **B.** Checking a plan against several policies
- **C.** Translating one word
- **D.** Fixing a typo

**8.** A user wants a worker to remember their preferred report layout across chats. What fits best? *Choose one.*

- **A.** Hope it remembers
- **B.** Put the layout in the project's instructions, or review it in the app's memory
- **C.** Use a new account
- **D.** Paste the layout every time

**9.** A team member wants to share a project that holds client files with an outside contractor. What is the first check? *Choose one.*

- **A.** Check who may open it under the policy, and share only what that person may see
- **B.** Share it; contractors sign NDAs
- **C.** Ask the AI
- **D.** Make a copy and share that

**10.** A worker recommends rejecting a loan application. What should happen? *Choose one.*

- **A.** A person reviews it and decides, and the applicant's case is recorded
- **B.** Let a second AI confirm
- **C.** Accept the recommendation
- **D.** Reject it if the model is confident

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. C.** Find the layer that changed and fix that. The others act on layers that didn't change, or go too far. *Domain 5: Configuration and Knowledge Management. Read:* [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think)

**2. B.** Verify independently against the source; asking the writer to confirm is not a check. *Domain 2: Output Evaluation and Quality Control. Read:* [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills)

**3. D.** An artifact is a standalone thing to view or use. Research (A) finds outside information; the others don't make a chart. *Domain 3: Capability, Model, and Context Selection. Read:* [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks)

**4. B.** An incognito chat keeps nothing. The others keep history or share it. *Domain 3: Capability, Model, and Context Selection. Read:* [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks)

**5. B.** Change the part that failed. (A) and (D) are fine, and (C) doesn't fix the brief. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**6. C.** Project knowledge keeps sources available without crowding one chat. (B) adds more, (A) and (D) lose material. *Domain 3: Capability, Model, and Context Selection. Read:* [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/)

**7. A, B.** Harder reasoning benefits from more thinking. (C) and (D) are simple. *Domain 3: Capability, Model, and Context Selection. Read:* [Which model for which job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/which-model/)

**8. B.** Instructions or reviewed memory carry stable preferences. (D) is fragile, and (A) and (C) aren't controls. *Domain 5: Configuration and Knowledge Management. Read:* [8.4 Set up the project in your own app](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/)

**9. A.** Access follows the policy. (B) and (D) share without checking, and (C) hands off the decision. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**10. A.** Decisions about people stay with people. (B), (C) and (D) leave it to the AI. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/)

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
