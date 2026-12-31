# Step 15: The 10-80-10 Operating Rhythm

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 15` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Run one piece of Copperleaf's work through the rhythm every delegated job follows: you set the intent, scope, authority and checks (the first 10 percent), the worker plans and executes (the middle 80), and you review the evidence, correct and approve (the final 10). You do it for the weekly reminder run, find which of the three common failures each weak run shows, and add the review checks to the Role Contract.

> 🍃 **Copperleaf's ask:** Rosa noticed that the same one-line request gives a good result one week and a bad one the next. She wants a routine that makes the good result normal.

> ⏱️ **About 5 to 6 hours**, including the reading. Good places to pause: after instruction 2, after instruction 4, after instruction 7, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 3½ to 4½ hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [3.1 One rhythm in three parts](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/one-rhythm/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 8.** In class: instructions 1 to 7. At home: instruction 8 (the coordinator's split) and instruction 9, the must-read lesson, the Check yourself round and the practice questions ([class 8 workspace](../docs/classes/class-08.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** running a delegated job through its rhythm: you set the first 10 percent and review the final 10, the worker does the middle 80, and you name the failure a weak run shows. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [3.1 One rhythm in three parts](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/one-rhythm/): the rhythm itself.
- [3.2 The first 10 percent](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/): intent, scope, authority and the review contract.
- [3.3 The middle 80 percent](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/middle-80-percent/): what the worker does while you are not watching.
- [3.4 The final 10 percent](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/final-10-percent/): evidence review, correction and approval.
- [3.5 Three scales: a task, a worker, a company](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-scales/): the same rhythm for one job and for a whole team.
- [3.6 The three failures](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-failures/): naming what went wrong in a weak run.
- [3.7 Schedule the rhythm in your own app](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/both-ai-vendors/): putting the rhythm on a schedule.
- [Work in a project: how does work flow through a project?](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#how-does-work-flow-through-a-project): how the coordinator turns separate jobs into threads that run at the same time, for instruction 8.
- [Lab 3: the same one line](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Rosa's problem has a name. A one-line request leaves the worker to guess the intent, the scope, what it may do and what "good" means, so the result depends on its guesses that week. The **10-80-10 rhythm** fixes that. In the **first 10 percent** you make four decisions before the worker starts: intent, scope, authority and the review contract. In the **middle 80** the worker works, and you keep only a small job: watching for a reason to stop it. In the **final 10** you review the evidence, fix each problem where it came from, and a person approves.

When a run goes wrong, the rhythm also tells you where to look: was the first 10 skipped, was the middle 80 micromanaged, or was the final 10 skipped? Naming the failure is the first step to fixing the right thing.

## What you will learn

- The three parts of the rhythm, as a shape rather than a timesheet.
- The four decisions of the first 10 percent.
- What the worker does in the middle 80, and when you interrupt.
- How to review evidence, fix a problem where it came from, and approve.
- The three failures, and the questions that show where to look first.
- How to check the coordinator's plan for a week of work before it starts: which jobs can run at the same time in separate threads, and which must wait.

## What you will make

- `work/one-line-run.md`: the weak run from Ben's one line, and which failure it shows
- `work/first-10.md`: intent, scope, authority and the review contract for the reminder run, written before the run
- `work/rhythm-run/`: the reminder run done in three parts, with the worker's output and its record
- `work/final-10.md`: your evidence review, each problem and where it came from, and the approval
- `work/split-plan.md` and `work/split-run/`: the coordinator's plan for the week's jobs with your approval or correction, and the first jobs run in parallel threads
- `work/role-contract.md`: version 2, with its review checks and the reminder run's limits on a schedule
- `work/my-checks.md`: your log of every check, with your results in your own words, including the proof (the same one line, before and after)
- `NOTES.md`: how the rhythm would run on a schedule, and what a schedule can't do
- `work/checker-report.md`: the checker's report, unedited, with Claude's review beside it

## Key concepts

- **First 10 percent:** the four decisions made before the worker starts: intent, scope, authority and the review contract.
- **Middle 80 percent:** the worker plans and does the work; the person watches only for a reason to stop it.
- **Final 10 percent:** the person reviews the evidence, fixes each problem where it came from, and approves.
- **Review contract:** how you will know the work is right, agreed before it starts.
- **The three failures:** skipping the first 10, micromanaging the middle 80, and skipping the final 10.
- **Independent jobs:** jobs that need nothing from each other's results, so the coordinator can run them in separate threads at the same time. A job that needs another job's result waits until that result is in and reviewed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/ten-eighty-ten-dark.png">
  <img src="../assets/ten-eighty-ten-light.png" alt="Every delegated job follows one rhythm. In the first 10 percent, you decide the intent, scope, authority and review contract. In the middle 80 percent, the worker plans and does the work, and you watch only for a reason to stop it. In the final 10 percent, you review the evidence, fix each problem where it came from, and approve. The three failures are skipping the first 10, micromanaging the middle 80 and skipping the final 10." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them: a job report opens with its control totals (rule 3), figures come from the checked file (rule 4), and the work only drafts (rule 5). Log every check as you go: type `Log:` in your Step 15 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 15 thread, its log, and bring the contract forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 15". In it, copy step-15-operating-rhythm/start/my-checks.md to step-15-operating-rhythm/work/my-checks.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-14-role-contract/work/role-contract.md to step-15-operating-rhythm/work/role-contract.md, unchanged. Don't change step 14's copy.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Ben's one line.** In a fresh ordinary Claude chat (outside your project, see [Finding things in the apps](../step-00-readiness-check/README.md#an-ordinary-chat-outside-the-project)), attach `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/customers.csv` (not the policy), and type only:

```text
Do this week's reminders.
```

Save what came back in `work/one-line-run.md`. Then, in your Step 15 thread, tell Claude which failure from [3.6](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-failures/) it shows and what the worker had to guess, and ask it to add your words under the run.

**3. The first 10 percent.** Paste:

```text
Help me write step-15-operating-rhythm/work/first-10.md for the weekly reminder run, using chapter 3.2 of The AI Agent Factory. Ask me about one decision at a time and wait for my answer:
1. Intent: the outcome and why it matters.
2. Scope: what is in, what is out, and which files and policy version it works from.
3. Authority for this task: what the worker may do on its own. It must be within the Role Contract, and may be narrower.
4. Review contract: what must be checked, what evidence comes back, what counts as success, and what makes the worker stop and ask.
Use my words.
```

Answer in your own words. Make one of your review checks the control totals: the run's count and total must match the reminder list you checked in step 05. Then **commit `first-10.md` on its own** in GitHub Desktop (`step-15: first 10 percent`) and push, so it comes before the run in your history.

**4. The middle 80 percent.** Paste:

```text
Do the weekly reminder run as step-15-operating-rhythm/work/first-10.md describes, as of Monday 2 November 2026. Save the reminder list in step-15-operating-rhythm/work/rhythm-run/reminder-list.md and, in step-15-operating-rhythm/work/rhythm-run/record.md, a record of what you did: each file you read, each step, anything you weren't sure of, and anything you stopped for.
```

Don't interrupt unless it is about to break a limit. If you do interrupt, `Log:` why.

**5. The final 10 percent.** This is the same job as step 05's reminder list, so you don't work out any stage again. First ask the thread to use the [work-checker skill](../docs/work-checker.md) to run `compare` on the list and step 05's checked list, matched on invoice number, comparing amount and stage, saved as `work/checker-report.md`. Each exception (an invoice on one and not the other, or a different amount or stage) is a problem to explain. `Log:` the comparison. Then paste:

```text
Review the run against the review contract in step-15-operating-rhythm/work/first-10.md, one check at a time. For each, show me the evidence from the record or the list, quoted, and ask me: pass or fail? Write my verdict in step-15-operating-rhythm/work/final-10.md. For each fail, ask me where it came from (the brief and first 10, the inputs, or the worker in the middle) and what the fix is in that place, and write my words. Don't judge any check yourself.
```

Then write the approval line in `final-10.md` yourself: approved, or returned with the fix, by you, with the date.

**6. Draft 2 of the contract.** Paste:

```text
Update step-15-operating-rhythm/work/role-contract.md to Draft 2: add the reminder run's review checks under Evaluations, add the weekly reminder run under Triggers with "drafts only, nothing sent", and add a Change log line: today's date, approved by Rosa (pending), "Draft 2: review checks and the weekly reminder run, from step 15". Change nothing else.
```

**7. The proof: the same one line.** In your project (which has your instructions and the contract), ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and give it only `Do this week's reminders.` again, attaching nothing. Compare its control totals with step 05's checked list, and its shape with `one-line-run.md`. Back in your Step 15 thread, `Log:` the comparison: what did the project's setup supply that the one line couldn't?

**8. Let the coordinator split the week, and check its plan (about 45 minutes).** Splitting work into threads is the coordinator's job: give it several jobs in one message and it decides which become threads and which can run at the same time. Your job is the one it can't do for you: check that plan before anything starts. Jobs can only run side by side when neither needs the other's result, and every thread uses your plan.

First, in your Step 15 thread, write your guess without looking at any plan: `Log: my guess`, then which jobs you would start first, and why. A guess made first keeps your check honest. Then, in the main chat, paste:

```text
Rosa's Monday has five jobs: (1) match last week's payments in copperleaf/payments-week-44.csv to invoices, (2) bring the aged-receivables figures up to date, (3) draft this week's payment reminders, (4) check every customer against their credit limit, and (5) read the emails in copperleaf/emails/ and list what each one asks for. Before you start anything, propose how you will split them: which jobs become threads now, side by side, and which wait, and for which other job's result. For each job, say what it reads, what it produces, and how I will know its result is right. Save the proposal as step-15-operating-rhythm/work/split-plan.md and wait for my approval.
```

Check the proposal before you approve it. For each job it puts in the first wave, ask: does it need anything another job produces? For each job it holds back, ask: what exactly is it waiting for? For every job, ask: does it read everything it needs, including any file its name doesn't mention? And: is its "how I will know it's right" a check you could actually do? Open the files if you aren't sure. Add a line to `split-plan.md`: approved, or corrected (and what you changed and why), by you, with the date. Then reply, changing the brackets if you corrected the plan:

```text
Go ahead with the first wave [as you proposed / as I corrected it]. Each thread saves its result in step-15-operating-rhythm/work/split-run/. Tell me each thread's name. Don't start the jobs that wait until I have reviewed the first results.
```

Watch the **Overview** pane while they run. When they finish, check each result against its "how I will know it's right" line. You have done and checked most of these jobs before, so compare each result's control totals with your checked figures, never with each other: payments and the aged figures with step 04, the reminders with step 05, the credit limits with step 09's hold list. For the emails, find each listed ask in its email with Ctrl+F (Cmd+F on a Mac). `Log:` each result. Then add three lines to the end of `split-plan.md`: whether the threads ever needed each other, what would have gone wrong if a waiting job had started at the same time, and what each thread used (**Project settings → Usage**), with whether running them side by side was worth it. No coordinator yet? Paste the first prompt into your Coordinator chat, check its proposal the same way, and run the first wave in named sessions at the same time ([the stand-in](../step-00-readiness-check/README.md#no-coordinator-yet-the-stand-in)), and leave out the usage line.

**9. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-15-operating-rhythm/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Where the coordinator's split plan differed from my guess in my-checks.md, and who was right.
2. One prompt I changed before pasting it, and why.
3. How I would put the rhythm on a schedule in Claude (and in ChatGPT, if I repeated the run there, using chapter 3.7), and what part of the rhythm a schedule can't do for me.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Do instruction 2's one line in a ChatGPT chat with the same two files, and add the result to `one-line-run.md`.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `first-10.md`, `figures.csv`, `customers.csv` and the policy, and run instruction 4's prompt, downloading its two files into `work/rhythm-run/chatgpt/`.
3. Do the final 10 percent on ChatGPT's run too, in a "ChatGPT" section of `final-10.md`.
4. Look at [3.7](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/both-ai-vendors/), and instruction 9 asks how you would put the rhythm on a schedule in each app, and what part of the rhythm a schedule can't do for you.

## Check it

- [ ] **The first 10 came first.** `first-10.md` is in an earlier commit than the run.
- [ ] **Authority is within the contract.** Nothing in `first-10.md` lets the worker do more than the Role Contract allows.
- [ ] **The review contract was used.** `final-10.md` follows its checks, one by one.
- [ ] **The list is right.** The checker's report is saved, and its control totals and every line match the reminder list you checked in step 05, or each difference is explained; no disputed or paid invoice on it.
- [ ] **Every problem has a home.** Each is fixed where it came from, not patched in the output.
- [ ] **Draft 2 is logged.** The contract's change log has a dated line.
- [ ] **Your guess came first.** `my-checks.md` has your guess, logged before the coordinator's plan, and `split-plan.md` says where the coordinator's plan differed from it and who was right.
- [ ] **The split holds.** `split-plan.md` names, for every job, what it needs from another job, your approval line was written before any thread started, and no job ran before a job it depends on was finished and reviewed.

### Good, weak and failed: compare your own plan

These examples are made up. A marketing team gives its coordinator three jobs: import this month's customer survey, write the campaign report from the survey results, and translate the new brochure.

| | The approved plan | Why |
| --- | --- | --- |
| ✅ Good | "First wave: the survey import and the brochure translation, side by side. The report waits for the import, and for my check of it. Import is right when its row count matches the survey tool's export; translation is right when a native speaker has read it; report is right when every figure traces to an imported row." | Each wait has a reason, each job has a check someone could do, and nothing starts before its input is checked |
| ⚠️ Weak | The same split, but every job is "right when it looks complete" | The order is safe, but nobody can tell whether a result is right, so the final 10 percent has nothing to check against |
| ❌ Failed | "All three at once, to save time." The report is built from last month's survey, because the new one hasn't been imported yet | It ran, but it didn't work: a dependency was missed, and the person approved the plan without asking what each job reads |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what I did in the first 10 percent and in the last 10 percent. Then ask me what would have gone wrong if I had skipped one of them. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-15.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Fourteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other seven stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 15 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fourteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 15.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 15.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Meals for 204 flights

> Samira plans the meals at Amwaj Catering, which cooks for airlines in Casablanca. Every Thursday, an AI Worker turns the airline's forecast into a list of meals for each flight of the next week. It has done this for eight months, and Samira's checks have found no mistakes.
>
> This week 14 extra flights for a sports event stand in the usual file. The 16 flights to Dakar come in a file with a new layout. Another office of the airline sends them, for this week only.
>
> The brief says: "Mark a flight that you can't read, and go on with the rest." Samira needs one minute to check one flight against the forecast.
>
> **Constraints**
>
> 1. The run starts at 14:00 and takes two and a half hours.
> 2. The kitchen needs the list at 17:00. Only Samira may send it.
> 3. Each flight must carry its own allergy meals. A meal can't move to another flight.

**1.** Samira adds one line to the brief about the evidence for the allergy meals. Which line helps most? *Choose one.*

- **A.** "Give each flight's allergy meals beside the airline's number."
- **B.** "Quote the line of the forecast behind each meal on the list."
- **C.** "Say for each flight how sure you are of its allergy meals."
- **D.** "Give the week's allergy meals beside the airline's total."

**2.** At 14:20 the progress view shows six of the flights to Dakar marked "not clear". The worker is now busy with the other flights. What should Samira do? *Choose one.*

- **A.** Let the run finish, and settle the six flights by hand
- **B.** Stop the run, and make the list of the Dakar flights by hand
- **C.** Ask the worker to show each flight before the next one
- **D.** Stop the run, explain the new layout, and start again

**3.** The list is ready at 16:30. Which check should Samira do before sending it? *Choose one.*

- **A.** A sample from all of the flights, as in the weeks before
- **B.** The extra flights one by one, and a sample of the rest
- **C.** The marked flights one by one, and a sample of the rest
- **D.** The flights to Dakar one by one, and a sample of the rest

**4.** Samira finds that two of the flights to Dakar count the crew as passengers. The new layout has no separate line for the crew. What should Samira do about it? *Choose one.*

- **A.** Correct the list, and add a crew rule to the weekly instructions
- **B.** Correct both flights in the list, and send it
- **C.** Correct the list, and keep the file as a test for each week
- **D.** Correct the brief, and run the whole list again

#### Case 2: The library's night mail

> The city library of Fjellvik in Norway gets about 40 emails a day, also at weekends. An AI Worker reads them at 2:00 at night. It writes a draft reply to each one, or flags the email for a person. Drafts wait in a queue. It leaves a short record of each run.
>
> Ingrid owns the worker, reads the flags and the drafts at 9:00, and sends the replies. The caretaker starts at 7:00. At night both have their phones off. The porter of the town hall next door works all night, and has a key to the library. The worker can send each of the three an alert.
>
> For loan times and fees, the worker reads the library's rules page. Jonas at the front desk keeps this page, and changes it when there is time. Loans went from three weeks to four on 1 November.
>
> **Constraints**
>
> 1. Every email gets a draft or a flag, except advertising, about three emails a day. Nothing is deleted.
> 2. A person sends each reply, within one working day.
> 3. The worker may not change the rules page.

**5.** It is 9:00, and Ingrid has a few minutes before a meeting.

```text
Run record, Tuesday
Start 2:00, end 2:12, status: completed
Emails read: 19
Drafts in the queue: 16
Flags: 0
```

What should Ingrid look at in these minutes? *Choose one.*

- **A.** The worker's settings, as it raised no flags
- **B.** The three emails without a draft or a flag
- **C.** The inbox, for emails that the run didn't read
- **D.** The drafts that answer questions about fees

**6.** It is 10 November. This week Ingrid has corrected "three weeks" to "four weeks" in five drafts. Where should the correction go, so that it stops coming back? *Choose one.*

- **A.** In the worker's Role Contract, as a limit
- **B.** In a message to the worker's thread
- **C.** On the rules page, through Jonas
- **D.** In the worker's standing instructions

**7.** Last week a reader wrote at 23:40 that water was coming in at a window. Ingrid read the email the next morning. Which rule should the instructions get for damage to the building? *Choose one.*

- **A.** "Alert the porter of the town hall, and flag the email."
- **B.** "Alert the caretaker of the library, and flag the email."
- **C.** "Alert Ingrid, as the worker's owner, and flag the email."
- **D.** "Flag the email, and put it at the top for the morning."

#### Single questions

**8.** A private college gives its coordinator three jobs: import the new enrolments, plan the rooms from the enrolment numbers, and compare two offers for the canteen. Which plan is ready first and still safe? *Choose one.*

- **A.** The offers and the rooms side by side, and the import at the end
- **B.** The import first, and after its check the rooms and the offers side by side
- **C.** Import and offers side by side, and the rooms after the import is checked
- **D.** All three side by side, and the room plan corrected at the end

**9.** A manager let an AI Worker build a list of 60 invoices, but approved each one before the next. The list was right, and the job took as long as by hand. The manager's worry is invoices over 5,000 euros. What should change next time? *Choose one.*

- **A.** Give the worker the small invoices, and enter the large ones by hand
- **B.** Tell the worker to stop at invoices over 5,000 euros, and let it do the others
- **C.** Let the worker run without a stop, and read the whole finished list with care at the end
- **D.** Approve the invoices in groups of ten, and not one at a time as before

**10.** A manager asks for "a comparison of three phone contracts". A correct table comes back. The manager wanted to know which contract to propose to the board on Friday. What should the next request add first? *Choose one.*

- **A.** The columns that the table must have
- **B.** The decision that the table must help to make
- **C.** An earlier table that the manager liked
- **D.** The documents that the worker must use

**11.** Before the first run of a weekly job, a team leader asks the worker, "What will you do if an order has no price?" It answers, "I will handle it in a suitable way." What should the team leader do? *Choose one.*

- **A.** Decide the rule, and write it in the job's instructions
- **B.** Tell the worker the rule in the chat, and start the run
- **C.** Ask the worker for its best rule, and let it use that one
- **D.** Start the run, and look at the orders without a price first

**12.** A worker has checked 300 travel claims and reports "completed". All 300 have a receipt linked, and four are flagged. The office manager has 30 minutes before the claims are paid. Which two checks should come first? *Choose two.*

- **A.** Ask the worker to check all claims again
- **B.** Read the four flags and settle them
- **C.** Look if every claim has a receipt linked
- **D.** Open the receipts of the largest claims

**13.** An AI Worker is 20 minutes into a three-hour report that compares each of 30 shops with their average. Now the director decides that six shops which will close don't count. The report is due tomorrow, and a colleague will check it against the brief. What should the manager do? *Choose one.*

- **A.** Let the run finish, and delete the six shops by hand
- **B.** Let the run finish, and correct the brief afterwards
- **C.** Stop the run, correct the brief, and start it again
- **D.** Send the change in the chat, and let the run go on

**14.** A worker has sorted a cleaning company's requests for 14 months, and its results match its instructions. Since then the company has added two services and closed one. What should the owner's next monthly review do first? *Choose one.*

- **A.** Compare the instructions with the services of today, and update them
- **B.** Run the old tests again, and see if the worker still passes them
- **C.** Read a larger sample of the requests that the worker has sorted
- **D.** Move the worker to a newer model, and keep its instructions

### Answers

<details>
<summary>Open the answers only after you have answered all fourteen</summary>

**1. A.** A meal can't move between flights (constraint 3), so the numbers must agree flight by flight. Two numbers side by side are also quick to read in the half hour that is left. (B) gives the most proof, but nobody can read it for 204 flights in half an hour. (C) gives the worker's opinion of its own work. Samira can't check an opinion. (D) is quicker still, but one meal too many on one flight can hide a missing one on another. *Domain 1: Task Definition and Prompting. Read:* [3.2 The first 10 percent, "What is the review contract?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/#what-is-the-review-contract)

**2. A.** The worker does what the brief says: it marks and goes on. A new start after 14:20 ends close to 17:00 (constraints 1 and 2), and six flights take only a few minutes at the end. (B) throws away a run that works well for all the other flights. (C) moves the work back to Samira. Nothing shows that the other flights go wrong. (D) is right when there is time for a second run. Here the list would be ready at about 17:00, with no time to check it. *Domain 4: Workflow Design and Integration. Read:* [3.3 The middle 80 percent](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/middle-80-percent/)

**3. D.** The worker has read the usual file for eight months without a mistake, but never the new layout. The 16 flights to Dakar take 16 minutes, so there is time left for a sample. (A) is right for work with a clean record. The flights to Dakar have none in this layout. (B) looks at what is new for the kitchen. For the worker these flights are nothing new, because they stand in the usual file. (C) is the right place to start, but a worker can also misread a line in a new layout and not notice it. *Domain 2: Output Evaluation and Quality Control. Read:* [3.4 The final 10 percent, "Review the evidence"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/final-10-percent/#1-review-the-evidence)

**4. B.** The mistake is small, and the list is due at 17:00 (constraint 2). The new layout won't come back, so a new rule would never be used. (A) is right when the case can come up again. This layout is for one week only, and rules that nobody needs make the instructions harder to follow. (C) is a good habit for a case that returns. This file tests a layout that the worker won't see again. (D) is right for a problem across the whole list. For two flights, it takes two and a half hours that Samira doesn't have. *Domain 4: Workflow Design and Integration. Read:* [3.4 The final 10 percent, "Correct"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/final-10-percent/#2-correct)

**5. C.** The library gets about 40 emails a day, and this run read only 19. The others may still be unread, and no draft or flag will show them. (A) is too early. A night without flags can be normal, and the low number of emails is a clearer sign. (B) is right when every email must have one. About three emails a day are advertising and get neither (constraint 1). (D) is a good place to start among the drafts. But they are safe in the queue until after the meeting. *Domain 2: Output Evaluation and Quality Control. Read:* [3.4 The final 10 percent, "When the worker runs without you"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/final-10-percent/#when-the-worker-runs-without-you)

**6. C.** The worker takes loan times from the rules page, so the page is the likely source of the old figure. Jonas keeps it, and a correction there reaches everyone who reads it. (A) is the place for the most that the worker may do. A loan time is a fact, not a limit. (B) helps with one run at most. The next night starts again from the page. (D) is right for a rule about how to work. Here it puts a second copy of a fact beside the page, and the two can differ. *Domain 5: Configuration and Knowledge Management. Read:* [3.2 The first 10 percent, "Question what the worker made from your setup"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/#question-what-the-worker-made-from-your-setup)

**7. A.** The worker runs at 2:00, and only the porter reads an alert then and can get into the library. A rule for a run without its owner must name someone who can act in time. (B) names the person who looks after the building. But the caretaker's phone is off until 7:00, and the water runs for five more hours. (C) is right while Ingrid is at work. At 2:00 nobody would see the alert. (D) is right for most unusual emails. With water, seven more hours can cost a lot. *Domain 4: Workflow Design and Integration. Read:* [3.3 The middle 80 percent, "When nobody is watching"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/middle-80-percent/#when-nobody-is-watching)

**8. C.** Only the room plan needs another job's result. The offers need nothing from the import, so they can start at once. (A) puts the job that gives the numbers after the job that needs them. (B) is safe, but the offers wait for a result that they don't use. (D) plans the rooms from old or missing numbers. The plan must then be made twice. *Domain 4: Workflow Design and Integration. Read:* [Work in a project](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#how-does-work-flow-through-a-project)

**9. B.** A stop rule puts the manager's care where the risk is. The worker can do the rest without waiting. (A) is safe, but it takes back work that the worker did without a mistake. (C) saves the most time, and is right when a mistake can wait until the review. It gives no answer to the worry about large invoices. (D) is a little faster, but the manager still steps in for invoices that are no worry. *Domain 4: Workflow Design and Integration. Read:* [3.6 The three failures](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-failures/)

**10. B.** The worker did what the words said, not what the manager meant. The purpose tells it what "done" means, and which facts matter. (A) shapes the table, but a table with better columns still doesn't propose a contract. (C) shows a good form. It doesn't say what this table is for. (D) is right when the figures are wrong or old. Here the table was correct. *Domain 1: Task Definition and Prompting. Read:* [3.2 The first 10 percent, "What four decisions come before the work?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/#what-four-decisions-come-before-the-work)

**11. A.** The vague answer shows a gap in the setup, and the worker would guess. The rule is the team leader's decision, and in the instructions it helps every week. (B) closes the gap for this run only. Next week's run doesn't know the chat. (C) can bring a useful idea. But then the worker writes its own rule, and nobody has decided it. (D) finds the guesses after they are made, and the gap stays open. *Domain 1: Task Definition and Prompting. Read:* [3.2 The first 10 percent, "How do you question it, step by step?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/#how-do-you-question-it-step-by-step)

**12. B, D.** The flags show where the worker was unsure, and the largest claims are where a mistake costs most. Both checks open the evidence itself. (A) lets the worker judge its own work, and brings no new evidence. (C) repeats what the report already says. A linked receipt can still show another amount. *Domain 2: Output Evaluation and Quality Control. Read:* [3.4 The final 10 percent, "Review the evidence"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/final-10-percent/#1-review-the-evidence)

**13. C.** What the report must cover has changed, so this run works towards the wrong result. A clean start costs 20 minutes, and the colleague then checks the report against the right brief. (A) leaves the average wrong. It was worked out with the six shops, and each comparison rests on it. (B) is right when only the next report is different. This report would still be about 30 shops. (D) is quick, and can be enough for a small point. Here the brief would still say 30 shops, and the colleague would check against the wrong one. *Domain 4: Workflow Design and Integration. Read:* [3.3 The middle 80 percent, "When to step in"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/middle-80-percent/#when-to-step-in)

**14. A.** The worker does last year's job carefully. The job has changed, so the instructions are the first thing to put right. (B) is a good part of each review, but old tests ask about the old services. (C) is right when the results are in doubt. They match the instructions here, and the instructions are old. (D) can help with hard cases. A newer model still follows the old list of services. *Domain 4: Workflow Design and Integration. Read:* [3.5 Three scales, "A worker's working life"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-scales/#a-workers-working-life)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 15 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `final-10.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-15: the rhythm and contract draft 2` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/one-line-run.md`, with the failure named
- [ ] `work/first-10.md`, committed before the run
- [ ] `work/rhythm-run/` with the list and the record (ChatGPT's run optional)
- [ ] `work/final-10.md` and `work/role-contract.md` (Draft 2)
- [ ] `work/split-plan.md`, with your approval or correction and its three closing lines, and `work/split-run/` with the jobs that ran side by side
- [ ] **Checked:** the run reviewed against the review contract, and three reminder stages worked out by you
- [ ] `work/my-checks.md`: every check you made, with your result in your own words, including the before-and-after proof
- [ ] `NOTES.md`: scheduling in Claude (and ChatGPT, if you used it), and one prompt you changed before pasting it, and why
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 3: The 10-80-10 Operating Rhythm](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 5

---

[← Step 14: The Role Contract](../step-14-role-contract/) · [Roadmap](../README.md#roadmap) · [Step 16: The Architecture in One Picture →](../step-16-architecture/)
