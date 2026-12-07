# Step 27: Timed Practice and Booking

> 🚧 **Under development.** This step is written in full and is being tested with learners in Claude. Expect small changes.

The last exam-preparation step, and the last step of the bootcamp. You plan exam day, sit the book's [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/) again against the clock, and keep going until you meet its readiness gate: two sittings in a row at 85 percent or better overall, with no domain below 75 percent. Because those sittings reuse the same questions, you then sit two final rehearsals: two 70-question mocks built to CCAO-F 1.1's own blueprint, on questions you have never seen. Then you decide, from the evidence, which exam to book and when.

> 🍃 **Copperleaf's ask:** Amira will book the exam when your scores say you are ready, not before. She wants a short note she can act on: your last two sittings, whether you met the gate, and the date you want.

> ⏱️ **About 10 to 12 hours** if you meet the gate in this step's first sitting, including two hours for that sitting and two for each unseen mock. Each extra sitting adds about three hours with its revision. Good places to pause: after instruction 2, between sittings (at least three days apart), and between the two mocks.

> 🧭 **Your prompts in this step: On your own.** There are no prompts to copy. Each instruction gives the task and its checks; you write the prompt, run it and verify the result. Keep the prompts you wrote in `work/prompts.md`.

> 🆓 **On the free route:** everything in this step works on a free plan, and the book's sample exams are free.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/): the timed exam you sit in this step, with a score for each domain and the book section for every question you miss.
- [The PCAO-F exams](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-pcao-f-exams): Exam 1 (Basic Concepts) and Exam 2 (Full Certification), and when to take each.
- [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam): its pass mark, retakes, who can take it and how to register.
- [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think): the last paragraph, on reading how many answers a question asks for.
- Your own `step-25-know-the-exam/work/baseline.md` and `step-26-revise-weak-domains/NOTES.md`: what you will watch for.

## Why this step matters

One good score can be luck, or memory of the questions. Two in a row, days apart, with no weak domain, is evidence. That is why the gate asks for both, and why the sittings are spaced: the sample exam shuffles the same questions, so a gap of three days or more makes you answer from understanding rather than memory.

A booking is also a decision with a cost, and this bootcamp has taught you to make those from evidence and to write down why. This step ends the bootcamp the way it began: a whole job, done, checked and kept.

## What you will learn

- How to plan exam day: pace, flags, and reading the number of answers asked for.
- How to read a trend across sittings, not a single score.
- Why a score on questions you have seen before can mislead, and how to test yourself on unseen ones.
- When you are ready to book, and which exam.

## What you will make

All in this step's `work/` folder:

- `work/exam-plan.md`: your plan for exam day, in your own words
- `work/sitting-2.png` (and `sitting-3.png` and so on, if you need more): the results pages of each sitting in this step
- `work/trend.md`: every sitting's score overall and in each domain, from sitting 1 on, with what you revised between them
- `work/mock/` and `work/mock-b/`: your answers to each of the bootcamp's two mocks (`my-answers.md`) and your `review.md`: its marking, your score in each domain, and any key you disagree with
- `work/prompts.md`: every prompt you wrote for this step
- `NOTES.md`: whether you met the readiness gate, and your booking decision

## Key concepts

- **Readiness gate:** the sample exam's own test of readiness: two sittings in a row at 85 percent or better overall, with no domain below 75 percent.
- **Trend:** how your scores move across sittings; a rising weak domain matters more than one high total.
- **Unseen mock:** a full-length practice exam on questions you have never seen, so your score shows understanding rather than memory.
- **Flag and return:** marking a question you are unsure of, moving on, and coming back at the end, so one hard question doesn't cost you three easy ones.
- **Scaled score:** the CCAO-F result, from 100 to 1,000; 720 passes. It can't be worked out from a sample exam's percentage, which is why this step uses the readiness gate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/exam-route-dark.png">
  <img src="../assets/exam-route-light.png" alt="The three exam steps. Step 25, Know the exam: learn the facts, gather your Check yourself scores, re-sit the basic sample exam and sit the full sample exam for the first time as your baseline. Step 26, Revise weak domains: revise skill by skill, write and check practice questions, drill the pace and use Claude&#x27;s features live. Step 27, Timed practice: sit the full sample exam again, at least three days apart, until you meet the readiness gate of two sittings in a row at 85 percent or better overall with no domain below 75 percent; if not, revise and sit again. Then sit two unseen 70-question mocks, A and B, at least three days apart, and book the exam." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, write your own prompts for each task below, then check and keep your work as **Check it** and **Keep it** say.

Claude helps you plan and read your results, but it never sees a sample exam. During every sitting, close every AI app.

**1. Sync and start a thread.** Sync your fork, pull in GitHub Desktop, and start a new thread for this step in your Claude project.

**2. Plan exam day.** Write `work/exam-plan.md` yourself, without AI: your time checkpoints (for example, question 35 at about 60 minutes), when you flag and move on, how you read a question (how many answers it asks for, then the question line, then the scene), the five patterns as a one-line checklist, the exam words you most often mix up (from step 25's `words.md`), and what you watch for from step 26. Then ask Claude to read your plan against Appendix C and step 26's `pace-drill.md` and point out anything vague or missing. Decide yourself what to change.

**3. Sitting 2.** At least three days after sitting 1, close every AI app, sign in on the book's site and sit the [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/) in one sitting, against its 120-minute clock, following your plan. Save the results page as `work/sitting-2.png`, and add the scores, overall and by domain, to `work/trend.md` below sitting 1's. Note how closely you kept to your time checkpoints.

**4. Check the gate, and sit again if you need to.** Look at your two latest sittings. If both are 85 percent or better overall and no domain is below 75 percent, you have met the gate: go on to instruction 5. If not, look at the domain that held you back and the book sections the results page names, revise those skills as in [step 26](../step-26-revise-weak-domains/) (instruction 3 for each skill), write what you revised in `trend.md`, wait at least three days, and sit again (`sitting-3.png`, and so on). Never copy an exam question into an AI chat.

**5. Final rehearsals: the bootcamp's two CCAO-F 1.1 mocks.** The book's sample exam shuffles the same questions each time, so familiarity can lift your score. Before you book, sit the bootcamp's two fixed mocks: Mock A in this step's [`mock/`](mock/) folder, then Mock B in [`mock-b/`](mock-b/). Each has 70 questions on CCAO-F 1.1's own blueprint (11 on domain 1, 14 on domain 2, 10 on domain 3, 13 on domain 4, 10 on domain 5 and 12 on domain 6), across all 21 skills, and none of them taken from the book's sample exams, from the other mock or from this bootcamp's practice questions. Every learner sits the same mocks, so scores can be compared.

Don't open a mock's files until you sit it. For Mock A, close every AI app, open only [`mock/questions.md`](mock/questions.md), and answer all 70 in 120 minutes, writing your answers in `work/mock/my-answers.md`. Then open [`mock/answers.md`](mock/answers.md), mark your own answers, and copy its domain table into `work/mock/review.md` with your scores. Under the table, for every question you missed, write in one line, in your own words, why the right answer is right. If you think a key is wrong, check it against the book section it names and say what you found: a well-argued disagreement counts in your favour. Record your score overall and by domain in `trend.md`. If a domain falls short, revise it as in [step 26](../step-26-revise-weak-domains/). At least three days later, sit Mock B the same way, from [`mock-b/questions.md`](mock-b/questions.md) and [`mock-b/answers.md`](mock-b/answers.md), with your work in `work/mock-b/`; if your instructor runs a supervised sitting, sit Mock B there instead. Mock B is your last unseen test before you book. Aim for **80 percent or better on Mock B, with no domain under 70 percent**; if you fall short, revise again before you book. Never paste either mock's questions into an AI chat: once seen, a mock can't measure you again.

**6. Read the trend.** Write a prompt that has Claude read `trend.md` and describe, for each domain, how it moved across your sittings, and which revision came before each rise. Check every figure it quotes against your screenshots. In your own words under the table: which domain moved most, which still needs care on exam day, and whether your time checkpoints held.

**7. Decide and book.** In `NOTES.md`, write the note for Amira, in five lines or fewer: your two latest scores, whether you met the gate, your scores on the two unseen mocks, which exam you will book and when. Use [Appendix C](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-pcao-f-exams) to choose: PCAO-F's Exam 2 earns the certification, and Exam 1 is an optional step on the way; CCAO-F is for people whose organization is in Anthropic's Claude Partner Network, and Appendix C names the one other route. If you haven't met the gate yet, the note gives the domain you are working on and your next sitting date instead. Not meeting the gate yet is not a failure of this step: an honest plan is.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. If you skip it, go on to [Check it](#check-it).

Give ChatGPT your `exam-plan.md` and ask it what it would change. Note in `NOTES.md` whether it suggested anything Claude didn't, and whether you used it. If you want a third unseen mock, ask ChatGPT for 70 new scenario questions in the same domain counts, with the key in a separate file, and check every key you count against the book: an AI-written key can be wrong.

## Check it

- [ ] **The sittings were honest.** Every sitting was timed, in one sitting, with no AI app open, at least three days after the one before, and its screenshot is in `work/`.
- [ ] **Every figure is traced.** Every sitting score in `trend.md` matches its screenshot, and each mock score matches its `review.md`.
- [ ] **The gate was read correctly.** The decision uses your two latest sittings, overall and every domain.
- [ ] **The mocks were unseen and honest.** You opened each mock's `questions.md` only when you sat it, in one timed sitting with no AI app open, at least three days apart, marked it yourself against its `answers.md`, and checked against the book any key you disagree with.
- [ ] **The plan is yours.** `exam-plan.md` names your own checkpoints and weak spots, not general advice.
- [ ] **No exam question left the exam.** No prompt in `prompts.md` contains a sample exam question.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Ten short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all ten against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A learner has scored 90 percent on the same sample exam three times in a week. What is the most honest conclusion? *Choose one.*

- **A.** The score may reflect memory of the questions; space the sittings and test on unseen questions before booking
- **B.** The exam is too easy
- **C.** They should stop revising
- **D.** They are ready

**2.** With 70 questions in 120 minutes, about how long should a candidate spend on each? *Choose one.*

- **A.** About 1 minute 43 seconds
- **B.** About 3 minutes
- **C.** About 30 seconds
- **D.** About 5 minutes

**3.** A candidate wants to know if a sample-exam percentage converts to the CCAO-F scaled score of 720. What is true? *Choose one.*

- **A.** No: the scaled score can't be worked out from a sample percentage; use the readiness gate instead
- **B.** Yes, 72 percent equals 720
- **C.** Yes, multiply by ten
- **D.** Only for domain 2

**4.** A staff file with names and comments must be analysed, and policy allows only de-identified data. Which TWO answers would be wrong? *Choose two.*

- **A.** Set memory to match the policy
- **B.** Upload it and ask Claude to clean it afterwards
- **C.** Remove or code identifying details, free text included, before uploading
- **D.** Upload it to a project only HR can open

**5.** A question shows a brief with no stop condition, and the worker sent half-finished emails. Which TWO fixes are best? *Choose two.*

- **A.** Add a stop condition: stop and ask if a required field is missing
- **B.** Lower the worker's rung to draft, so a person sends
- **C.** Use a faster model
- **D.** Tell it to try harder

**6.** A question asks why a model gave a confident wrong date. What is the best explanation? *Choose one.*

- **A.** It predicts likely text, so it can be fluent and wrong, and dates need checking
- **B.** It lied
- **C.** It was hacked
- **D.** The prompt was too short

**7.** A question: a team wants client names in the AI but the policy says de-identify. The model 'promises' privacy. What is the best answer? *Choose one.*

- **A.** Follow the policy: de-identify before upload
- **B.** Trust the model
- **C.** Ask for written confirmation from the AI
- **D.** Upload half the names

**8.** A question describes a skill that was edited by someone outside the team. Which answer is best? *Choose one.*

- **A.** Stop using it until its owner reviews and approves the change
- **B.** Make a copy
- **C.** Ask the model if it changed
- **D.** Keep using it

**9.** A question asks how to give a worker a 300-page manual it needs to answer from. What is best? *Choose one.*

- **A.** Paste it into every chat
- **B.** Add it to the project's knowledge, so the app retrieves what it needs
- **C.** Tell the model to remember it
- **D.** Summarize it in one line

**10.** A question shows a prompt that mixes instructions and a pasted email with no separation. What change is best? *Choose one.*

- **A.** Put it in capitals
- **B.** Add 'please'
- **C.** Mark the email clearly as data, for example in a quoted block or under a heading, separate from the instructions
- **D.** Shorten the email

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. A.** Repeated sittings of the same questions can inflate scores. Space them and test on unseen questions. *Domain 2: Output Evaluation and Quality Control. Read:* [Check that you are ready](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#check-that-you-are-ready)

**2. A.** 120 minutes over 70 questions is about 1 minute 43 seconds each. *Domain 4: Workflow Design and Integration. Read:* [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam)

**3. A.** The CCAO-F scale (100 to 1,000) can't be derived from a sample exam percentage. *Domain 4: Workflow Design and Integration. Read:* [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam)

**4. B, D.** Both (B) and (D) share the data before it is protected. (C) protects it first, and (A) is part of the right setup. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think)

**5. A, B.** A stop rule and a lower rung fix the cause. (C) and (D) don't. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**6. A.** Prediction explains fluent errors. (B) and (C) misread it, and (D) isn't the cause. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/)

**7. A.** Policy beats a model's promise. (B), (C) and (D) break it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**8. A.** Approved steps need their owner's approval. (B), (C) and (D) skip it. *Domain 5: Configuration and Knowledge Management. Read:* [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/)

**9. B.** Project knowledge suits large reference material. (A) crowds context, (D) loses detail, and (C) is not a control. *Domain 3: Capability, Model, and Context Selection. Read:* [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/)

**10. C.** Clear structure separates instructions from data. (A), (B) and (D) don't. *Domain 1: Task Definition and Prompting. Read:* [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/)

</details>


## Keep it

Do this last, after your last sitting and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-27: timed practice and booking` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-27-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub, and the bootcamp is complete. Submit it as [SUBMITTING.md](../SUBMITTING.md) explains.

## Submission checklist

- [ ] `work/exam-plan.md`
- [ ] `work/sitting-2.png`, and any later sittings
- [ ] `work/trend.md`: every sitting from sitting 1 on, with what you revised between them, and both unseen mocks
- [ ] `work/mock/` and `work/mock-b/`: `my-answers.md` and `review.md` for each
- [ ] `work/prompts.md`: every prompt you wrote for this step
- [ ] **Checked:** every score in `trend.md` against its screenshot, and the gate against your two latest sittings
- [ ] `NOTES.md`: the note for Amira: whether you met the readiness gate, and the exam you will book and when (or what you will revise first)
- [ ] `NOTES.md`: how many hours the step took you, and how many sittings (it helps us correct the time estimates)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-27-done` and pushed

## References

- [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/)
- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- Anthropic's [Claude Certified Associate: Foundations exam guide, version 1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)

---

[← Step 26: Revise Your Weak Domains](../step-26-revise-weak-domains/) · [Roadmap](../README.md#roadmap)
