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

> 📝 **Practice in the CCAO-F 1.1 style.** Ten short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all ten against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** Claude drafts a client proposal and then grades it 9/10 against the goal. The manager asks whether that grade means it's ready. What is the best answer? *Choose one.*

- **A.** No: a grade is an opinion; get an independent review and check each fact against its source before it goes out
- **B.** Ask Claude to grade it again
- **C.** Yes, 9/10 is above the bar
- **D.** Only if a stronger model gives the same grade

**2.** A marketing lead wants better reviews of AI drafts. Which setup gives the most independent review? *Choose one.*

- **A.** The writer reviews its draft twice
- **B.** The same chat writes and then reviews
- **C.** The reviewer sees the writer's grades first to save time
- **D.** A separate thread or a different AI reviews the draft against the written goal, without seeing the writer's own grades

**3.** A second AI and Claude both approve a report. One figure still differs from the source spreadsheet. What should happen? *Choose one.*

- **A.** Accept the report, since two AIs agreed
- **B.** Remove the figure and leave the rest
- **C.** Ask a third AI to break the tie
- **D.** Correct the figure from the source; a failed fact check outweighs any number of approvals

**4.** Before asking Claude to draft a board update, what should the writer set down first so that each round can be graded? *Choose one.*

- **A.** The goal: what the finished update must achieve, for whom
- **B.** The name of the reviewer AI
- **C.** A word count only
- **D.** The model to use

**5.** A writer's draft keeps scoring 8/10 but the manager feels it misses the point. What is most likely wrong? *Choose one.*

- **A.** The goal written before the work doesn't capture what the manager needs
- **B.** The model is too weak
- **C.** The draft is too short
- **D.** The grader is too strict

**6.** A reviewer AI says a market report "looks accurate." What should the manager still do? *Choose one.*

- **A.** Ask the writer if it agrees
- **B.** Ask the reviewer again
- **C.** Nothing
- **D.** Check each fact and figure against its source herself

**7.** A company policy forbids sending client documents to a second AI vendor. A team wants a second opinion. What should they do? *Choose one.*

- **A.** Send it anyway
- **B.** Paste it into a public forum
- **C.** Use a fresh, separate Claude chat as the reviewer, within policy
- **D.** Skip review

**8.** Which TWO make a round of review honest? *Choose two.*

- **A.** The writer chooses its own score
- **B.** The reviewer doesn't see the writer's own grades
- **C.** The review is skipped when time is short
- **D.** The reviewer grades against a goal written before the work

**9.** After five rounds a draft reaches 9.5/10, but one quoted statistic can't be found in any source. What should happen? *Choose one.*

- **A.** Ask for a sixth round
- **B.** Lower the target grade
- **C.** Remove or correct the statistic, or flag it as unverified, before it goes out
- **D.** Ship it; the grade is high

**10.** Why use one thread to write and a separate thread to grade? *Choose one.*

- **A.** So the grader isn't marking work it is writing, which keeps the grade independent
- **B.** It is cheaper
- **C.** To use two models
- **D.** Because one thread can't do both

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. A.** A writer grading its own work is not a check. Use a separate reviewer and a human check of the facts. Re-grading (B) or another grade (D) is still opinion. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**2. D.** Independence means a reviewer that didn't write it and hasn't seen its grades. The others let the writer's view leak into the review. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**3. D.** A failed check always outweighs a grade. Agreement between AIs (A, C) is not evidence, and removing a needed figure (B) goes too far. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**4. A.** Rounds need a goal written before the work starts; without it, a grade has nothing to measure against. The others are details. *Domain 1: Task Definition and Prompting. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**5. A.** A grade measures against the written goal; if the goal is wrong, rounds improve the wrong thing. *Domain 1: Task Definition and Prompting. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

**6. D.** The human check is never skipped. Another AI's opinion isn't verification. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**7. C.** Share across providers only when allowed; a fresh chat gives an independent review within policy. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**8. B, D.** A fixed goal and an independent reviewer keep rounds honest. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**9. C.** A failed check outweighs a grade. More rounds (A) don't verify a fact. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**10. A.** Separating writer and reviewer avoids self-grading bias. *Domain 4: Workflow Design and Integration. Read:* [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/)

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
