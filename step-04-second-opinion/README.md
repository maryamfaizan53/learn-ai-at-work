# Step 04: A Second Opinion and the Human Check

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Work the way Nisha does in the book's first case. Claude drafts a Copperleaf memo for the bank and grades its own work in rounds against a goal you set, a second AI (ChatGPT, or a fresh Claude chat) reviews it as a second opinion, and you check every fact against Copperleaf's files before it is used. You see what each reviewer catches, and why the last check is always a person's.

> 🍃 **Copperleaf's ask:** Copperleaf's bank wants a one-page summary of what customers owe before it renews the overdraft. Rosa wants it checked by more than one pair of eyes, and she will sign it only if every figure is right.

> ⏱️ **About 5 to 6 hours**, including the reading. Good places to pause: after instruction 2, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Each round is a good stopping point too, because `rounds.md` keeps the history.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Case 1: Nisha's AI Team](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/overview/): the case this step follows.
- [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/): draft, grade and improve in rounds.
- [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/): ChatGPT as the second reviewer, and you as the last check.
- [How the Panaversity team works, "How do you keep the rounds honest?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest): what each grade means, and limiting the rounds.
- [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/): the questions you answer in your notes.
- [Lab: take Nisha's method to 2.0](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/lab-take-nishas-method-to-2-0/): the book's version of this step. The Copperleaf job below replaces it; doing both is optional extra practice.
- [Exhibits](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/exhibits/): the case's documents, to compare with what you make.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

An AI can grade its own work, and each round usually makes the writing better. But a writer grading itself tends to miss its own blind spots, and better writing is not the same as true writing. Nisha's method adds two more pairs of eyes: a **second opinion** from a different AI, which notices different things, and a **human check** of every fact, which is the only check that can say "this figure is right" and mean it.

A summary for a bank is exactly where this matters. A wrong figure there is not a typo: it is a false statement to a lender, signed by Rosa.

## What you will learn

- How to set a goal and a grading guide before the AI writes, so a grade means something.
- How to run rounds of draft, grade and improve, and when to stop.
- What a second opinion from another app adds, and what it can't do.
- How to fact-check a document line by line against its sources.

## What you will make

- `work/goal.md`: the goal and grading guide, written before the first draft
- `work/bank-summary.md`: the final one-page summary
- `work/rounds.md`: each round's grade and what changed
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat), and what you did with each point
- `work/fact-check.md`: every figure and claim in the summary, its source, and whether you confirmed it
- `NOTES.md`: your answers to the case's discussion questions, and what each reviewer caught

## Key concepts

- **Goal:** what a finished piece of work must achieve, written before the work starts, so it can be graded.
- **Round:** one cycle of draft, grade against the goal, and improve.
- **Writer and reviewer:** two separate threads, one that writes and one that only grades, so the grader isn't marking its own work as it writes.
- **Second opinion:** a review by a different AI, which tends to catch different mistakes.
- **Human check:** a person confirming each fact against its source before the work is used. It is never skipped.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and ask for the writer thread.** Sync your fork and pull in GitHub Desktop. In your project's main chat, ask Claude to start a thread for this step called `Step 04 writer`, and to send instructions 2, 3 and 5 to it ([Finding things in the apps](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) shows how).

This step is the [Dr. Gilsdorf method](../step-02-three-deliverables/README.md#do-it-with-claude) from step 2 ([How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-improve-the-work) in the book), done properly: a goal and grading guide written first, a separate reviewer thread that grades each round, and a second AI (ChatGPT) for the independent review at the end. Each round's grade goes in `work/rounds.md`.

**2. Write the goal first.** Paste:

```text
I'm doing Step 04 of the bootcamp. Before any drafting, help me write step-04-second-opinion/work/goal.md: the goal and grading guide for a one-page summary of what Copperleaf's customers owe, for its bank, as of Monday 2 November 2026.

The summary must: give the total owed and how much is overdue, by age band; name the largest single exposure; say what the credit policy does about late accounts; be true to the figures in step-02-three-deliverables/work/claude/figures.csv and the policy in copperleaf/policies/credit-and-collections-policy.md; and contain nothing a bank would need explained.

Write the guide as five criteria, each graded 1 (not yet), 2 (meets) or 3 (exceeds), with what each grade means. Show it to me before saving. Don't change anything else. Never commit or push.
```

Read the guide. Change anything that doesn't match what Rosa and the bank need, then reply `Save it`.

**3. Draft, round 1.** Paste:

```text
Draft step-04-second-opinion/work/bank-summary.md against work/goal.md, using only figures.csv and the policy. Put a short "Sources" line at the end naming the files. Then stop: don't grade it in this thread.
```

**4. Ask for the reviewer thread.** In the main chat, ask Claude for a second thread, `Step 04 reviewer`, that sees only this message ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), and paste:

```text
You are the reviewer for Step 04. Read step-04-second-opinion/work/goal.md and step-04-second-opinion/work/bank-summary.md. Grade the summary on each criterion (1, 2 or 3), quoting the line that earns or loses each grade, and list the three changes that would most improve it. Check every figure you can against step-02-three-deliverables/work/claude/figures.csv. Write your grades into step-04-second-opinion/work/rounds.md under "Round 1". Don't edit the summary. Never commit or push.
```

**5. Improve, and stop after three rounds.** In the main chat, ask Claude to send this to the writer thread:

```text
Read work/rounds.md, round 1, and improve the summary. Change only what the review asks.
```

Then ask the reviewer for round 2 (`Grade it again under "Round 2".`). Stop when every criterion is at least 2, or after three rounds, whichever comes first. More rounds tend to polish the writing, not fix the facts.

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

In this step, the second AI plays a different role: it is the **second opinion**.

1. **Best: Codex on the same folder.** If you have Codex, OpenAI's agent app, open your `learn-ai-at-work` folder in it, so it reads `work/goal.md`, `work/bank-summary.md`, `step-02-three-deliverables/work/claude/figures.csv` and the policy exactly as they are, and add to the prompt below: `Review only. Don't change any files.` **Otherwise:** in your ChatGPT project (or, without one, a new chat), attach those four files, or a zip of them that you ask Claude to make.
2. Paste:

```text
You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.
```

3. Save its answer as `work/chatgpt-review.md`. Under each point, add one line: *accepted*, *rejected* (and why) or *checked, not a problem*.
4. Give the accepted points to the writer thread in Claude and ask it to make only those changes.

## Check it

This is the human check. It comes last, and nobody else can do it.

- [ ] **Make the fact-check list.** Copy every figure and every policy claim in the final summary into `work/fact-check.md`, one per line.
- [ ] **Trace every figure.** For each figure, write where it comes from (`figures.csv`, a band total, a customer total) and confirm it yourself. Add up at least the total owed and the overdue total in your spreadsheet.
- [ ] **Trace every policy claim.** Open the policy at the section and confirm it says that.
- [ ] **The largest exposure is right.** Find the customer with the largest balance in `figures.csv` yourself, and compare it with its limit in `customers.csv`.
- [ ] **Nothing extra.** No figure or claim in the summary that you couldn't trace. Remove or fix any that you couldn't.
- [ ] **Mark it.** At the end of `work/fact-check.md`, write "Checked by <your name>, <date>". Only now could Rosa sign.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Eleven short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all eleven against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** Claude drafts a client proposal and then grades it 9/10 against the goal. The manager asks whether that grade means it's ready. What is the best answer? *Choose one.*

- **A.** Yes, once Claude reviews its own draft again and records the checks it ran
- **B.** No: a self-grade is an opinion; get an independent review and check the facts
- **C.** Yes: 9/10 is above the team's usual bar and the goal was written first
- **D.** Only if a second, stronger model reviews it and gives the same grade or higher

**2.** A marketing lead wants better reviews of AI drafts. Which setup gives the most independent review? *Choose one.*

- **A.** The same chat reviews the draft twice, with a fresh, stricter prompt each time
- **B.** A separate thread reviews it, after reading the writer's grades for context
- **C.** A separate thread or AI grades it against the goal, without the writer's grades
- **D.** The writer reviews its draft, then a stronger model confirms the writer's grade

**3.** A second AI and Claude both approve a report. One figure still differs from the source spreadsheet. What should happen? *Choose one.*

- **A.** Correct the figure from the source; a failed fact check outweighs approvals
- **B.** Remove the figure and send the rest: both reviewers approved the report
- **C.** Ask a third AI to check the figure and go with whichever side it agrees with
- **D.** Accept it as approved, recording both reviews and the figure for the owner

**4.** Before asking Claude to draft a board update, what should the writer set down first so that each round can be graded? *Choose one.*

- **A.** The reviewer AI to use, so every round is graded by the same reviewer
- **B.** A target length, so each round can be scored on whether it is concise
- **C.** The model and effort level, so the rounds can be compared fairly
- **D.** The goal: what the finished update must achieve, and for whom

**5.** A writer's draft keeps scoring 8/10 but the manager feels it misses the point. What is most likely wrong? *Choose one.*

- **A.** The model is too weak to reach a 9, so a stronger one should write it
- **B.** The goal written before the work doesn't capture what the manager needs
- **C.** The grader is too strict, so the score understates how good the draft is
- **D.** The draft needs more rounds; scores usually rise past 8 after a few more

**6.** A reviewer AI says a market report "looks accurate." What should the manager still do? *Choose one.*

- **A.** Ask the writer AI whether it agrees with the reviewer's verdict
- **B.** Ask the reviewer for a score, so "accurate" becomes measurable
- **C.** Check each fact and figure against its source herself, before use
- **D.** Send it out: an independent reviewer has now checked it

**7.** A company policy forbids sending client documents to a second AI vendor. A team wants a second opinion. What should they do? *Choose one.*

- **A.** Send it to the second vendor: a review is a short, one-off use
- **B.** Remove client names, then send it to the second vendor for review
- **C.** Skip the second opinion and rely on the writer's own grades this time
- **D.** Use a fresh, separate Claude chat as the reviewer, within policy

**8.** Which TWO make a round of review honest? *Choose two.*

- **A.** The reviewer doesn't see the writer's own grades
- **B.** The goal is updated each round to reflect the draft
- **C.** The reviewer grades against a goal written beforehand
- **D.** The writer suggests a score for the reviewer to check

**9.** After five rounds a draft reaches 9.5/10, but one quoted statistic can't be found in any source. What should happen? *Choose one.*

- **A.** Correct or remove it, or mark it unverified, before it goes out
- **B.** Run a sixth round: more rounds will fix the statistic too
- **C.** Keep it: a 9.5 grade shows the rest of the draft is sound
- **D.** Ask the reviewer whether the statistic sounds plausible for the field

**10.** Why use one thread to write and a separate thread to grade? *Choose one.*

- **A.** It costs less, because each thread uses a smaller context window
- **B.** So that each thread can run on a different model and effort level
- **C.** Because one thread can't hold both the draft and the grading notes
- **D.** So the grader isn't marking its own work, which keeps the grade fair

**11.** A writer has run three rounds. The grade went 7, 8.5 and 8.5, and every fact checks out against its source. What should happen next? *Choose one.*

- **A.** Stop the rounds and send the draft on for the person's final check
- **B.** Keep going until the grade reaches 10, however many rounds it takes
- **C.** Write a new, easier grading guide so the next round scores higher
- **D.** Ask the reviewer AI to grade again until both reviewers agree on 9

### Answers

<details>
<summary>Open the answers only after you have answered all eleven</summary>

**1. B.** A writer grading its own work is not a check. Use a separate reviewer and a person's check of each fact against its source. Another self-review with its checks recorded (A), a high score against the goal (C) or another model's grade (D) is still opinion. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**2. C.** Independence means a reviewer that didn't write the draft and hasn't seen its grades. The same chat (A), a reviewer who reads the grades (B) and a model confirming the writer (D) all let the writer's view leak into the review. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**3. A.** A failed check always outweighs a grade. Removing a needed figure (B) goes too far, a third AI (C) is still opinion, and accepting it with a record for the owner (D) ships a known error. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**4. D.** Rounds need a goal written before the work starts; without it, a grade has nothing to measure against. The reviewer (A), the length (B) and the model (C) are details that don't define success. *Domain 1: Task Definition and Prompting. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**5. B.** A grade measures against the written goal; if the goal is wrong, every round improves the wrong thing. A stronger model (A), a gentler grader (C) or more rounds (D) still aim at the wrong target. *Domain 1: Task Definition and Prompting. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**6. C.** The human check is never skipped. Asking the writer (A), getting a score (B) or treating another AI's verdict as a check (D) is still opinion, not verification. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**7. D.** Share across providers only when policy allows; a fresh chat gives an independent review within policy. A one-off use (A) is still a breach, removing names (B) still sends the document, and self-grades (C) aren't a second opinion. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**8. A, C.** A fixed goal and an independent reviewer keep rounds honest. A goal that moves with the draft (B) and a score suggested by the writer (D) both let the writer shape its own grade. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**9. A.** A failed check outweighs a grade. More rounds (B) don't verify a fact, a high grade (C) says nothing about this one, and plausibility (D) isn't evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**10. D.** Separating writer and reviewer avoids self-grading bias. Cost (A), mixing models (B) and space (C) aren't the reason. *Domain 4: Workflow Design and Integration. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**11. A.** When the grade levels off and the checks pass, more rounds add little: stop and hand it to the person who checks it. Chasing a 10 (B) wastes rounds, changing the guide (C) makes the grade meaningless, and regrading until agreement (D) is opinion-shopping. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-04: bank summary with a second opinion` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-04-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/goal.md`, written before the first draft (your commit history may show it; it doesn't have to yet)
- [ ] `work/bank-summary.md` and `work/rounds.md`, with no more than three rounds
- [ ] `work/chatgpt-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted, rejected or checked
- [ ] `work/fact-check.md`, with every figure and claim traced
- [ ] **Checked:** every figure and policy claim in the summary traced to its source by you
- [ ] `NOTES.md`: your answers to the case's [questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/), and one thing each reviewer (Claude, the second reviewer, you) caught that the others didn't
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-04-done` and pushed

## References

- [Case 1: Nisha's AI Team](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/overview/)
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/)
- Copperleaf's [customer list](../copperleaf/customers.csv) and [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 03: Behind the Screen: A Safe Desk for the Work](../step-03-behind-the-screen/) · [Roadmap](../README.md#roadmap) · [Step 05: An Overnight Job for a Client →](../step-05-overnight-client-job/)
