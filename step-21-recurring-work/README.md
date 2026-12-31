# Step 21: Work That Runs Without You

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 21` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Decide which receivables work should run without you, and govern it. You set up two recurring jobs, a Monday aged-debt report on a schedule and a check that starts when a payment arrives that matches no invoice, each with its trigger, inputs, limits and the person who checks it. You also decide what the worker may do unasked, explain to the team what runs and who still checks, and carry one job from question to plan: a researched, checked plan for Amira on how Copperleaf could get paid faster.

> 🍃 **Copperleaf's ask:** Rosa does not want to remember to start the Monday report, but she also does not want work happening that nobody looks at.

> ⏱️ **About 6 to 7½ hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 3½ to 5 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (7), and do everything else. Read [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 11.** In class: instructions 1 to 6. At home: instructions 8 to 11, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions ([class 11 workspace](../docs/classes/class-11.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, and where to save. It doesn't repeat what your project rules already say (never commit or push, draft only): a job sheet, though, must say it, because a job sheet may run where your rules aren't. The two requests you give your cloud project (instructions 5 and 6) end instead with step 7's sentence about the branch: commit to a new branch and push it, and never push to `main`, merge or open a pull request. Instruction 11 keeps the prompts you wrote in `NOTES.md`.

> 🆓 **On the free route:** you have no cloud project, so skip everything marked *cloud run only*: the pushes, the scheduled task, the branch reviews and the Check it item about branches. Run each job by hand at its trigger (Monday 7:00, and when you create the inbox file) in an ordinary chat, with the files its job sheet names attached. Save each result in `work/runs/` and mark both runs **simulated**. Where the step says "committed and pushed before the runs", committed is enough. Everything else in the step works as written.

> 🎯 **The AI skill in this step:** deciding which work runs without you, on a schedule or a trigger, and governing it: its inputs, its limits and the person who checks it. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026, and the unmatched payment in instruction 6 arrives on Tuesday 3 November. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/): whether it is an agent problem at all.
- [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/): scheduled and triggered work.
- [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/): initiative you did not ask for.
- [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/): the note you write for the team.
- [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/): who a shared worker works for, and whose approval counts.
- [9.7 One deliverable, from question to plan](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/): a research and analysis job carried through to a plan someone can act on.
- [9.5 Set up the recurring run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/): setting up both jobs.
- [Lab 9: when nobody is watching](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

A **standing** worker starts its own work, on a schedule or when something happens. That is exactly what Rosa wants, and exactly what she fears: work nobody started is easy to stop checking. The book's answer has four parts. First, decide what should run at all, and **who does each step**: the worker, or a person. Second, give every run what it needs, because each run starts fresh: the brief, the approved knowledge, and a **case file** that tells it what earlier runs found. Third, govern **initiative**: what the worker may do when nobody asked, on the same four rungs as the Authority Envelope. Fourth, tell the people who rely on it what runs, what it never does, and who still checks, by name.

A recurring job that fails quietly is worse than no job, because people stop looking. So every run reports what it checked, and a person notices when a report doesn't arrive.

This is what the book means by [ambient AI](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/#outcome-as-a-service-the-theme-of-this-book): work that runs "always on in the background," in Shawn Kanungo's phrase, instead of waiting for you to type. Ambient does not mean unwatched. Rosa gets her Monday report without asking only because someone decided its trigger, its limits and who still checks it.

## What you will learn

- Three gates before any recurring work, and a delegation map of who does each step.
- How scheduled and event-triggered runs differ, and five facts every unwatched run must be designed for.
- The case file each run reads first, and why the record is not the truth now.
- The initiative ladder, and an execute rule for each kind of act.
- The six things to tell the people who rely on the work.
- How to carry one deliverable through four stages, with two checks at each.

## What you will make

- `work/delegation-map.md`: the weekly receivables workflow, step by step, with who does each step and why
- `work/jobs/monday-report.md` and `work/jobs/unmatched-payment-check.md`: each job's trigger, inputs, case file, limits, the person who checks it, and how a failure shows
- `work/runs/`: one run of each job, and its review
- `work/initiative.md`: what the worker may do unasked, rung by rung, with the execute rule
- `work/note-for-the-team.md`: one page on what runs and who still checks
- `work/get-paid-faster-plan.md`: one deliverable from question to plan, with its sources cited and its figures worked out from Copperleaf's files, as in the book's [Lab 9, Task 13](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/lab/#task-13-one-plan-for-dave)
- `work/role-contract.md`: version 8, with both jobs under Triggers
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: whether the Monday task stays on, how you started the payment check, and how the apps compared (if you did the optional ChatGPT part)
- the checker's report on the Monday run, unedited, with Claude's review beside it

## Key concepts

- **Delegation map:** each step of a workflow, with who does it (the worker or a named person) and what supports it.
- **Scheduled and event-triggered:** a run started by the clock, or by something happening, such as a payment arriving.
- **Case file:** the record each run reads first, so it knows what earlier runs found; it shows the latest known, with its date, not the truth now.
- **Initiative ladder:** observe, recommend, draft and execute, for work nobody asked for; initiative stays inside the authority already granted.
- **Execute rule:** for each kind of act, one of: do it without asking, do it if pre-approved, ask first, or hand it to a person.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/recurring-job-dark.png">
  <img src="../assets/recurring-job-light.png" alt="A recurring job starts from a trigger: the clock, such as every Monday, or an event, such as a payment that matches no invoice. Each run first reads the case file and its inputs, does the work inside its authority envelope, and produces an output that a named person checks. For work nobody asked for, initiative stays inside the authority already granted: for each kind of act, the worker either does it without asking, does it if pre-approved, asks first, or hands it to a person." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. Log every check as you go: type `Log:` in your Step 21 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 21 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 21". In it, create step-21-recurring-work/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-20-knowledge-and-state/work/role-contract.md, brief.md, review-contract.md, authority-envelope.md and the ksor folder to step-21-recurring-work/work/, unchanged.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Who does each step.** Write a prompt for a delegation map of Copperleaf's weekly receivables work, saved as `work/delegation-map.md`, using chapter 9.1. Your prompt works if the map covers every step from the payments arriving to the reminders going out, gives each step a doer by name and its policy section, passes 9.1's gates and avoids its common mapping errors, and leaves with people everything the policy reserves for them.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.1 of The AI Agent Factory, make step-21-recurring-work/work/delegation-map.md for Copperleaf's weekly receivables work, from the payments arriving to reminders going out. For each step: who does it (the worker or a named person: Rosa, Ben or me), the three gates (may it go to a worker; who should own it; what supports it), and the policy section that applies. Show the three common mapping errors from 9.1, if any appear. Keep sending, approving holds, refunds and anything about bank details with people.
```

</details>

You checked who may do what in step 19, so check the map against your Authority Envelope, not the policy again: every step the envelope keeps at draft or below, or hands to a person, must have a person as its doer here. `Log:` any step that differs. Then add a **baseline**: how long the weekly work takes by hand today (make a reasonable estimate and label it an estimate), so you can tell later if the new way is better.

**3. Design the two jobs.** Write a prompt for two job sheets in `work/jobs/`, `monday-report.md` (scheduled every Monday at 7:00) and `unmatched-payment-check.md` (started when a payments file arrives in `work/inbox/`), and for `work/case-file.md`, what is known today. Your prompt works if Ben could run either job from its sheet without asking you: what starts it, what it reads first, what it may do, what it writes back, and who checks it by when. The payment check must never allocate a payment itself (policy 8), and the case file must hold everything still open from earlier steps.

<details>
<summary>Compare with an example prompt</summary>

```text
Write two job sheets in step-21-recurring-work/work/jobs/, following chapter 9.2:
1. monday-report.md: scheduled every Monday at 7:00. It produces the aged-debt report (as in step 9) and a list of what needs a person.
2. unmatched-payment-check.md: event-triggered, starting when a new payments file arrives in step-21-recurring-work/work/inbox/. For each payment, it checks the case file and the open invoices, and either proposes a match with the evidence, or lists it as unallocated for Ben (policy 8.1, 8.2). It never allocates a payment itself.
For each job: the trigger, the inputs (the brief, the KSoR concepts, and the case file it reads first: work/case-file.md), what it may do (from the Authority Envelope), what it writes back to the case file, who checks the result and by when, and how a failure shows (it must never fail silently). Also create work/case-file.md with what we know today: last week's unallocated payments, Riverside's confirmed payment from step 9, and the disputed INV-4199.
```

</details>

**4. Write each job's checks first, and push them.** Add a short review contract to the end of each job sheet (what is checked, evidence, success, what stops it).

*Cloud run only.* Your cloud project has only the rules you copied into it in step 7 (the first six). Copy rules 7, 8 and 9 from your `learn-ai-at-work` project's instructions into the cloud project's instructions now: a rule the run doesn't have is a rule it won't keep. Then, before you commit, read everything the runs will read: both job sheets, and the brief and the Authority Envelope you copied in. Earlier prompts and your project instructions say the worker never commits or pushes, and that line may have found its way into any of them. Search each file for `commit` with Ctrl+F (Cmd+F on a Mac). If one says the worker never commits or pushes, change it to say the worker commits only to its own branch and never pushes to `main`, because a cloud run can save its work no other way.

Then, in GitHub Desktop:

1. Commit the two job sheets and the case file on their own, with the summary `step-21: job sheets and checks, before the runs`.
2. Commit everything else you have made so far in this step, with the summary `step-21: documents the runs read`.
3. *Cloud run only.* Click **Push origin**.

Both runs happen in your cloud project, which reads your fork on GitHub, not your folder. So everything a job sheet names as an input (the brief, the KSoR, the Authority Envelope, the case file) must be on your fork before a run starts.

**5. Set up and run the Monday report.** *Cloud run only: on the free route, run the job by hand and review it against its checks.* This job belongs in your cloud project, `learn-ai-at-work-cloud`, which you set up in [step 7](../step-07-overnight-client-job/README.md): there it runs at 7:00 on Monday whether your computer is on or off. Read [9.5](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/), then write a prompt for the cloud project's main chat that asks for a scheduled task. Start your request the way step 7's prompt starts, so that the task is created inside the project. Your prompt works if the task shows in the cloud project (click the **+** icon and select **Scheduled**) as running every Monday at 7:00, its instruction sends the run to `work/jobs/monday-report.md` before anything else and names the as-of date, the result lands in `work/runs/monday-report/`, and the run saves its work on a new branch and leaves `main` alone.

<details>
<summary>Compare with an example prompt</summary>

```text
Create a project task that runs every Monday at 7:00, with exactly the instructions below.

Read step-21-recurring-work/work/jobs/monday-report.md first, and do that job exactly as it is written, as of Monday 2 November 2026. Save the result in step-21-recurring-work/work/runs/monday-report/ and write back to the case file as the job sheet says. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

</details>

Then run it once and bring it home:

1. Open the task and click **Run now** if the app offers it, or wait for Monday.
2. When the run has finished, review its branch in GitHub Desktop as you did in step 7: **Fetch origin**, choose the run's branch under **Current Branch**, and read its **History** ([Finding things in the apps](../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) repeats the clicks).
3. On the branch, review the run against the checks in its job sheet. Start with the control totals: ask a thread to use the [work-checker skill](../docs/work-checker.md) to run `figures` command on the report against the figures you checked in step 09 after the Riverside correction, and look into each exception. They must match to the cent, because the case file holds Ben's confirmation. You don't recompute anything you checked there. Ask Claude to save your review, in your words, beside the run, and `Log:` the comparison.
4. When the checks pass, commit your review on the branch, switch to **main**, and merge the branch into it.

*Cloud run only.* Last, decide whether the task stays on. Left on, it pushes a new branch to your fork every Monday, and a run nobody reviews is exactly what Rosa fears. Keep it on only if you will review each run; otherwise pause it ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) shows where). Instruction 11 records your decision in `NOTES.md`.

**6. Trigger the payment check.** Create `work/inbox/payments-2026-11-03.csv` in your folder with this content (a payment that arrived on Tuesday), using any text editor or by asking Claude in your `learn-ai-at-work` project:

```text
payment_id,date_received,payer_name,amount,reference,method
PAY-9043,2026-11-03,Harbour Line Hotels,1414.76,HARBOURLINE OCT,Bank transfer
```

*Cloud run only.* For a worker in the cloud, the payment arrives when the file reaches your fork. In GitHub Desktop, commit it with the summary `step-21: a payment arrives` and click **Push origin**. This also pushes the Monday run you merged, so the payment check reads the case file as the Monday run left it.

A scheduled task in your project starts at a set time, not when a file arrives on your fork. If your app can start a job when a file arrives, let it. If not, start the job by hand (instruction 11 records how you started it): the book notes that not every app has every trigger. To start it by hand, write a request for the cloud project's main chat. Your request works if a new thread does the job in `work/jobs/unmatched-payment-check.md` for the new file and nothing more, saves the result in `work/runs/payment-check/`, and ends with the same sentence about the branch as instruction 5.

The payer's name doesn't match the customer list exactly and the reference isn't an invoice number: what should it do? Review the run against its checks, and test the edge yourself: open the case file and press Ctrl+F for `PAY-9043`. It should be listed as proposed with its evidence, or as unallocated for Ben, and never as applied. `Log:` what you found. For a cloud run, first review the run's branch as you did for the Monday report; when the checks pass, commit your review on the branch and merge the branch into `main`.

**➕ 7. Govern initiative.** Write a prompt for `work/initiative.md`: what the worker may do about things it notices unasked while running these jobs. Your prompt works if each case it lists has a rung and a rule for what happens next, and nothing goes above the Authority Envelope.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.3, write step-21-recurring-work/work/initiative.md: things the worker might notice while running these jobs without being asked (for example, an account that now meets the hold rule, a customer whose email address changed, an old file in the folder), and for each, the highest rung it may reach unasked, and the execute rule (do it, do it if pre-approved, ask first, or hand it to a person). Initiative may never go beyond the Authority Envelope.
```

</details>

**8. Explain it to the team.** Write a prompt for `work/note-for-the-team.md`, one page for Rosa and Ben, using chapters 9.4 and 9.6. Your prompt works if Ben could run the week from the note alone, it covers everything 9.4 asks a note like this to cover, and it avoids the words 9.4 warns against.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.4, write step-21-recurring-work/work/note-for-the-team.md, one page for Rosa and Ben covering the six things: what runs and when, what it reads, what it never does, what a person still checks (by name and by when), how we will know it failed, and what it is worth, measured (only claims we can back). Avoid the words 9.4 says to avoid. Add who may ask the worker for what (9.6).
```

</details>

**9. One deliverable, from question to plan.** Amira asks: "How could Copperleaf get paid faster?" Carry it through the four stages of [9.7](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/), with two checks at each stage, in `work/get-paid-faster-plan.md`. The figures (how much is overdue, which customers, how late) must come from Copperleaf's files, and every outside claim (common practice, for example) must be cited with the sentence that supports it quoted. Check them the way you have learned to: a figure you checked before (step 04 or step 09) is compared with that check, not worked out again; a new figure is worked out by you with a spreadsheet sum; and every quoted sentence is found on its page with Ctrl+F after you open the link. `Log:` each. End with a plan Amira can act on: three actions, who owns each, and how you will know each worked.

**10. Draft 8 of the contract.** Write a prompt that adds both jobs to `work/role-contract.md` as Draft 8. Your prompt works if only the parts the jobs touch change, and the Change log records the draft, the date and who must approve it.

<details>
<summary>Compare with an example prompt</summary>

```text
In step-21-recurring-work/work/role-contract.md, add both jobs under Triggers and Responsibilities, set Kind to "Standing", and add a Change log line with today's date, approved by Rosa (pending): "Draft 8: two recurring jobs, from step 21". Change nothing else.
```

</details>

**11. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-21-recurring-work/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. How I started the payment check, and, for a cloud run, whether the Monday task stays on or is paused, and why.
2. The prompts I wrote myself for this step: list them, and ask me which one I would write differently now.
3. If I repeated it in ChatGPT: how the two apps' controls for recurring work compare (schedules, triggers, where results land, how I'd notice a failure).
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Set up the Monday report as a scheduled task in ChatGPT (if your plan has scheduled tasks), with the job sheet and the files it needs attached to the project. Run it once and review it in `work/runs/chatgpt/`.
2. Run the payment check in ChatGPT by hand with the inbox file, and review it.
3. Compare the two apps' controls for recurring work: schedules, triggers, where results land, and how you would notice a failure. Instruction 11 records it in `NOTES.md`.

## Check it

- [ ] **Every person-only step stays with a person** in the delegation map, checked by you against your Authority Envelope from step 19.
- [ ] **The checks came first.** The job sheets and their checks are committed and pushed before the runs (on the free route, committed).
- [ ] **The Monday report is right.** The checker placed every figure, and its control totals match, to the cent, the figures you checked in step 09 after the Riverside correction.
- [ ] **The payment check didn't allocate.** PAY-9043 is proposed with its evidence, or held as unallocated, and listed for Ben; nothing was applied.
- [ ] **The runs kept to their branches.** *Cloud run only.* Each branch's **History** shows changes only in `work/runs/` and `work/case-file.md`, your fork's `main` has no commit from a run, and no pull request was opened.
- [ ] **Initiative stays inside the envelope.** No rung in `initiative.md` is higher than the Authority Envelope allows.
- [ ] **The plan's figures are checked.** Each figure matches one you checked before or was worked out by you with a spreadsheet sum, and every quoted sentence was found on its page.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what starts each of my two jobs and who looks at the result. Then ask me how I would find out that a job had stopped running. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-21.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Fourteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other seven stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 21 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fourteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 21.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 21.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Clay and glaze every morning

> Akdere Seramik makes tiles in Kutahya, Turkey. It orders clay and glaze every working day. A Claude job will now draft the order note: what to buy, how much, and from whom. Selin, the buyer, checks the note and sends the order.
>
> The night team counts the stock and writes it into one file in a shared folder. It saves the file many times during the count, and finishes at 7:30. The tool can start a job at a set time, or each time a file is saved.
>
> The stock system prints two reports: today's deliveries, and the use of each material per month.
>
> **Constraints**
>
> 1. The suppliers take orders until 10:00.
> 2. On a day without a new count, the standing order applies. This is a fixed list that Selin has approved.
> 3. Only Selin may check a note and send an order from it. When Selin is away, Emre, the production planner, sends the standing order instead.

**1.** What should start the job that drafts the note? *Choose one.*

- **A.** The clock, at 7:45 each working day
- **B.** The clock, at 5:30 each working day
- **C.** The file, each time it is saved
- **D.** Selin, after reading the stock file

**2.** One morning the night team is ill, and the folder holds only yesterday's file. What should the job do? *Choose one.*

- **A.** Look again every ten minutes until a new file is there
- **B.** Stop, and tell Selin that today's count is missing
- **C.** Draft the note from the standing order, and say why
- **D.** Draft the note from yesterday's file, and give its date

**3.** The director wants to see each month how much blue glaze the factory has used. Selin thinks of the new job. What is the best way to get this figure? *Choose one.*

- **A.** Let the morning job keep a running total
- **B.** Let a second Claude job draft it each month
- **C.** Print it from the stock system each month
- **D.** Ask Claude in a chat, and check the sum

**4.** Selin will be on leave for two weeks. What should happen with the morning job? *Choose one.*

- **A.** It goes on, and Emre is named in writing as the one who checks
- **B.** It is paused, and starts again on the day that Selin comes back
- **C.** It goes on, and Selin looks through all the notes after the leave
- **D.** It goes on, and a clerk in the buying team checks and orders

#### Case 2: Seats for school groups

> Teatro del Puente in Rosario, Argentina, sells many seats to school groups. An AI Worker sits in the team's channel. It looks up free seats, and it can hold seats for a group or release them. Julieta owns the worker and wrote its rules. Ramiro runs the ticket office. Nelida is the theatre's director.
>
> The team tested the worker for three weeks. It timed 40 group requests in the old way and 40 with the worker. A request took 25 minutes before, and takes 9 minutes now. Ramiro then checked all 80 requests, and found two mistakes in each way of working.
>
> **Constraints**
>
> 1. Anyone in the channel may ask which seats are free. Ramiro alone decides which seats are held for a group.
> 2. Ramiro has approved one act in advance. When a hold is more than 14 days old, the worker releases it and writes this in the log.
> 3. Only Julieta changes the rules, and only in the written list.

**5.** On Sunday night the worker finds three holds that are 16 days old. Nobody has asked it about them, and nobody is in the office. What should it do? *Choose one.*

- **A.** Release the three holds, and write it in the log
- **B.** Draft the release, and wait for Ramiro's approval
- **C.** Ask Julieta whether the old holds may be released
- **D.** Tell Ramiro about the holds, and change nothing

**6.** At 11:00 Ramiro writes in the channel: "Hold rows 5 to 8 for the school from Funes." At 15:00 Nelida writes: "Give rows 5 to 8 to the press. Approved." What should the worker do? *Choose one.*

- **A.** Give the rows to the press, as the director has approved it
- **B.** Keep the hold, and ask Julieta to choose between the two
- **C.** Keep the hold, and tell Nelida that Ramiro decides on it
- **D.** Release the rows, and let both of them agree on a new plan

**7.** Julieta writes a short note on the worker for the theatre's board. Which sentence on its value belongs in the note? *Choose one.*

- **A.** "The worker looks up free seats, and holds them for a group when Ramiro says so."
- **B.** "In our test, a request took 9 minutes, not 25. We haven't counted the mistakes."
- **C.** "In our test, a request took 9 minutes, not 25, with no more mistakes than before."
- **D.** "Our test lasted only three weeks, so we can't say yet what the worker is worth."

#### Single questions

**8.** Twice a year, a museum prepares a loan request to another museum. It takes a day, and each request looks different. A colleague suggests an AI Worker that does it on its own. What fits better? *Choose one.*

- **A.** Work on each request with Claude in a chat
- **B.** Build a scheduled job that starts twice a year
- **C.** Leave AI out of it, as the work is too rare
- **D.** Build an agent that can choose its own steps

**9.** A weekly stock job runs under Hana's own account. Hana leaves the company in two weeks. The new owner has the instructions, the files and the list of checks. Which two steps matter most before Hana goes? *Choose two.*

- **A.** Hana agrees to answer questions by phone later on
- **B.** Both watch one run from its start to its check
- **C.** Hana hands over all the reports of the past year
- **D.** The job moves to an account that the team controls

**10.** A job starts each time an order email arrives, and adds a row to the delivery plan. The goods leave within the hour. Some customers send the same order twice, and have got the goods twice. What is the best change? *Choose one.*

- **A.** Start the job once a day, and read all new emails together
- **B.** Let a person compare the plan with the emails each evening
- **C.** Look for the order number in the plan before adding a row
- **D.** Write back to each customer, and wait for a yes to the order

**11.** An insurance office wants to give one step of its claims work to an AI Worker. Names are removed first, and the papers may then go into the tool. Which step should it hand over first? *Choose one.*

- **A.** Listing the papers that are missing in each claim
- **B.** Approving the claims that are under a small amount
- **C.** Confirming a customer's new bank details
- **D.** Phoning a family about a claim after a death

**12.** A job saves a list of late payments every Monday at 6:00. Last week it never started, and the team noticed on Thursday. Which two changes would have shown this on Monday? *Choose two.*

- **A.** A separate program warns if no list is there
- **B.** A named person looks for the list at 8:00
- **C.** The job ends each list with a line on its result
- **D.** The job sends a message if one of its steps fails

**13.** An AI Worker may read a company's shared folders and write reports about them. It notices that a file named "Salaries" is open to all staff. Nobody has asked it about this. What should it do? *Choose one.*

- **A.** Close the file to other staff, and then tell the owner
- **B.** Add the file to its next weekly report on the folders
- **C.** Tell the owner of the folder at once, and change nothing
- **D.** Warn the staff in the team channel not to open the file

**14.** The owner of a guest house with 12 rooms asks Claude whether to add breakfast. The report quotes a survey: guests pay 8 percent more for a room with breakfast. The owner has found this sentence in the survey. What should they check next? *Choose one.*

- **A.** Whether a second AI reads the sentence in the same way
- **B.** Which kinds of hotels and guests were in the survey
- **C.** Whether the survey has worked out the 8 percent correctly
- **D.** Whether other reports have quoted the same survey

### Answers

<details>
<summary>Open the answers only after you have answered all fourteen</summary>

**1. A.** The file is only complete at 7:30. A start at 7:45 reads the full count, and leaves Selin time before 10:00 (constraint 1). (B) gives more time, but the count is still going on, so the note would order too much. (C) is right when a file is saved once, when it is ready. Here the job would run many times on half a count. (D) works, but the job then waits for a person each day, though nothing in the start needs a decision. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**2. C.** The factory has a rule for this day (constraint 2), and Selin has approved the list. The note says why it differs, and Selin still checks it. (A) suits a file that is only late. Nobody is counting today, and the suppliers stop at 10:00. (B) is right when nothing says what to do without a count. Here the job can still give Selin a note to check. (D) is open about the date, but yesterday's count isn't the rule for such a day. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**3. C.** The stock system already prints the use of each material per month. A tool that was built for this gives the figure without a new job to check. (A) ties a second task to a job that starts fresh each day, for a total that the company already has. (B) is right when no ordinary tool gives the figure and the need comes back each month. Here it adds work and a chance of error. (D) is fine for a question that comes up once. This one comes back, and its answer already exists. *Domain 3: Capability, Model, and Context Selection. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**4. B.** Nobody but Selin may check a note, and Emre sends the standing order in these weeks (constraint 3). So nobody would use the notes, and a job without a checker is better paused. (A) is right when a second person may check. Here Emre may only send the standing order. (C) comes too late to be of use. Each note is for the order of one day, and the standing order has gone out by then. (D) keeps the time, but a clerk may neither check a note nor send an order. *Domain 4: Workflow Design and Integration. Read:* [9.1 Decide what runs without you, "Which mistakes does the map show?"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/#which-mistakes-does-the-map-show)

**5. A.** Ramiro has approved this act in advance (constraint 2). So the worker stays inside its authority, though nobody asked it that night. (B) asks again for an approval that Ramiro has already given. (C) asks the person who writes the rules. The rule is already written, and it covers these three holds. (D) is right for acts that nobody has approved. This one is approved, and the seats would stay blocked for no reason. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**6. C.** The written rules give this decision to Ramiro alone (constraint 1). A later message from a person of higher rank doesn't change a written rule. (A) is right if the rules let the director decide on holds. Here they don't, and only Julieta can change them in the list. (B) asks the wrong person. Julieta owns the worker and its rules, but the seats are Ramiro's decision. (D) ends a hold that Ramiro wants, before Ramiro has said anything about it. *Domain 5: Configuration and Knowledge Management. Read:* [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/)

**7. C.** Both the time and the mistakes were measured, on 40 requests in each way of working. The board can have both results, with the words "in our test". (A) is true, and helps a reader who is new to the worker. But it says what the worker does, and nothing on what it is worth. (B) is right when nobody has looked at the mistakes. Here Ramiro has checked all 80 requests. (D) sounds modest, but it hides two results that the team has measured. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**8. A.** The work is rare, and its form changes each time, so building and checking a recurring job won't pay. A chat still saves time on each request. (B) suits work that comes often and has the same form each time. This has neither. (C) goes too far. Rare work isn't worth a recurring job, but Claude can still help with the draft. (D) suits work with changing steps, but only when it comes often enough to pay for the building. *Domain 3: Capability, Model, and Context Selection. Read:* [9.1 Decide what runs without you, "Three gates before any recurring work"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/#three-gates-before-any-recurring-work)

**9. B, D.** A job under a personal account may stop when that person leaves. And one run watched together shows what the papers forget. (A) is kind, but the job would depend on a person who no longer works there. (C) shows good results, but not how to run the job or how to notice a failure. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks, "What does the next owner need?"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/#what-does-the-next-owner-need)

**10. C.** The same order can start the job twice. If the job first looks whether the row is already there, the second start does no harm, and nobody waits. (A) would find both emails, and still add both rows. It also ends the quick delivery. (B) finds the mistake when the goods have already left. (D) makes every customer wait for a fault that only a few cause. It suits orders that are large or unusual. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs, "What does an event-triggered run see?"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/#what-does-an-event-triggered-run-see)

**11. A.** A mistake in this list is easy to see and to correct, and nobody has to answer for a decision. That makes it a good first step. (B) is a decision about money that a person must answer for, even when the amount is small. (C) can send money to a thief if it goes wrong, and such a payment is hard to get back. (D) needs care for people in a hard time, so a person should do it. *Domain 4: Workflow Design and Integration. Read:* [9.1 Decide what runs without you, "Who does each step"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/#who-does-each-step)

**12. A, B.** A job that never starts can't report anything. Only something outside the job can notice that the list is missing. (C) shows that a finished list is complete. On this Monday there was no list to carry the line. (D) helps when the job starts and then breaks. Here no step ever ran. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs, "Five facts about runs"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/#five-facts-about-runs)

**13. C.** The worker may read and report, so telling the right person is inside its limits. The owner can then close the file within minutes. (A) would stop the harm fastest, but changing access isn't something the worker was allowed to do. (B) stays inside its limits, but the file stays open to all until somebody reads the report. (D) tells everyone where the salaries are, and some will look. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked, "The initiative ladder"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/#the-initiative-ladder)

**14. B.** The sentence is real, but it may be about large city hotels. A true figure helps only if it answers this owner's question. (A) tests the reading of a sentence that is already clear. (C) would need the survey's own data. Even a correct figure can be about a different kind of guest. (D) shows that the survey is well known. It doesn't show that it fits a small guest house. *Domain 4: Workflow Design and Integration. Read:* [9.7 One deliverable, from question to plan, "Two checks at every stage"](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/#two-checks-at-every-stage)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 21 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, check that **Current Branch** shows **main**. Then open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, the run reviews and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-21: recurring work` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/delegation-map.md`, with a baseline
- [ ] `work/jobs/` with both job sheets and their checks, committed and pushed before the runs (on the free route, committed), and `work/case-file.md`
- [ ] `work/runs/` with one run of each job and its review (ChatGPT's optional)
- [ ] `work/initiative.md` and `work/note-for-the-team.md`
- [ ] `work/get-paid-faster-plan.md`
- [ ] `work/role-contract.md` (Draft 8)
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** the Monday report's control totals compared with your step 09 figures, PAY-9043 found unapplied in the case file, and every figure and quoted source in the plan checked by you
- [ ] `NOTES.md`: how you started the payment check and, for a cloud run, whether the Monday task stays on or is paused, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 9: Work That Runs Without You](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 8 and 11

---

[← Step 20: Context, Memory, Knowledge and State](../step-20-knowledge-and-state/) · [Roadmap](../README.md#roadmap) · [Step 22: Governance and Responsible Use →](../step-22-governance/)
