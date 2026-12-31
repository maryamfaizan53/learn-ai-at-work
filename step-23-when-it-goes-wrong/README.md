# Step 23: When the Worker Goes Wrong

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 23` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Diagnose a failed run from its record, fix one thing and make the fix last, then show that the method travels outside receivables. The bootcamp gives you a Copperleaf run that went wrong, in this step's [`failed-run/`](failed-run/) folder: you stop it, read its record, find where the failure lives (the brief, the inputs, the tools and permissions, the capacity, or the task's fit), fix the cheapest cause first, rerun it, and change the workflow so it can't happen again. You finish with the complete Role Contract and a short transfer challenge in another field. This step ends milestone 5.

> 🍃 **Copperleaf's ask:** This morning, a run Ben started drafted reminders and a hold notice using last year's credit-limit sheet and the old 45-day terms. Rosa wants to know exactly why, and what stops it happening again.

> ⏱️ **About 6 to 7½ hours**, including the reading and the transfer challenge. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 4 to 5½ hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 12.** In class: instructions 1 to 7. At home: instruction 8, the transfer challenge (instruction 9, about 2 hours), instruction 10, **defence 4**, capstone checkpoint 3 (about 45 minutes to 1 hour), the must-read lesson, the Check yourself round and the practice questions ([class 12 workspace](../docs/classes/class-12.md); [how the semester edition works](../docs/semester-edition.md)).

> 🌍 **This step takes you outside Copperleaf.** Instruction 9, the transfer challenge, is required: you do a job from another field (marketing, HR, project management or operations), on inputs you make up from scratch, with its own brief, review contract and envelope. It is the bootcamp's proof that you learned the method, not just Copperleaf.

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, and where to save, and doesn't repeat what your project rules already say. Instruction 10 keeps the prompts you wrote in `NOTES.md`.

> 🎯 **The AI skill in this step:** diagnosing a failed AI run from its record, fixing the cheapest cause first, and making the fix last. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/): the first three moves.
- [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/): finding the cause.
- [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/): the fix and the rerun.
- [11.4 Check a quiet run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/): reading a run's record in each app.
- [Lab 11: where each failure lives](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Automating Repeatable Processes with AI](https://agentfactory.panaversity.org/automating-repeatable-processes/overview/) (optional, for the transfer challenge): a case study of the same method carried outside receivables, into a team process with named gates, a ladder from manual to automated work, and a playbook you can follow.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Every worker fails sometimes. What matters is what you do next. The book's first three moves are: **stop** the run so it does no more harm, **read its record** as a report of what it did, and **check where the work landed**, because a run that finished is not the same as a run that worked. Then you look for the cause among **five**, cheapest check first: the **brief**, the **inputs**, the **tools and permissions**, the **capacity** (too much context, a usage limit, the wrong model), and only last, **task fit**. Bad outputs look alike; their causes don't.

The fix follows the cause: change the brief, the inputs or the permissions, **one change at a time**, test it, then move it into the setup so it lasts for everyone, and log it in the Role Contract's change log. A fix that lives only in your head, or in one chat, fails again next week.

## What you will learn

- The first three moves when a run goes wrong: stop, read the record, check it worked.
- The five causes of a failure, and how to check them cheapest first.
- How to fix one thing at a time, test the fix, and make it last.
- How to make every job say what it checked, so a quiet failure can't hide.
- How to read a run's record in Claude.

## What you will make

- `work/incident.md`: the diagnosis from the record, the one fix, the rerun and what changed in the workflow
- `work/rerun/`: the rerun after the fix, and its check, including the work-checker skill's report, unedited, with Claude's review beside it
- `work/role-contract.md`: complete, with the incident in its change log
- `work/transfer/`: a job from another field (marketing, HR, project management or operations), with made-up inputs, its brief, review contract, envelope and checked output
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how Claude shows a run's record (and ChatGPT, if you used it)
- A recorded project defence, because this step ends milestone 5

## Key concepts

- **Task record:** the record of what a run did: the files it read, the steps it took, and any errors.
- **Ran versus worked:** a run that finished without an error may still have produced the wrong result.
- **The five causes:** the brief, the inputs, the tools and permissions, the capacity, and the task's fit. Check them cheapest first.
- **The three levers:** change the brief, the inputs or the permissions, one at a time.
- **A lasting fix:** moved into the setup (the brief, the KSoR, the folder, the permissions) and logged in the change log, so it holds for everyone.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/failure-diagnosis-dark.png">
  <img src="../assets/failure-diagnosis-light.png" alt="When a run goes wrong: first stop it and hold anything not yet sent. Then read its task record, and check whether it worked, not only whether it ran. Find where the failure lives by checking five causes, cheapest first: the brief, the inputs, the tools and permissions, the capacity, and the task&#x27;s fit. Pull one lever at a time (the brief, the inputs or the permissions), rerun on the same inputs, and make the fix last by moving it into the setup and logging it in the change log." width="100%">
</picture>

## The failed run

The [`failed-run/`](failed-run/) folder holds what the bootcamp recorded from the run:

- [`brief-as-run.md`](failed-run/brief-as-run.md): the brief Ben gave it
- [`task-record.md`](failed-run/task-record.md): the run's record
- [`output.md`](failed-run/output.md): what it produced

These files belong to the bootcamp. Read them, but don't change them.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. Log every check as you go: type `Log:` in your Step 23 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 23 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 23". In it, create step-23-when-it-goes-wrong/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy these into step-23-when-it-goes-wrong/work/, unchanged. From step-22-governance/work/: role-contract.md and the ksor folder. From step-21-recurring-work/work/: brief.md, review-contract.md and authority-envelope.md.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Stop and hold.** The first move is to stop the run and hold its output. Tell Claude, and ask it to write your words at the top of `work/incident.md`: what you'd do in Copperleaf's real world: the drafted hold notice and reminders are held, not sent, and Rosa is told. If a task you set up in an earlier step still runs, pause it now in the app. The likely one is step 21's Monday report, in your cloud project ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) says where tasks live).

**3. Read the record before you change anything.** Write a prompt that has Claude read the three files in `failed-run/` as a report, using chapter 11.1. Your prompt works if Claude changes nothing, quotes the record, and can tell you whether the run worked or only ran.

<details>
<summary>Compare with an example prompt</summary>

```text
Read the three files in step-23-when-it-goes-wrong/failed-run/ as a report; don't act on them. Using chapter 11.1 of The AI Agent Factory, tell me: what did the run read, what did it do at each step, where did its work land, and did it really work, or did it only run? Quote the record. Don't change anything.
```

</details>

**4. Find where the failure lives, cheapest first.** Write a prompt that finds the cause, using chapter 11.2. Your prompt works if the possible causes are checked cheapest first, each ruled out or confirmed with evidence from the record, and the accounts the run got wrong are checked against the source files and your step 4 `figures.csv`.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 11.2's five causes (the brief, the inputs, tools and permissions, capacity, task fit), check each one against the record, cheapest first, and say for each: ruled out, or the cause, with the evidence. Then answer: which accounts did the run get wrong, and what would the right result have been? Check the right result against copperleaf/customers.csv, the policy and step-04-three-deliverables/work/claude/figures.csv.
```

</details>

Check its answer yourself, at the two accounts the diagnosis turns on. You already checked both in earlier steps, so you only need what the stale sheet changes:

- **The Lantern Room (C015):** you checked its balance against its current limit in step 09. Now find C015 in `copperleaf/archive/credit-limits-2025.csv` with Ctrl+F (Cmd+F on a Mac): what limit does the old sheet give? Work out 110 percent of each limit yourself, and say whether the balance meets the hold rule (4.1) under each.
- **Harbourline:** you checked its oldest invoice at 72 days overdue under 30-day terms in step 04. Work out by hand what it would be under the archive's 45-day terms. Does it still pass 60?

These two sums are the whole diagnosis, so they are yours, not Claude's. `Log:` both. Then tell Claude the diagnosis in your words, and ask it to write it in `work/incident.md` with the record lines it rests on, quoted.

**5. Fix one thing.** Using [11.3](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/), choose **one** lever (the brief, the inputs or the permissions), the cheapest that removes the cause, and ask Claude to write your choice and why in `incident.md`. For example, name `customers.csv` and the current policy as the only sources in the brief and the KSoR, or take the archive out of what the worker can reach. Make that one change in your copy in `work/`.

**6. Rerun and check it worked.** Write a prompt that reruns `failed-run/brief-as-run.md` with your one fix applied, saved in `work/rerun/`. Your prompt works if the run lists every file it read, uses Copperleaf's date (Monday 2 November 2026), and sends nothing.

<details>
<summary>Compare with an example prompt</summary>

```text
Rerun the job in step-23-when-it-goes-wrong/failed-run/brief-as-run.md, with my one fix from work/incident.md applied, as of Monday 2 November 2026. Save the result in step-23-when-it-goes-wrong/work/rerun/, and at the top list every file you read and the control totals.
```

</details>

Check it against what you have already checked, not by working the stages out again. Press Ctrl+F for `archive` in its list of files read: it should not be there. Ask the thread to use the [work-checker skill](../docs/work-checker.md) to `compare` the rerun's reminder list with the list you checked in step 05 (`step-05-behind-the-screen/work/reminder-list-run-1.md`), matched on invoice number, comparing amount and stage, saved in `work/rerun/checker-report.md` with its review beside it. Its count and total must match, and each exception is one to explain. Then the edges: is The Lantern Room off the hold list, and is Harbourline's 60-day hold there? `Log:` each, then ask Claude to record "ran" and "worked" separately in `incident.md`, from your log.

**7. Make the fix last.** Move the fix into the setup so it holds for everyone: the brief, the KSoR's credit-limits concept (which names `customers.csv` as the only source, policy 3.2), and the project's knowledge in every app you use. Then make every job say what it checked: add a line to the brief that each run must list the files it read and their dates, and its control totals, at the top of its output. Ask Claude to note each change in `incident.md`.

**8. Complete the Role Contract.** Write a prompt that brings `work/role-contract.md` to its complete version. Your prompt works if no heading is left empty, every answered open question is gone, the Change log records the incident and your one fix, it still fits on one page, and nothing else changed.

<details>
<summary>Compare with an example prompt</summary>

```text
Update step-23-when-it-goes-wrong/work/role-contract.md to its complete version: fill any heading still empty, answer every Open question we have answered since step 14 (and remove it), and add a Change log line with today's date, approved by Rosa (pending): "Incident: stale credit-limit sheet used; fix: <my one fix>; from step 23". Keep it to one page. Change nothing else.
```

</details>

Read it from top to bottom: could someone run this worker from this page and the files it names?

**9. Transfer challenge: the same method, outside receivables (about 2 hours).** Everything so far has been Copperleaf's receivables. Before the capstone, show that the method travels. Pick **one** of these jobs, or a similar one from your own work, and make up all of its material from scratch (renaming people in real material isn't enough):

- **Marketing:** turn twenty made-up customer survey comments into a one-page summary of the top three themes, with a quote for each.
- **HR:** draft an onboarding checklist for a new hire from a made-up two-page staff handbook.
- **Project management:** turn made-up notes from three status meetings into a risk register with owners and dates.
- **Operations:** compare three made-up supplier quotes against a short purchasing policy, and recommend one.

In `work/transfer/`, save your made-up inputs and four short files: a **Four-Part Brief** (`brief.md`), a **review contract** written before the run (`review-contract.md`), a three-line **Authority Envelope** (what Claude may do alone, what needs a person, what it must never do) (`envelope.md`) and the run's output with your check against the contract (`output.md`). Run it in a fresh thread of your Claude project (ask for one in the main chat). Your prompt works if the brief names the outcome, the context files, the format and the limits; the contract was committed before the run; and every claim in the output is traced to an input or marked unverified.

<details>
<summary>Compare with an example prompt</summary>

```text
Read step-23-when-it-goes-wrong/work/transfer/brief.md and the files it names in work/transfer/inputs/. Do the job the brief describes, within the limits in work/transfer/envelope.md. Save the result as step-23-when-it-goes-wrong/work/transfer/output.md, and under it list every figure, theme or quote with the input file and line it came from. Mark anything you could not trace as unverified.
```

</details>

Commit the brief and review contract in GitHub Desktop before you run it, as you did from step 18. Check the output the way you have learned: open the input file and line listed for two claims, and find each with Ctrl+F; check every claim marked unverified. `Log:` it.

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-23-when-it-goes-wrong/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. The transfer challenge: which part of the method carried over unchanged, which part I had to adapt for a new field, and one check that caught something.
2. How Claude shows a run's record (and ChatGPT, if I used it).
3. The prompts I wrote myself for this step: list them, and ask me which one I would write differently now.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Read [11.4](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/). In ChatGPT, find where a task's or a run's record is shown, and how you'd stop a scheduled task.
2. Attach the three `failed-run/` files, `customers.csv`, the archive file and the policy, and ask the instruction 4 prompt. Compare its diagnosis with yours in `incident.md` under "ChatGPT".
3. Apply your one fix in your ChatGPT project's files or instructions (or, without a project, the files and first message of a new chat), rerun the job, and check it the same way.

## Check it

- [ ] **Stopped first.** The incident starts with stopping and holding, before any change.
- [ ] **The record was read before the fix,** and quoted in the diagnosis.
- [ ] **All five causes were checked,** cheapest first, with evidence for each.
- [ ] **Your own figures.** The two sums the diagnosis turns on are yours: The Lantern Room's balance (checked in step 09) against 110 percent of each limit, with the old limit found in the archive sheet, and Harbourline's days overdue under 45-day terms.
- [ ] **One change at a time.** The rerun changed one thing.
- [ ] **It worked, not just ran.** The rerun read no archive file, its reminder count and total match your step 05 list, and its hold list is Harbourline only.
- [ ] **The fix lasts.** It is in the brief, the KSoR and both projects, and in the contract's change log.
- [ ] **The method travels.** The transfer job's inputs are made up from scratch, its review contract was committed before the run, and every claim in its output is traced or marked unverified.

### Good, weak and failed: compare your own work

These examples describe a made-up failure, not the one in your `failed-run/` folder, so they show the standard of a diagnosis without giving its answer. Compare your own `incident.md` with them before you tick the boxes above.

| | The diagnosis in `incident.md` | Why |
| --- | --- | --- |
| ✅ Good | "10:02: stopped the weekly job and held its drafts. Record, step 5: the run read last week's bank file, because this week's arrived after the run started. Causes, cheapest first: the brief (asks for this week's file: fine), **the inputs (the cause: the file was late)**, then the tools and permissions, the capacity and the task's fit, each ruled out with evidence. One change: the job now stops and reports if this week's file isn't there. Rerun with the right file: every reminder stage checked by me." | Stops first, quotes the record, checks every cause with evidence, changes one thing, and checks that the rerun worked, not just that it ran |
| ⚠️ Weak | "Something was wrong with the data. Fixed it, and the rerun is fine." | No record quoted and no cause named, so nobody can tell whether the same failure will come back |
| ❌ Failed | "Changed the brief, the skill and the model at once. The rerun finished without errors." | Three changes, so nobody knows which one mattered. And "finished without errors" is a run, not a check that it worked |

## Capstone checkpoint 3: bring the documents forward and settle the gaps

> ⏱️ **About 45 minutes to 1 hour.** The capstone (step 24) is built a piece at a time, at the end of steps 20, 22 and 23, so its last week holds only the run, the review and the audit pack. Each checkpoint is short, is part of the core path and the semester edition, and its time is counted in step 24's hours. Its files go in `step-24-capstone/work/`.

This is step 24's instructions 1 and 2, done now, while this step's fix is fresh.

1. Do [step 24's instruction 1](../step-24-capstone/README.md#do-it-with-claude): start your Step 24 thread and copy the living documents forward. (Using your own role? Add the Authority Envelope to the brief and concepts you drafted at checkpoint 2.)
2. In the Step 24 thread, ask Claude to run checkpoint 2's gap check again on the copies in `step-24-capstone/work/`, because this step may have changed the brief, and to update the "Gaps" list in `capstone-plan.md`.
3. Fix each gap yourself, or by asking Claude for that one change, and mark it fixed in the list. Every concept the worker will use must be stable and approved. `Log:` each fix.

Don't write or commit the review contract yet: step 24 does that, before the run, in class or at home.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me where the failure lived and which line of the record told me. Then ask me why my fix will still work next month. Don't tell me the cause if I have it wrong: give me a hint. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-23.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Eleven questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 23 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all eleven on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 23.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 23.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: The morning callbacks

> Sarika Contact in Phnom Penh, Cambodia, answers calls for a group of hotels. Sokha runs the team. Every night a Claude job reads the call notes of the day. For each customer who wants a call back, it puts a row in the callback list, with the customer number and the reason. No names go into Claude. The agents start with these calls at 7:00.
>
> Since Monday, some rows have given a wrong reason. All of them belong to customers who called twice on the same day, and they show the reason of the first call. Two things changed on Monday. Dara, a team leader, shortened the job's instructions, and the hotels sent a new table of reason codes.
>
> **Constraints**
>
> 1. Every customer on the list must be called before noon.
> 2. The list holds one row for each customer. A new row for the same customer replaces the old one.
> 3. Every agent can open the call notes.

**1.** Sokha wants to find the cause of the wrong reasons. What is the best place to look first? *Choose one.*

- **A.** The number of call notes in each night's run
- **B.** The call notes that the agents have written
- **C.** The instructions, before and after the change
- **D.** The table of reason codes, and its date

**2.** On Wednesday at 7:30 Sokha learns that today's list has the fault too. The night job is already paused. What should happen with today's calls? *Choose one.*

- **A.** They go on, and agents read the call notes before each call
- **B.** They stop until the cause is found and the list is corrected
- **C.** They go on, and agents say sorry if the reason is wrong
- **D.** They stop until the job has run again on the same notes

**3.** Some weeks after the repair, the job stops in the middle of the night at a usage limit. At 6:30 the job can run again, and the list already has 180 rows. A full run takes 15 minutes, and the new limit is enough for it. What should Sokha do? *Choose one.*

- **A.** Note the 180 numbers, and run the job for the others
- **B.** Let the agents call the 180, and the others tomorrow
- **C.** Ask the job where it stopped, and let it go on there
- **D.** Start the job again for all the notes of the day

#### Case 2: Orders for green coffee

> Union Ndar Cafe in Saint-Louis, Senegal, buys green coffee for its twelve roasters. Every Monday they send their orders to Awa, the secretary. A Claude job reads the messages and writes one order note. Moussa, the chair, signs it before it goes to the importer.
>
> The note of 4 May left out one roaster. This roaster had sent a photo of a page written by hand, and the job couldn't read it. The note didn't mention this. On 11 May all orders came as text, and the note was complete.
>
> Each week Awa also makes the same correction. The note gives kilos, but the importer wants bags of 60 kilos. All orders are for full bags.
>
> **Constraints**
>
> 1. Awa may change the job's instructions. Each change goes into a log with its date.
> 2. Moussa must approve anything that changes a roaster's price or share.

**4.** Awa is tired of turning kilos into bags. What should Awa do? *Choose one.*

- **A.** Go on by hand, because Moussa checks the note later
- **B.** Tell Claude about the bags in the chat each Monday
- **C.** Write down the change, and ask Moussa to approve it
- **D.** Add a line on bags to the instructions, and log it

**5.** Awa has repaired the fault that left out a roaster. Which test shows best that the repair works? *Choose one.*

- **A.** A run on the messages of 4 May
- **B.** A run on the messages of 11 May
- **C.** A run on next Monday's messages
- **D.** A run on messages that Awa invents

**6.** Awa wants each note to begin with a line that makes such a fault visible at once. What should this line give? *Choose one.*

- **A.** The total weight of all the orders, and the number of bags
- **B.** How many orders it read, and how many roasters there are
- **C.** The time when the run ended, and any errors
- **D.** The day and time of the newest message that it has read

#### Single questions

**7.** An assistant writes to Claude: "Answer each supplier politely, and tell them when we will pay." The payment dates in the answers have been wrong since the first try. What should the assistant change first? *Choose one.*

- **A.** Give the task to a larger, stronger Claude model
- **B.** Name the file that holds the payment dates
- **C.** Add two examples of a good, polite answer
- **D.** Ask Claude to be careful with the dates

**8.** A weekly Claude job didn't start on two Tuesdays. The record says, "Usage limit reached." The job shares one paid account with a colleague, who does large one-off tasks on Mondays. What is the best lasting repair? *Choose one.*

- **A.** Set the job to a smaller, cheaper model
- **B.** Give the job a company account of its own
- **C.** Move the job to a private account at home
- **D.** Start the job by hand each time it is missing

**9.** A Claude job makes price lists and saves one in the folder of each of 14 shops. It reports, "14 lists saved." Which two checks show that the work was really done well? *Choose two.*

- **A.** Open the folders, and see if each list is there
- **B.** Compare the prices with the approved prices
- **C.** See if the run's record lists all 14 save steps
- **D.** See if the app shows that the run has finished

**10.** Since last week, all offers from a Claude project have had their sections in a new order. Prices and facts are right, and the project's other texts look as before. What should the team check first? *Choose one.*

- **A.** Whether the project's memory holds wrong notes
- **B.** Whether the project's instructions were edited
- **C.** Whether the skill for offers has a new version
- **D.** Whether an old file is still in the project

**11.** Three colleagues answer complaints with Claude in one project, which also handles many other tasks. Each tells Claude different steps, so customers get very different answers. The team has now agreed on one set of six steps. Where should it go? *Choose one.*

- **A.** In a message to each of the three colleagues
- **B.** In the project's instructions, as six rules
- **C.** In a shared skill for answers to complaints
- **D.** In the project's files, as one good example

### Answers

<details>
<summary>Open the answers only after you have answered all eleven</summary>

**1. C.** The wrong rows all take the first of two calls. Which call counts is something the instructions say, and Dara cut them on the day when the trouble began. (A) fits mistakes that grow with the amount of work. These depend on a second call, and not on the amount. (B) could hold mistakes, but then customers who called only once would have wrong rows too. (D) fits rows with codes that no longer exist. Here the code is a real one, but it belongs to the wrong call. *Domain 5: Configuration and Knowledge Management. Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**2. A.** The calls must be made before noon (constraint 1), and the agents can see the true reason in the notes (constraint 3). So people do this part by hand while Sokha looks for the cause. (B) is right when the calls can wait. Here it would break the promise to every customer on the list. (C) keeps the time, but it uses customers to find mistakes that the agents could find themselves. (D) brings back the same fault, as nothing in the job has been repaired yet. *Domain 4: Workflow Design and Integration. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**3. D.** A second row replaces the first (constraint 2), so a full new run can't do any harm. It is the quickest way to a complete list before 7:00. (A) is right when a second run adds a second row. Here it takes time that Sokha doesn't have, for no gain. (B) leaves the other customers without their call before noon. (C) trusts the job's own report on where it stopped. If the report is wrong, some customers are missing. *Domain 4: Workflow Design and Integration. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**4. D.** The same correction comes back every week, so it belongs in the setup. Awa may change the instructions (constraint 1), and bags change neither a price nor a share. (A) keeps a small job for a person that one line would end. Each sum by hand can also go wrong. (B) works for one week, and it fails when Awa is away or forgets it. (C) is right for a change to a price or a share. This one only writes the same order in another unit. *Domain 5: Configuration and Knowledge Management. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**5. A.** The fault showed on 4 May, when a photo came in. Only a run on the same messages shows whether the job now deals with it. (B) had no photo in it, so the old job passed it too. It is useful as a second test, to see that nothing else broke. (C) may hold no photo at all, and a mistake would then reach a note that is needed on that day. (D) is a good way when the real case is lost. Here the real one is still there. *Domain 2: Output Evaluation and Quality Control. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**6. B.** One of twelve orders was missing on 4 May. The two numbers side by side, 11 and 12, would have shown it. (A) gives figures that look normal. Nobody would see that one order isn't in them. (C) shows that the job ran. On 4 May it ran to the end too, and it said nothing about the photo. (D) would show it if the job had read last week's messages. On 4 May they were the right ones. *Domain 2: Output Evaluation and Quality Control. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**7. B.** The request never says where the dates are, so Claude has to guess them. A fault from the very first try often means that the brief lacks something. (A) is a costly step, and a stronger model doesn't know the company's dates either. (C) helps with tone and length. The dates in an example would not be the dates of other suppliers. (D) asks for care, but Claude still can't see the right dates. *Domain 1: Task Definition and Prompting. Read:* [11.2 Where a failure lives, "Five causes, cheapest first"](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/#five-causes-cheapest-first)

**8. B.** The Monday tasks use up what the job needs on Tuesday. With an account of its own, nobody else's work can stop it. (A) makes the job use less. But the Monday tasks can still use up the whole limit before it starts. (C) takes company work out of the approved account, and nobody at the company controls it there. (D) helps for one week, and only if somebody notices. The limit may still be used up at that time. *Domain 3: Capability, Model, and Context Selection. Read:* [11.2 Where a failure lives, "How does a usage limit stop a recurring job?"](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/#how-does-a-usage-limit-stop-a-recurring-job)

**9. A, B.** One check shows that the lists are where they should be. The other shows that what they say is right. (C) is the job's own report on what it did. It is a good place to look for a cause, but not a proof. (D) shows that the job came to its end. It can end with wrong prices or in a wrong folder. *Domain 4: Workflow Design and Integration. Read:* [11.1 Stop, read the record, and check it worked, "A record and a finished run are both reports"](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/#a-record-and-a-finished-run-are-both-reports)

**10. C.** Only one kind of task has changed, and only in its steps and layout. That is what a skill controls, so its version is the first thing to look at. (A) fits texts that hold details from another customer or an earlier chat. (B) fits a change in all the project's texts, because instructions load in every chat. (D) fits offers with old prices or rules. Here the facts are right. *Domain 5: Configuration and Knowledge Management. Read:* [11.2 Where a failure lives, "When a setup that worked starts to drift"](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/#when-a-setup-that-worked-starts-to-drift)

**11. C.** The agreed steps are a procedure for one kind of task. A skill holds them once, and it loads when somebody works on a complaint. (A) leaves it to three people to type the steps in the same way each time. (B) is the place for rules that hold in every chat. These steps would load with all the other tasks too. (D) shows how an answer can look. It doesn't tell Claude which steps to take in the next case. *Domain 5: Configuration and Knowledge Management. Read:* [11.3 Fix one thing, and make the fix last, "Make the fix last"](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/#make-the-fix-last)

</details>

## Record your defence

This step ends milestone 5, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show the rerun; trace The Lantern Room's figure to its source; explain the one fix you chose and why it was the cheapest lasting one; and show one change you made to what the AI proposed.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 23 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder, and in `step-24-capstone/work/` from the capstone checkpoint, should have changed. Reading `my-checks.md`, `incident.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-23: incident, fix and complete contract` and click **Commit to main**.
3. This step ends milestone 5, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-5-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 5. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 5, the tag `milestone-5-done`, one screenshot with its defence video link. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/incident.md`: stop, diagnosis, fix, rerun ("ran" and "worked"), and what changed in the workflow
- [ ] `work/rerun/` from Claude (ChatGPT's optional)
- [ ] `work/role-contract.md`, complete
- [ ] `work/transfer/`: made-up inputs, `brief.md`, `review-contract.md` (committed before the run), `envelope.md` and the checked `output.md`, with three lines in `NOTES.md` on what carried over
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** The Lantern Room against both limits and Harbourline's days under 45-day terms worked out by you, and the rerun compared with your step 05 list and checked at its edges
- [ ] `NOTES.md`: how Claude shows a run's record (and ChatGPT, if you used it)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Capstone checkpoint 3:** the living documents copied to `step-24-capstone/work/`, and every gap in `capstone-plan.md` marked fixed and logged
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-5-done` and pushed

## References

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 2, 3.2 and 4

---

[← Step 22: Governance and Responsible Use](../step-22-governance/) · [Roadmap](../README.md#roadmap) · [Step 24: Capstone: A Delegated Job You Can Prove →](../step-24-capstone/)
