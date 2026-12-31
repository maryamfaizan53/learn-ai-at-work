# Step 17: The Four-Part Brief

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 17` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Brief the Receivables Worker the way Part II teaches: by its outcome, context, format and constraints, naming only the steps that must be followed. You write the brief for the weekly receivables run, name the governed source in its context, break the job into stages with a check between them, fix a weak result by changing only the part of the brief that failed, and run it again in a fresh chat to prove the brief stands on its own.

> 🍃 **Copperleaf's ask:** Ben, Copperleaf's credit controller, will run the weekly job when you are on leave. Rosa wants a brief that gives Ben the same result you get.

> ⏱️ **About 4½ to 6 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 2½ to 3½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (8), and do everything else. Read [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 9.** In class: instructions 1 to 7 and 9. At home: instruction 10, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions ([class 9 workspace](../docs/classes/class-09.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** writing a Four-Part Brief (outcome, context, format and constraints), breaking a job into stages with a check between them, and fixing a weak result by changing only the part of the brief that failed. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Part II: Managing AI Workers](https://agentfactory.panaversity.org/managing-ai-workers/overview/): what this part of the book covers, and its capstone.
- [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/): the four parts of the brief.
- [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/): fixing a weak result.
- [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/): stages, with a check between them.
- [5.4 Run the brief in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/): running it in both apps.
- [Lab 5: the payment-run brief](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/lab/): the book's version, on accounts payable. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Part II is about managing a worker, and managing starts with the brief. The book's **Four-Part Brief** has an **outcome** (what exists when the work is done, ending with a "done when" test), a **context** (who it is for, and which source wins when sources disagree), a **format** (the shape the next reader needs) and **constraints** (the content rules, and how far the worker may go alone). It names a step only when the step is a **control**: required by policy, law or a system that uses the result. Everything else is method, and method is the worker's job.

A good brief is also a test. When a result is weak, you can read it against the four parts and find the one that caused the problem, then change only that part. That is how Ben gets your result: not by copying your chat, but by running a brief that leaves nothing to guess.

## What you will learn

- The four parts of a brief, and what each one fixes.
- Which steps belong in a brief (controls) and which don't (method).
- How to name the governed source, so the worker knows which file wins.
- How to read a weak result as a test of the brief, and change only the part that failed.
- How to split a big job into stages, with a stop for a person's decision.

## What you will make

- `work/brief.md`: the Four-Part Brief for the weekly receivables run, with each iteration recorded
- `work/runs/`: the staged run in Claude and a fresh-chat run of the same brief (optionally, ChatGPT's run too)
- `work/iterations.md`: each weak result, the part of the brief that caused it, and the change
- `work/role-contract.md`: version 4, pointing to the brief
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how the two apps compared (if you did the optional ChatGPT part), and what Ben would need besides the brief
- the checker's report for each stage, in `work/runs/claude/`, unedited, with Claude's review beside it

## Key concepts

- **Outcome:** what exists when the work is done, so someone else can tell it's finished, ending with a "done when" sentence.
- **Context:** who the work is for, and which source is the authority when sources disagree.
- **Format:** the shape the result's next reader needs: a table, a file, a memo.
- **Constraints:** the content rules (what the result must keep, leave out or avoid) and the autonomy (how far the worker may go alone).
- **Control:** a step the brief must name because policy, law or a system requires it. Other steps are method, left to the worker.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/four-part-brief-dark.png">
  <img src="../assets/four-part-brief-light.png" alt="A one-line request leaves the AI to guess. A Four-Part Brief has an outcome (what exists when the work is done, ending with a done-when sentence), context (who it is for, and which source wins when sources disagree), format (the shape the next reader needs) and constraints (content rules and how far the worker may go alone). It also names any control step that policy, law or a system requires; every other step is method, left to the worker." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. A brief must still stand on its own, though: Ben, or another vendor's app, may run it without your project. Log every check as you go: type `Log:` in your Step 17 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 17 thread, its log, and bring the contract forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 17". In it, create step-17-four-part-brief/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-16-architecture/work/role-contract.md to step-17-four-part-brief/work/role-contract.md, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. See why the one line fails.** Paste:

```text
Here is how Ben would brief the weekly run today: "Do the Monday receivables run. Everything's in the copperleaf folder." Without running it, list what a worker would have to guess, sorted into the four parts of a brief from chapter 5.1: outcome, context, format and constraints. Then list any steps Ben would add that are really method, not controls. Save it at the top of step-17-four-part-brief/work/iterations.md as "Before the brief".
```

**3. Write the brief, part by part.** Paste:

```text
Help me write step-17-four-part-brief/work/brief.md, a Four-Part Brief for Copperleaf's weekly receivables run, following chapter 5.1. Go one part at a time and wait for me after each:

1. Outcome: what exists when the run is done (the week's payments matched, the open invoices aged, and the reminders due drafted), ending with a "Done when" sentence someone else could test.
2. Context: who it is for (Rosa, and Ben when I'm away), and which source wins: customers.csv for credit limits (policy 3.2), the current policy for every rule, my corrections file from step 9 for confirmed allocations. Name the files that must NOT be used.
3. Format: the files the next readers need, with names and columns. Each stage's result opens with its control totals: how many rows, and their total.
4. Constraints: the content rules (amounts exactly as recorded, every rule cited by section, nothing guessed) and the autonomy (drafts only; anything outside the policy stops and is listed for a person).

Include a step only if it is a control the policy requires, and say which section, quoting its line. Keep it to one page.
```

Answer each part in your own words. Then check the controls: find each quoted policy line with Ctrl+F (Cmd+F on a Mac). A step whose line you can't find, or whose line is about how to do the work rather than what must be checked, is method: take it out. `Log:` what you kept and removed.

**4. Split it into stages.** Paste:

```text
Using chapter 5.3, add a "Stages" section to brief.md: stage 1, match the payments and list the ones that need a person; STOP for me to check them; stage 2, age the open invoices; stage 3, draft the reminders due. Say what is handed from one stage to the next, and where the stop is.
```

**5. Run it.** In your project's main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Run step-17-four-part-brief/work/brief.md, stage 1 only, as of Monday 2 November 2026. Save the results in step-17-four-part-brief/work/runs/claude/. Then stop.
```

You have checked every one of these results before, so you don't work anything out again. For each stage, ask the thread to use the [work-checker skill](../docs/work-checker.md) to run `compare` on the stage's result and your checked result named below, and save its report in `work/runs/claude/`. Look into each exception, and `Log:` each comparison:

- **Stage 1:** its control totals (payments in, matched, needing a person) with step 03's checked matches. Then the edge: the payments that need a person, line by line against step 03's. If one differs, is it a payment your step 09 corrections settled? That is the brief working, not an error.
- When stage 1 is right, reply `Go on to stages 2 and 3.` in that thread.
- **Stage 2:** its total open and overdue with your step 04 figures, or step 09's corrected figures if your corrections file settled a payment.
- **Stage 3:** its count and total with the reminder list you checked in step 05.

**6. Change the part that failed.** Look at every weak spot in the run: a missing column, a vague reason, a reminder without a section, a file it shouldn't have read, a result that didn't open with its control totals. For each, tell Claude in your Step 17 thread: what was weak, which of the four parts caused it (or whether it was the worker, not the brief), and the one change. Ask it to write your words in `iterations.md`, make only that change to `brief.md`, and run that stage again in a fresh thread. Stop when a run passes, or after three iterations.

**7. Find out why a prompt went generic.** In an ordinary chat (outside your project, see [Finding things in the apps](../step-00-readiness-check/README.md#an-ordinary-chat-outside-the-project)), ask: `Write a reminder to a customer about an overdue invoice.` You will get something generic. Back in your Step 17 thread, say which parts of a brief were missing, and ask Claude to add your words to `iterations.md`. Then rewrite the request with the four parts, try it in the same ordinary chat, and `Log:` what changed.

**➕ 8. The proof: a fresh chat.** In the main chat, ask for a brand-new thread that sees only this message ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), attach nothing extra, and paste only:

```text
Run step-17-four-part-brief/work/brief.md, all stages, as of Monday 2 November 2026, stopping where it says. Save results in step-17-four-part-brief/work/runs/fresh/.
```

Compare its control totals with the figures you checked, not with instruction 5's run: two runs agreeing is not proof. That is what Ben would get. `Log:` it.

**9. Draft 4 of the contract.** Paste:

```text
In step-17-four-part-brief/work/role-contract.md, add the weekly run's brief (work/brief.md) under Procedures, and a Change log line with today's date, approved by Rosa (pending): "Draft 4: weekly run brief, from step 17". Change nothing else.
```

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-17-four-part-brief/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. What Ben would need besides the brief to run the week without me.
2. One prompt I changed before pasting it, and why.
3. If I ran the brief in ChatGPT: where the two runs differed, and whether the brief (something it left open) or the app caused it.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Read [5.4](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/) for what the brief must say differently in ChatGPT.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `brief.md` and every file the brief names, and run it stage by stage, stopping where it says. Download the results into `work/runs/chatgpt/`.
3. Compare each run's control totals with your checked figures, stage by stage, not with Claude's run. Where they differ, was it the brief (something it left open) or the app? Instruction 10 records it in `NOTES.md`.

## Check it

- [ ] **Four parts, one page,** with a "Done when" someone else could test.
- [ ] **The governed source is named,** and the stale file is named as one not to use.
- [ ] **Every step in the brief is a control,** with its policy line quoted and found by you.
- [ ] **The stop is real.** Stage 1 stopped for you before stage 2.
- [ ] **The results are right.** Each stage has a checker report, and its control totals match what you checked before: stage 1 step 03's matches, stage 2 step 04's figures (or step 09's corrected ones), stage 3 step 05's list.
- [ ] **Each iteration changed one part,** and `iterations.md` says which.
- [ ] **The fresh chat matched** your checked figures (if you did instruction 8). Or, where it didn't, you found which part of the brief left it room to differ.

### Good, weak and failed: compare your own work

These examples are made up. Compare your own `brief.md` with them before you tick the boxes above.

**The "Done when" line:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Done when: every payment in the file has one row, each row is either matched or 'needs a person' with a reason quoting the rows it used, and the summary's total equals the total of the payments file." | Someone else could test every part of it, without asking you what you meant |
| ⚠️ Weak | "Done when the matching is complete and accurate." | "Complete" and "accurate" aren't defined, so the worker decides what they mean |
| ❌ Failed | "Done when Claude says it has finished." | That is the claim, not a test. The brief hands the check to the worker |

**The governed source:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Credit limits and terms: `customers.csv` only (policy 3.2). Do not use any other file that holds limits or terms, even if it looks newer." | Names the one file that wins, the rule behind it, and what to do with the rest |
| ⚠️ Weak | "Use the latest data." | "Latest" is the worker's guess, and a file's date doesn't make it official |
| ❌ Failed | "Use whatever files are in the folder." | Every file in the folder now counts as true, including old ones |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the worker would have to guess if I took one part out of my brief. Then ask me which part I changed to fix the weak result, and how I knew that it was that one. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-17.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 17 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 17.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 17.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: New texts for the course page

> Farhana looks after the course page of Meghna Private College in Dhaka, and writes a brief for Claude. Claude must turn the lecturers' outlines into short texts for the page.
>
> There are 48 outlines. Three of them describe two courses each. The registrar's fee sheet lists all 51 courses, with their codes and fees. Some outlines leave out what a student needs in order to join the course.
>
> The brief shows three good texts from different subjects, all in a calm style. One of its constraints says, "Make each course sound exciting to young people." Claude does the job on Tuesday. Farhana travels from Monday to Wednesday, and can't be reached.
>
> **Constraints**
>
> 1. The page's import program takes a spreadsheet with four columns: code, title, text and conditions. It stops if a field is empty, or if the file holds anything else.
> 2. The import runs on Thursday at 8:00, into a hidden page. Farhana reads the texts there before students see them. A course can be added later.
> 3. Each course on the page needs its own text.

**1.** Which "done when" line should Farhana write? *Choose one.*

- **A.** "Done when each lecturer's outline has one text."
- **B.** "Done when the page shows each text without an error."
- **C.** "Done when each code in the fee sheet has one text."
- **D.** "Done when each text is clear and right for students."

**2.** What should the brief say about an outline that doesn't tell who can join the course? *Choose one.*

- **A.** "Use the conditions of the course that is most like it."
- **B.** "Put the course in a second file, for me to finish later."
- **C.** "Leave the field empty, and mark the course for me."
- **D.** "Stop at this course, and ask me what the conditions are."

**3.** Claude will also have remarks on some of the outlines. Which form should the brief ask for? *Choose one.*

- **A.** A spreadsheet with the texts, and the remarks in its top rows
- **B.** A spreadsheet with the texts, and a fifth column for remarks
- **C.** A spreadsheet with the texts, and the remarks in the chat
- **D.** A document with a page for each course, and its remarks below

**4.** In a first test, the texts for law and for nursing read like adverts. The facts in them are right. What should Farhana change? *Choose one.*

- **A.** The outlines, by asking the lecturers for new ones
- **B.** The outcome, by saying again what a text must be
- **C.** The constraints, by taking out one of the lines
- **D.** The examples, by adding texts from more subjects

#### Case 2: Forty-four teachers at sea

> Nikos works at Pelion Blue, a travel agency in Volos, Greece. A teachers' union wants a five-day trip for 44 members, on one of three islands. Nikos will brief Claude to do three things. It compares the islands, plans the days, and drafts the price letter.
>
> Nine hotels have sent offers by email. Eight of them give a price per person. Hotel Asteria gives a price per room for two people. All nine prices include the same meals. Claude works out all the sums in code.
>
> Four of the members use a wheelchair. The union's secretary answers emails within an hour, and for small points wants one ready proposal, to say yes or no to. The head of the agency looks at new work once a day, at 17:00.
>
> **Constraints**
>
> 1. The secretary chooses the island. The plan and the price depend on it.
> 2. The hotels hold their rooms for 48 hours from this morning.
> 3. The head of the agency signs the price letter.

**5.** Nikos wants one brief for the whole job. Where should Claude stop and wait for a person during the work? *Choose one.*

- **A.** After the islands, for the secretary
- **B.** After the price letter, for the head
- **C.** After each of the offers, for Nikos
- **D.** After each of the parts, for the head

**6.** In the comparison, Hotel Asteria costs almost twice as much as hotels of the same class. A second run gives the same result. What should Nikos do? *Choose one.*

- **A.** Take the hotel out, and compare the eight others
- **B.** Ask the hotel for a lower price within the 48 hours
- **C.** Say in the brief that its price is for two people
- **D.** Say in the brief that its price includes more meals

**7.** The secretary has chosen Skyros, and asks for something to do there on a free afternoon. What should Nikos ask Claude for? *Choose one.*

- **A.** "One plan that most visitors to Skyros like, with times and price"
- **B.** "A list of all that is open to a wheelchair on that afternoon"
- **C.** "Five ideas of different kinds, all possible with a wheelchair"
- **D.** "One plan that works with a wheelchair, with times and price"

#### Single questions

**8.** Every month, a manager asks Claude for "an update to our client about the project". The updates are polite, but could go to any client. What should the manager add first? *Choose one.*

- **A.** What was promised last month, and what has changed since then
- **B.** A line that says, "Be concrete, and avoid empty sentences"
- **C.** A role, such as, "You are an experienced project manager"
- **D.** A good update that was written for another client last year

**9.** A bus operator runs one brief in two apps, to count the late buses in May. One app reports 114, and the other 131. The brief says what "late" means. What should the planner do? *Choose one.*

- **A.** Run both apps again, and use the number that comes twice
- **B.** Report 131, because it is safer to show too many than too few
- **C.** Take the rows that differ, and test them against the brief
- **D.** Ask each app how it counted, and use the better explanation

**10.** A brief works well for its author, who built it in a long chat. A colleague runs it in a new chat with the same files, and gets a weak result. What should the author do first? *Choose one.*

- **A.** Move the brief to a stronger model, which needs fewer details
- **B.** Give the colleague the whole old chat, to read before the next run
- **C.** Ask the colleague to run it again, because results can differ
- **D.** Look for what was only said in the chat, and add it to the brief

**11.** A brief says, "Name every risk of the project" and "Write at most half a page". The director reads only half a page. Some results are too long, and others leave out a large risk. What is the best change? *Choose one.*

- **A.** "Name every risk in half a page, and tell me which rule you broke."
- **B.** "Name the five risks that could cost the most, in half a page."
- **C.** "You MUST name every risk, and you MUST stay under half a page."
- **D.** "Name every risk, and use as much space as you need for them."

**12.** Claude must copy 200 scanned order forms into a sheet. Another program reads the sheet at once. It accepts empty fields, and has a column for remarks. Some forms are hard to read. Which two lines does the brief need most? *Choose two.*

- **A.** "Use the columns and the names that suit these forms best."
- **B.** "Write each date like 2026-05-31, and each amount like 120.00."
- **C.** "If a field can't be read, leave it empty and mark the row."
- **D.** "If a field can't be read, use the value that fits best."

**13.** Claude will sum up 1,900 old contracts with a new set of rules. A lawyer must read each summary, and can read 100 a day. How should the job be run? *Choose one.*

- **A.** All in one night, and the lawyer then reads 100 of them a day
- **B.** 100 at a time, and the next 100 after the lawyer's corrections
- **C.** 100 at a time, and the lawyer starts when the last group is done
- **D.** All in one night, with ten helpers that take 190 contracts each

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** The page needs a text for each course (constraint 3). Only the fee sheet lists all 51, and anyone can count the codes. (A) gives 48 texts, because three outlines describe two courses each. Three courses would be missing. (B) tests the import on Thursday. Claude's work ends before that, on Tuesday. (D) names a good wish, but two readers can disagree about it, and Claude can't test it. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part, "Outcome: what done looks like"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#outcome-what-done-looks-like)

**2. B.** The import stops at an empty field (constraint 1), but a course can be added later (constraint 2). A second file keeps the text safe, and the other courses go on. (A) fills the gap with a guess that looks like a fact. Farhana may not see it on the hidden page. (C) is the usual advice, and right when a person reads the file, or a program that takes gaps. Here one empty field stops the import. (D) is right when Farhana is near. Here nobody answers on Tuesday, and on Thursday there would be nothing to import. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part, "Constraints: the rules, and how far it may go"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#constraints-the-rules-and-how-far-it-may-go)

**3. C.** A program reads the spreadsheet next, and it stops at anything beyond the four columns (constraint 1). The remarks are for a person, so they go to another place. (A) is handy for a person, but the import stops at the first row. (B) keeps each remark beside its text, which helps a person. For the program, a fifth column is one too many. (D) is good for a reader who checks course by course. The program can't take it. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part, "Format: the shape its next reader needs"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#format-the-shape-its-next-reader-needs)

**4. C.** One constraint asks Claude to make each course sound exciting, and Claude does so. The line that causes the fault is the part to change. (A) is right when the outlines are wrong. The facts are right, and only the tone isn't. (B) is right when Claude makes the wrong thing. It knows that it must write course texts, and it does. (D) is right when the examples are all alike and Claude copies them. Here they already come from different subjects, in a calm style. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**5. A.** The secretary's choice changes everything that follows (constraint 1), and the answer comes within an hour. A plan made before it could be for the wrong island. (B) must happen too, but as the only stop it comes too late. The days could be planned for an island that nobody chose. (C) asks Nikos to follow each step. No decision depends on a single offer. (D) waits for 17:00 each time. Three such waits take longer than the 48 hours, and the head doesn't choose the island. *Domain 1: Task Definition and Prompting. Read:* [5.3 Decompose complex requests, "Three ways to split it"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/#three-ways-to-split-it)

**6. C.** Asteria's price is for a room with two people, and the others are for one person. The brief doesn't say this, so Claude compares two different things. (A) ends the problem quickly, but the union loses a good offer because of a price that was read wrongly. (B) is right when a hotel is really too expensive. For one person, Asteria costs about the same as the others. (D) is right when one hotel offers more than the others. Here all nine prices include the same meals. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate, "Every failure has a part"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/#every-failure-has-a-part)

**7. D.** For a small point like this, the secretary wants one ready proposal. Four members use a wheelchair, so this limit must be in the request from the start. (A) has the right form, but it leaves out the four members. The plan may then need to be made again. (B) is useful for a guide on the island. Here it hands the work of choosing to the secretary. (C) is the best request when somebody wants to choose. This secretary wants to say yes or no. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate, "Set each part as tight as the task needs"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/#set-each-part-as-tight-as-the-task-needs)

**8. A.** The updates are general because Claude has no facts about this client. Only the facts can make them concrete. (B) asks for facts that Claude doesn't have. It can then only make them up. (C) can change the voice. It brings no fact about the project. (D) shows a good form, and is a fine second step. Its facts belong to somebody else. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part, "Context: who it is for, and which source wins"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#context-who-it-is-for-and-which-source-wins)

**9. C.** The brief gives the rule and the file gives the times, so each doubtful row can be decided. Seventeen rows or a few more are quick to check. (A) measures which app repeats itself. A repeated mistake is still a mistake. (B) is a choice about risk, and not a count. The operator would report buses that weren't late. (D) helps to find the cause, but a clear explanation can describe a wrong count. *Domain 2: Output Evaluation and Quality Control. Read:* [5.4 Run the brief in your own app, "What stays the same"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/#what-stays-the-same)

**10. D.** The old chat gave Claude facts that the brief doesn't hold. In a new chat they are missing, and Claude has to guess. (A) may guess better, but it still has to guess. (B) passes on the facts, but the colleague must find them, and the next person has the same problem. (C) is worth a try for a small difference. It doesn't bring the missing facts back. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate, "Iterate, restart or change approach"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/#iterate-restart-or-change-approach)

**11. B.** The two rules pull against each other. The new line says which risks count, so both can be followed. (A) shows the conflict each time, but doesn't end it. (C) makes both rules louder, and they still can't be followed together. (D) ends the conflict, but the director won't read a longer text. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part, "Where an instruction goes"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#where-an-instruction-goes)

**12. B, C.** Copying facts leaves nothing open. A gap must look like a gap, and the program needs the same form in each row. (A) is good when Claude explores new data. Here the program expects columns that are already fixed. (D) fills the sheet, but a guess looks just like a real value. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate, "Set each part as tight as the task needs"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/#set-each-part-as-tight-as-the-task-needs)

**13. B.** The rules are new, so the first group will show what is wrong with them. Each correction then improves all the groups after it. (A) saves nothing, because the lawyer's reading sets the speed. A mistake in the rules would be in all 1,900. (C) has the right size of group, but nobody learns from one group before the next. (D) is faster, but it spreads a mistake in the rules in the same way. *Domain 4: Workflow Design and Integration. Read:* [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 17 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `iterations.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-17: four-part brief` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`, with its stages
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/iterations.md`, including "Before the brief" and the generic-prompt test
- [ ] `work/runs/` with Claude's run and the fresh run (ChatGPT's run optional)
- [ ] `work/role-contract.md` (Draft 4)
- [ ] **Checked:** every stage's control totals compared by you with your checked figures from steps 03, 04 (or 09) and 05, and stage 1's "needs a person" rows line by line
- [ ] `NOTES.md`: what Ben would need besides the brief, one prompt you changed before pasting it, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 5: The Four-Part Brief](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 16: The Architecture in One Picture](../step-16-architecture/) · [Roadmap](../README.md#roadmap) · [Step 18: The Review Contract →](../step-18-review-contract/)
