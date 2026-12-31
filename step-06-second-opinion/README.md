# Step 06: A Second Opinion and the Human Check

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 06` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Work the way Nisha does in the book's first case. Claude drafts a Copperleaf memo for the bank and grades its own work in rounds against a goal you set, a second AI (ChatGPT, or a fresh Claude chat) reviews it as a second opinion, and you check every fact against Copperleaf's files before it is used. This is the Dr. Gilsdorf method in full. Last, you make the checked summary into a doc and save the PDF copy the bank would get. You see what each reviewer catches, and why the last check is always a person's.

> 🍃 **Copperleaf's ask:** Copperleaf's bank wants a one-page summary of what customers owe before it renews the overdraft. Rosa wants it checked by more than one pair of eyes, and she will sign it only if every figure is right.

> ⏱️ **About 3½ to 4½ hours**, including the reading. Good places to pause: after instruction 2, after instruction 5, and after instruction 6. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Each round is a good stopping point too, because `rounds.md` keeps the history.

> ⭐ **Core path: about 1½ to 2½ hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 4.** In class: instructions 1 to 4, the first improvement round, and 7a (the sixth rule, which step 07 copies into its cloud project in the same class). At home: further rounds (three at most), the second opinion (it stays on this route) and instructions 6 to 8, the must-read lesson, the Check yourself round, the practice questions and the Finish ([class 4 workspace](../docs/classes/class-04.md); [how the semester edition works](../docs/semester-edition.md)).

> 🎯 **The AI skill in this step:** improving a piece of writing with AI in graded rounds (the Dr. Gilsdorf method), getting a second opinion from an AI that never saw the work, and doing the human check that always comes last. Copperleaf is only the material. The facts below are all the receivables knowledge this step needs.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. Every figure comes from your checked `step-04-three-deliverables/work/claude/figures.csv`, and each customer's credit limit from `copperleaf/customers.csv`.
> - The bank wants one page: the total owed, how much is overdue by age band, the largest single exposure, and what the credit policy does about late accounts (sections 4 and 5).
> - Rosa signs the summary only if every figure is right.
> - **If your step 04 figures didn't pass their checks,** don't stop to redo step 04. Use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead: wherever a prompt names `step-04-three-deliverables/work/claude/figures.csv`, write `step-05-behind-the-screen/start/figures.csv`, and say so in `NOTES.md`.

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

### The Dr. Gilsdorf method

Good writing is rewritten, many times, in small steps. Zia Khan, who leads this bootcamp, learned this from Dr. Gilsdorf, a business communication professor at Arizona State University, and calls this way of working with AI the **Dr. Gilsdorf method**: ask the best model you have to run the checks and grade your work, improve it a little, and repeat; then, as a last step, give it to a *different* AI for an independent review and bring that review back. Iteration is the key. The book describes it in [How the Panaversity team works, "How do we improve the work?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-improve-the-work), and Nisha's case is the same method at work. In this step you use it in full, and you use it on everything you write from now on.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/gilsdorf-method-dark.png">
  <img src="../assets/gilsdorf-method-light.png" alt="Start with your draft. Ask the best AI you have to run the checks, such as every figure matching its source, and grade the work out of 10. Improve it in one small step, then check and grade again, and repeat until every check passes and the grade reaches 9.5. Then give the work to a different AI for an independent review, without the first AI's grades, paste that review back into your first AI, fix what is right and run the checks again. You check the facts and read every change before you commit it. A failed check always outweighs a grade." width="100%">
</picture>

> ⚠️ **A grade is an opinion, not a check.** An AI can give a high grade to a summary with a wrong number in it, and two AIs can disagree. The method makes writing clearer; it doesn't make facts true. You still check every figure yourself (see [Check it](#check-it)). And only share work with another AI company when you are allowed to: Copperleaf's files are made up, but at your own job, confidential content stays with the tools your organization has approved.

## What you will learn

- How to set a goal and a grading guide before the AI writes, so a grade means something.
- How to run rounds of draft, grade and improve, and when to stop.
- What a second opinion from another app adds, and what it can't do.
- How to make an AI show where every fact comes from, and which facts to confirm yourself.

## What you will make

- `work/goal.md`: the goal and grading guide, written before the first draft
- `work/bank-summary.md`: the final one-page summary
- `work/rounds.md`: each round's grade and what changed
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat), and what you did with each point
- `work/fact-check.md`: every figure and claim in the summary, its source, and whether you confirmed it
- The doc **Bank summary** in Claude, made from your checked summary, and its PDF copy `work/bank-summary.pdf`, the version Rosa would sign
- Your Worker's sixth rule: anything for someone outside Copperleaf comes with a fact-check list
- `NOTES.md`: your answers to the case's discussion questions, and what each reviewer caught
- `work/checker-figures.md`: the work-checker skill's report on the summary's figures, unedited, with Claude's review beside it

## Key concepts

- **The Dr. Gilsdorf method:** improving a piece of work in many small rounds, by asking the best available AI to run the checks and grade it each time, and finishing with an independent review from a different AI.
- **Goal:** what a finished piece of work must achieve, written before the work starts, so it can be graded.
- **Round:** one cycle of draft, grade against the goal, and improve.
- **Writer and reviewer:** two separate threads, one that writes and one that only grades, so the grader isn't marking its own work as it writes.
- **Second opinion:** a review by a different AI, which tends to catch different mistakes.
- **Human check:** a person confirming each fact against its source before the work is used. It is never skipped.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork and pull in GitHub Desktop, then open your project's main chat. You stay in the main chat for the whole step: you paste every prompt there, and the coordinator runs the work in two threads it starts for you, a **writer** and a **reviewer** that never sees the writer's thread ([Finding things in the apps](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) shows where threads appear). You don't need to open the threads or carry messages between them, though you can open them to watch. No coordinator yet? Use Step 00's [stand-in](../step-00-readiness-check/README.md#no-coordinator-yet-the-stand-in): your `Coordinator` session writes the writer's and reviewer's briefs, and you run each in its own named session.

This step is the [Dr. Gilsdorf method](#the-dr-gilsdorf-method) done in full: a goal and grading guide written first, a separate reviewer that grades each round, and a second AI for the independent review at the end. Each round's grade goes in `work/rounds.md`. Your project instructions already hold your five rules (quote the line, rules in force, control totals, figures from the checked file, draft only), so the prompts don't repeat them.

**2. Write the goal first.** Paste:

```text
Start a thread called "Step 06 writer" and use it for everything I ask you to write in this step. Before any drafting, help me write step-06-second-opinion/work/goal.md: the goal and grading guide for a one-page summary of what Copperleaf's customers owe, for its bank, as of Monday 2 November 2026.

The summary must: give the total owed and how much is overdue, by age band; name the largest single exposure; say what the credit policy does about late accounts; be true to the figures in step-04-three-deliverables/work/claude/figures.csv and the policy in copperleaf/policies/credit-and-collections-policy.md; and contain nothing a bank would need explained.

Write the guide as five criteria, each graded 1 (not yet), 2 (meets) or 3 (exceeds), with what each grade means. Show it to me before saving.
```

Read the guide. Change anything that doesn't match what Rosa and the bank need, then reply `Save it`.

**3. Draft, round 1.** Paste:

```text
In the Step 06 writer thread, draft step-06-second-opinion/work/bank-summary.md against work/goal.md, using only figures.csv and the policy. Put a short "Sources" line at the end naming the files. Then stop: the writer never grades its own draft.
```

**4. Get it graded.** Paste:

```text
Start a second thread called "Step 06 reviewer". It must see only these instructions, not the writer's thread. When it finishes, tell me its grades.

You are the reviewer for Step 06. Read step-06-second-opinion/work/goal.md and step-06-second-opinion/work/bank-summary.md. Grade the summary on each criterion (1, 2 or 3), quoting the line that earns or loses each grade, and list the three changes that would most improve it. Check every figure you can against step-04-three-deliverables/work/claude/figures.csv. Write your grades into step-06-second-opinion/work/rounds.md under "Round 1". Don't edit the summary.
```

**5. Improve, and stop after three rounds.** Each round is one paste in the main chat:

```text
Next round. Ask the Step 06 writer thread to read step-06-second-opinion/work/rounds.md, the latest round, and improve the summary, changing only what the review asks. Then ask the Step 06 reviewer thread to grade it again under the next round's heading. Tell me the new grades and what changed.
```

Stop when every criterion is at least 2, or after three rounds, whichever comes first. More rounds tend to polish the writing, not fix the facts.

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

In this step, the second AI plays a different role: it is the **second opinion**.

1. **Best: Codex on the same folder.** If you have Codex, OpenAI's agent app, open your `learn-ai-at-work` folder in it, so it reads `work/goal.md`, `work/bank-summary.md`, `step-04-three-deliverables/work/claude/figures.csv` and the policy exactly as they are, and add to the prompt below: `Review only. Don't change any files.` **Otherwise:** in your ChatGPT project (or, without one, a new chat), attach those four files, or a zip of them that you ask Claude to make.
2. Paste:

```text
You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.
```

3. Save its answer as `work/chatgpt-review.md`. Under each point, add one line: *accepted*, *rejected* (and why) or *checked, not a problem*.
4. In your main chat, ask Claude to have the Step 06 writer thread make only the accepted changes.

A second opinion tells you where to look. It doesn't prove anything: two AIs can make the same mistake, and agreeing doesn't make them right. The proof is the human check that comes next.

**6. The human check.** It comes last, and nobody else can do it. You don't copy the figures out by hand, and you don't redo work you checked in step 04: you make the AI show where each figure and claim comes from, then confirm the few that are new. Start with the figures: in your Step 06 thread, paste

```text
Use the work-checker skill's figures command on step-06-second-opinion/work/bank-summary.md against step-04-three-deliverables/work/claude/figures.csv, saved as step-06-second-opinion/work/checker-figures.md, with your review beside it. Don't edit the report, and don't fix anything.
```

Every figure the [work-checker skill](../docs/work-checker.md) can't place is a line to look into first. Then, for the claims, in your main chat, paste:

```text
Ask the Step 06 writer thread to make step-06-second-opinion/work/fact-check.md from the final bank-summary.md: every figure and every policy claim, one per line, each with exactly where it comes from (the row or band in figures.csv, the row in customers.csv, or the policy section and the exact line), and an empty column "Confirmed by me". Then list any sentence of the summary that has no line, and any policy section 4 or 5 rule that the summary leaves out. When I tell you what I found for a line, write my words in "Confirmed by me". Never fill it in yourself.
```

Then confirm, line by line, and tell the thread what you found for each:

1. **Figures checked in step 04.** The total owed, the overdue total and each band total are already in your `step-04-three-deliverables/work/my-checks.md`. Compare each with that row: same figure, unrounded. No adding up again.
2. **The largest exposure.** Sort `figures.csv` by customer, or filter one customer, to confirm which owes the most and how much (you checked one customer's total in Step 00, check 1), and find its limit in `customers.csv` with **Ctrl+F** or **Command+F**.
3. **Every figure either reviewer questioned.** Find it at the source the list names.
4. **Every policy claim.** Open the policy in your fork on GitHub and find each quoted line with Ctrl+F or Command+F. Ask the two questions: is it the rule in force, and does the summary say everything the line says, and nothing more?
5. **What's missing.** Read the thread's list of untraced sentences and left-out rules. Remove or fix every untraced sentence, and decide whether each left-out rule matters to a bank.

At the end of `work/fact-check.md`, write "Checked by <your name>, <date>". Only now could Rosa sign.

**7. Make the bank's copy, and check it too.** As in step 04, a bank gets a fixed copy, not your working file. In your main chat, paste:

```text
Ask the Step 06 writer thread to make a doc called "Bank summary" from step-06-second-opinion/work/bank-summary.md, word for word, with no changes, and save a PDF copy in step-06-second-opinion/work/bank-summary.pdf.
```

If saving into the folder fails, or you are on the free route, export the PDF from the doc yourself (the arrow beside its name, then **Export**) and move it into `work/`. Open the PDF and find the total owed, the overdue total and the largest exposure: each should be your confirmed figure. If you change the summary later, check it again and save a new PDF.

**7a. Keep a rule, and see it work.** Paste in your main chat:

```text
Ask the Step 06 writer thread to suggest one line for our project instructions that makes this step's human check easier every time, such as "Anything written for someone outside Copperleaf comes with a fact-check list: every figure and policy claim on its own line with its exact source, and a column for the person who checks it." Show it; don't add it yourself.
```

Don't add it yet. First see what your Worker does without it. In your project's main chat, send:

```text
In a new thread that sees only this message: write Copperleaf's bank a three-line note on how much customers owe as of 2 November 2026. Use only the files in this folder, no connectors or web search.
```

Open that thread and read its own reply: could you check its note in five minutes? Now add the line to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)). It is your Worker's sixth rule. Send the same message again, open the new thread, and compare: the note should now arrive with its own fact-check list, every figure from the checked file (your fourth rule). If it doesn't, tighten the line and try once more. Write the before and after at the end of `work/fact-check.md`. From now on, anything leaving Copperleaf arrives ready for your human check.

**8. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/) round on your own, without AI help. Then paste in your main chat:

```text
Ask the Step 06 writer thread to help me finish step-06-second-opinion/NOTES.md, in the layout of docs/notes-template.md. It should ask me one at a time, push back once on a vague answer, and write my words:
1. My answers to the case's questions for discussion: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/
2. One thing each reviewer (the Claude reviewer, the second opinion, me) caught that the others didn't. Ask me; don't answer for me.
3. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
4. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
5. What I learned.
6. What was hard, and how I got past it.
7. What I'll learn next on my own.
```

## Check it

You recorded these as you went, so this is one read of `work/rounds.md`, `work/chatgpt-review.md` and `work/fact-check.md`.

- [ ] **The goal came first,** and no more than three rounds, each graded by the reviewer thread, never by the writer.
- [ ] **Every second-opinion point is marked** accepted, rejected (with why) or checked, and only the accepted ones were changed.
- [ ] **Every line of the fact-check list has your result,** in your words: the step 04 figures matched your checked rows, the largest exposure and its limit found, every questioned figure found at its source, and every policy line found, in force, with nothing left out or added.
- [ ] **Nothing untraced.** Every sentence the thread listed as untraced is fixed or gone, and you decided on every left-out rule.
- [ ] **Signed and copied.** The list ends "Checked by …", and the PDF shows your confirmed figures.
- [ ] **The rule works.** Your project instructions have the sixth rule, and the fresh thread's note came back with its own fact-check list after you added it.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

The figures come from step 04: **36,878.25** owed in all, **17,765.64** overdue (1 to 90 days), with INV-4199's **1,084.06** on its own line as disputed. The largest single exposure is **Harbourline Hotels Group**, **10,211.79** (the Step 00 figure), against a credit limit of **25,000**. On late accounts, section 4.1 puts an account on hold when any invoice is more than 60 days overdue (Harbourline's INV-4141 is at 72 days), and because Harbourline's limit is above 10,000, section 4.3 says the Owner is told the same day. Section 5.1 gives the reminder schedule. A summary that rounds a figure, puts the disputed invoice in a band, quotes Appendix A's superseded rules or leaves out the 4.3 point has something to fix.

</details>

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me which comment from the second AI I accepted, which I refused and why. Then ask me what I checked against the files that no AI could check for me. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-06.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 06 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all twelve on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 06.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 06.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: The autumn catalogue

> Halina makes the autumn catalogue of Jarzębina Press, a publisher in Kraków, Poland. It presents 24 new books to bookshops. One Claude thread writes the texts, and a second thread grades them out of 10 for accuracy, clarity and interest.
>
> Before the first draft, Halina wrote the goal: "A bookseller can choose in two minutes what to order." After round 3 the grades are 9.5, 9.5 and 9.2. The third review asked only for small changes of wording.
>
> This morning, after round 3, Halina compared every price in the catalogue with today's price list from the sales department. All 24 agree.
>
> **Constraints**
>
> 1. The goal is 9.5 in each area, with a limit of three rounds.
> 2. The catalogue goes to the printer at 5 p.m. today.
> 3. The authors' contracts let the press use Claude. No other AI company may see a text before the book is out.

**1.** It is 11 a.m. What should Halina do about the 9.2 for interest? *Choose one.*

- **A.** Accept the gap, and write it down
- **B.** Run a fourth round for interest
- **C.** Ask the reviewer to grade it again
- **D.** Change the goal for interest to 9

**2.** Halina wants a second opinion before the catalogue leaves. Who should give it? *Choose one.*

- **A.** The reviewer thread, with a stricter guide
- **B.** ChatGPT, also without the grades so far
- **C.** A new Claude chat, without the grades so far
- **D.** ChatGPT, with all of the authors' names taken out

**3.** The second opinion says: "89 zloty for book 7 looks too high for a paperback. Probably a mistake." What should Halina do with this point? *Choose one.*

- **A.** Take the price out until sales confirms it
- **B.** Mark it as checked, and keep the price
- **C.** Look up the price at the source again
- **D.** Ask the writer thread which price is right

#### Case 2: Avocados for Rotterdam

> Milagros writes the product sheet of Valle Quilca Foods, which exports fruit from Arequipa in Peru. The sheet goes to five buyers in Rotterdam. Last year, three of the five wrote back to ask in which weeks the fruit can be delivered.
>
> This year's goal says: "A buyer sees the price, the quality and the delivery weeks at first sight." Claude wrote two pages. A separate reviewer thread gave 9.6 for language, 9.5 for completeness, and 7.8 for "at first sight". The delivery weeks are in the last line of page two.
>
> Claude had two sources: the price file, which also gives the delivery weeks, and a scanned laboratory report. It left out one claim, that the farms use 30 percent less water than in 2020, and noted: "Not in my two sources."
>
> **Constraints**
>
> 1. The sheet leaves on Monday, after the director has signed. Today is Thursday.
> 2. Besides the delivery weeks, which Milagros has checked, the sheet has 18 facts to confirm: 12 prices, and 6 results from the laboratory.
> 3. The checking tool compared all 12 prices with the price file, and they agree. It can't read scanned pages.

**4.** The director says, "Good text, but the buyers will write back again." What should Milagros change first? *Choose one.*

- **A.** The reviewer thread, for a stronger model
- **B.** The draft, in a round on its lowest grade
- **C.** The goal that the reviewer grades against
- **D.** The length, from two pages to one

**5.** Milagros has 30 minutes today to check facts by hand. What is the best place to start? *Choose one.*

- **A.** With a grade for each of the facts
- **B.** With the first nine facts in order
- **C.** With the prices, as they cost most
- **D.** With the laboratory results

**6.** The sales team wants the water claim back, because buyers like it. What should Milagros do? *Choose one.*

- **A.** Ask a second AI whether it is likely
- **B.** Put it back, with the word "about"
- **C.** Leave it out, as Claude found no source
- **D.** Look for it in other company records

#### Single questions

**7.** A team lead writes a guide, so that a reviewer thread can grade a sales report. Which line for "accuracy" gives the most useful grade? *Choose one.*

- **A.** "Every figure can be found in the finance file."
- **B.** "The figures look right to an experienced reader."
- **C.** "The report has no more than three wrong figures."
- **D.** "The report is precise, careful and well researched."

**8.** A manager gives a tender text to a second AI for review. The company allows both AIs. Besides the text, which TWO things should the second AI get? *Choose two.*

- **A.** The writer's list of what has been checked
- **B.** The files that the text takes its facts from
- **C.** The goal, as it was before the first draft
- **D.** The first AI's grades, to compare them with

**9.** Two AIs give a yearly report 9.5. A check in the accounts then shows that one total is 300 euros too high. The report is due in an hour. What should the author do? *Choose one.*

- **A.** Ask a third AI to work out the total from the report
- **B.** Send the report now, with a note about the total
- **C.** Correct the total from the accounts, and check again
- **D.** Take the total out, and send the rest of the report

**10.** After a second AI's review, Claude corrects three real mistakes in a leaflet. The checks pass. But Claude's own grade falls from 9.5 to 9.1. What should the editor do? *Choose one.*

- **A.** Take the average of all the grades
- **B.** Run some more rounds until it is 9.5 again
- **C.** Go back to the version that had the 9.5
- **D.** Keep the new version, whatever the grade

**11.** A second AI returns 18 points on a staff guide. Some are good, some use heavy legal words, and some add new topics. What should the author do before the writer thread gets them? *Choose one.*

- **A.** Pass on only the points about wrong facts
- **B.** Mark each point as accepted, changed or refused
- **C.** Pass on the points that both of the AIs agree about
- **D.** Pass on all points, and read the new version

**12.** Each week one Claude thread writes a client letter, grades it and improves it. The grades are always high. But a colleague keeps finding unclear lines that no grade mentions. Which change to the process helps most? *Choose one.*

- **A.** A second thread grades it, with the writer's notes beside it
- **B.** The same thread grades it, and gives reasons for each grade
- **C.** The same thread grades it, in five rounds instead of three
- **D.** A second thread grades it, without the writer's notes

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. A.** The limit is reached (constraint 1), and the last round found nothing that matters. A gap in a grade may be accepted and noted, while a failed check may not. (B) is right when rounds are left and the review still finds real problems. Here it found only wording. (C) may bring another number for the same text. That improves nothing. (D) makes the numbers fit, but then the grade no longer measures what Halina wanted. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**2. C.** The contracts allow only Claude (constraint 3). A new chat that sees no grades judges the texts for itself, and stays inside the contracts. (A) keeps to the contracts, but it has graded these texts three times, so it isn't a fresh view. (B) is the better choice when the texts may go there, as another company's AI often notices other things. (D) still sends the texts to another company. The contracts protect the texts, not only the names. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [How the Panaversity team works, "What may you send to another AI?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#what-may-you-send-to-another-ai)

**3. B.** Halina has compared this price with today's list from sales, and it agrees. The reviewer has only a feeling about paperbacks, which is weaker than the source. (A) treats a checked fact as an open one, and booksellers need the price in order to choose. (C) is right when a questioned figure hasn't been checked yet. Here it was checked this morning, against today's list. (D) asks for one more opinion on a fact that the source has settled. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**4. B.** The goal already asks for the delivery weeks at first sight, and the reviewer has marked this as the weak place. So the draft has to change, and there is time until Monday. (A) helps when a reviewer misses the problem. This one has found it, with a 7.8. (C) is right when the goal doesn't say what the buyers need to find. This goal names it. (D) may please busy buyers, but a one-page sheet can hide the weeks in its last line too. *Domain 1: Task Definition and Prompting. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/)

**5. D.** No one and nothing has compared the six laboratory results with their source, because the tool can't read the scan (constraint 3). The prices already have a check behind them. (A) gives an opinion on each fact. It doesn't compare any of them with the source. (B) is fair when all the facts are equally open. Here twelve of them have a check, and six have none. (C) sounds right, as a wrong price is expensive. But the tool has just compared all twelve with the file. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**6. D.** Claude looked in two files that say nothing about water. "Not found here" doesn't mean wrong, and there is time until Monday to look where the figure would be. (A) brings a guess. How likely a figure sounds doesn't show that it is true. (B) softens the number, but the buyers still get a claim that nobody has confirmed. (C) is right when the places that should hold the figure have been searched. A price file and a laboratory report aren't those places. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**7. A.** It names something the reviewer can test, figure by figure, and the place to test it. So the grade comes with evidence. (B) asks for an impression. A wrong figure can look right. (C) allows known mistakes, and it doesn't say what a figure is compared with. (D) sounds strict, but each reviewer would read these words in their own way. *Domain 1: Task Definition and Prompting. Read:* [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest)

**8. B, C.** With the goal, the review measures what the text should achieve. With the sources, it can test the facts for itself. (A) may lead the reviewer to trust checks that it could do again itself. (D) pulls the second view toward the first one. The manager can compare the grades afterwards. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "Why ask a second AI?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#why-ask-a-second-ai)

**9. C.** A failed check counts more than any grade. The right total is in the accounts, so an hour is enough to correct it and check the report again. (A) would work from the report that holds the mistake. (B) is honest about the problem, but it sends a mistake that can be corrected in time. (D) is right when the true figure can't be found. Here it is in the accounts. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "What do the grades prove?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#what-do-the-grades-prove)

**10. D.** The three corrections are real, and the checks pass. The grade is an opinion, and it can become stricter after a hard review. (A) mixes grades for two different texts, and it doesn't say which text is better. (B) chases the number. No open problem is named that a round could solve. (C) brings back three known mistakes for the sake of a number. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**11. B.** The author knows the readers and the purpose. Sorting the points first keeps the good ones, and keeps heavy words and extra topics out. (A) keeps the important corrections, but loses good advice on clear writing. (C) makes agreement the test. A point that only one AI saw may be the most useful one. (D) saves time now, but the guide grows, and good and bad changes are hard to separate later. *Domain 2: Output Evaluation and Quality Control. Read:* [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/)

**12. D.** It is hard to grade one's own work, for people and for AI. A separate reviewer that doesn't see the writer's notes has only the text to go by, like the client. (A) is nearer, but the notes explain what the letter should have explained, so unclear lines look clear. (B) makes the grades easier to follow, but the same writer still judges its own lines. (C) repeats the view that has missed these lines each week. *Domain 4: Workflow Design and Integration. Read:* [How the Panaversity team works, "Why ask a second AI?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#why-ask-a-second-ai)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 06 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `fact-check.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-06: bank summary with a second opinion` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/goal.md`, written before the first draft (your commit history may show it; it doesn't have to yet)
- [ ] `work/bank-summary.md` and `work/rounds.md`, with no more than three rounds
- [ ] `work/chatgpt-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted, rejected or checked
- [ ] `work/fact-check.md`, with every figure and claim traced, your result on each line, your sign-off, and the before and after of the rule test
- [ ] `work/bank-summary.pdf`, the PDF copy of your **Bank summary** doc, with the same figures as the checked summary
- [ ] **Checked:** every figure and policy claim in the summary traced to a source; the step 04 figures compared with your checked rows; the largest exposure, every questioned figure and every policy line confirmed by you
- [ ] Your project instructions have the sixth rule: anything for someone outside Copperleaf comes with a fact-check list
- [ ] `NOTES.md`: your answers to the case's [questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/), and one thing each reviewer (Claude, the second reviewer, you) caught that the others didn't
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Case 1: Nisha's AI Team](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/overview/)
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/)
- Copperleaf's [customer list](../copperleaf/customers.csv) and [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 05: Behind the Screen: A Safe Desk for the Work](../step-05-behind-the-screen/) · [Roadmap](../README.md#roadmap) · [Step 07: An Overnight Job for a Client →](../step-07-overnight-client-job/)
