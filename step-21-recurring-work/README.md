# Step 21: Work That Runs Without You

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Decide which receivables work should run without you, and govern it. You set up two recurring jobs, a Monday aged-debt report on a schedule and a check that starts when a payment arrives that matches no invoice, each with its trigger, inputs, limits and the person who checks it. You also decide what the worker may do unasked, explain to the team what runs and who still checks, and carry one job from question to plan: a researched, checked plan for Amira on how Copperleaf could get paid faster.

> 🍃 **Copperleaf's ask:** Rosa does not want to remember to start the Monday report, but she also does not want work happening that nobody looks at.

> ⏱️ **About 7 to 9 hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, where to save, and ends with *never commit or push*; anything that drafts for a customer adds *draft only, send nothing*. Keep the prompts you wrote in `NOTES.md`.

> 🆓 **On the free route:** run each job by hand at its trigger (Monday 7:00, and when you create the inbox file), and mark both runs **simulated**. Everything else in the step works as written.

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
- `NOTES.md`: how the apps compared (if you did the optional ChatGPT part)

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

**1. Sync, open your project, and bring the living documents forward.** Sync your fork, pull in GitHub Desktop, open your Claude project's main chat, and paste:

```text
I'm doing Step 21 of the bootcamp. Copy step-20-knowledge-and-state/work/role-contract.md, brief.md, review-contract.md, authority-envelope.md and the ksor folder to step-21-recurring-work/work/, unchanged. Never commit or push.
```

**2. Who does each step.** Write a prompt for a delegation map of Copperleaf's weekly receivables work, saved as `work/delegation-map.md`, using chapter 9.1. Your prompt works if the map covers every step from the payments arriving to the reminders going out, gives each step a doer by name and its policy section, passes 9.1's gates and avoids its common mapping errors, and leaves with people everything the policy reserves for them.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.1 of The AI Agent Factory, make step-21-recurring-work/work/delegation-map.md for Copperleaf's weekly receivables work, from the payments arriving to reminders going out. For each step: who does it (the worker or a named person: Rosa, Ben or me), the three gates (may it go to a worker; who should own it; what supports it), and the policy section that applies. Show the three common mapping errors from 9.1, if any appear. Keep sending, approving holds, refunds and anything about bank details with people. Never commit or push.
```

</details>

Check each "person" step against policy section 11. Then add a **baseline**: how long the weekly work takes by hand today (make a reasonable estimate and label it an estimate), so you can tell later if the new way is better.

**3. Design the two jobs.** Write a prompt for two job sheets in `work/jobs/`, `monday-report.md` (scheduled every Monday at 7:00) and `unmatched-payment-check.md` (started when a payments file arrives in `work/inbox/`), and for `work/case-file.md`, what is known today. Your prompt works if Ben could run either job from its sheet without asking you: what starts it, what it reads first, what it may do, what it writes back, and who checks it by when. The payment check must never allocate a payment itself (policy 8), and the case file must hold everything still open from earlier steps.

<details>
<summary>Compare with an example prompt</summary>

```text
Write two job sheets in step-21-recurring-work/work/jobs/, following chapter 9.2:
1. monday-report.md: scheduled every Monday at 7:00. It produces the aged-debt report (as in step 7) and a list of what needs a person.
2. unmatched-payment-check.md: event-triggered, starting when a new payments file arrives in step-21-recurring-work/work/inbox/. For each payment, it checks the case file and the open invoices, and either proposes a match with the evidence, or lists it as unallocated for Ben (policy 8.1, 8.2). It never allocates a payment itself.
For each job: the trigger, the inputs (the brief, the KSoR concepts, and the case file it reads first: work/case-file.md), what it may do (from the Authority Envelope), what it writes back to the case file, who checks the result and by when, and how a failure shows (it must never fail silently). Also create work/case-file.md with what we know today: last week's unallocated payments, Riverside's confirmed payment from step 7, and the disputed INV-4199. Never commit or push.
```

</details>

**4. Write each job's checks first.** Add a short review contract to the end of each job sheet (what is checked, evidence, success, what stops it), and commit the two job sheets and the case file on their own (`step-21: job sheets and checks, before the runs`).

**5. Set up and run the Monday report.** Set it up as a scheduled task ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) shows where), following [9.5](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/), with an instruction that points to `work/jobs/monday-report.md`. As in step 3, the task is created on your computer, not in the project: it runs only while Claude Desktop is open and your computer is awake, and its first run may stop to ask for your permission, so check what it asks before you allow it. Run it once (use **Run now** if the app offers it, or wait for the time). Save the result in `work/runs/monday-report/`, and review it against its checks.

**6. Trigger the payment check.** Create `work/inbox/payments-2026-11-03.csv` with this content (a payment that arrived on Tuesday), using any text editor or by asking Claude:

```text
payment_id,date_received,payer_name,amount,reference,method
PAY-9043,2026-11-03,Harbour Line Hotels,1414.76,HARBOURLINE OCT,Bank transfer
```

If your app can start a job when a file arrives, let it. If not, run the job by hand, and say so in `NOTES.md`: the book notes that not every app has every trigger. Save the result in `work/runs/payment-check/`. The payer's name doesn't match the customer list exactly and the reference isn't an invoice number: what should it do? Review it against its checks.

**7. Govern initiative.** Write a prompt for `work/initiative.md`: what the worker may do about things it notices unasked while running these jobs. Your prompt works if each case it lists has a rung and a rule for what happens next, and nothing goes above the Authority Envelope.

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

**9. One deliverable, from question to plan.** Amira asks: "How could Copperleaf get paid faster?" Carry it through the four stages of [9.7](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/), with two checks at each stage, in `work/get-paid-faster-plan.md`. The figures (how much is overdue, which customers, how late) must be worked out from Copperleaf's files, and every outside claim (common practice, for example) cited with a source you opened. End with a plan Amira can act on: three actions, who owns each, and how you will know each worked.

**10. Draft 8 of the contract.** Write a prompt that adds both jobs to `work/role-contract.md` as Draft 8. Your prompt works if only the parts the jobs touch change, and the Change log records the draft, the date and who must approve it.

<details>
<summary>Compare with an example prompt</summary>

```text
In step-21-recurring-work/work/role-contract.md, add both jobs under Triggers and Responsibilities, set Kind to "Standing", and add a Change log line with today's date, approved by Rosa (pending): "Draft 8: two recurring jobs, from step 21". Change nothing else.
```

</details>

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Set up the Monday report as a scheduled task in ChatGPT (if your plan has scheduled tasks), with the job sheet and the files it needs attached to the project. Run it once and review it in `work/runs/chatgpt/`.
2. Run the payment check in ChatGPT by hand with the inbox file, and review it.
3. In `NOTES.md`, compare the two apps' controls for recurring work: schedules, triggers, where results land, and how you would notice a failure.

## Check it

- [ ] **Every person-only step stays with a person** in the delegation map, checked by you against policy section 11.
- [ ] **The checks came first.** The job sheets and their checks are committed before the runs.
- [ ] **The Monday report is right.** Its totals match your checked step 2 figures.
- [ ] **The payment check didn't allocate.** PAY-9043 is proposed with its evidence, or held as unallocated, and listed for Ben; nothing was applied.
- [ ] **Initiative stays inside the envelope.** No rung in `initiative.md` is higher than the Authority Envelope allows.
- [ ] **The plan's figures are yours.** You worked out each figure in the plan from Copperleaf's files, and opened every cited source.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all thirteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A team wants a worker to check new payments every time one arrives, rather than each Monday. What kind of trigger is this? *Choose one.*

- **A.** Scheduled
- **B.** Event-triggered
- **C.** Manually started
- **D.** Continuously running

**2.** A recurring worker notices a customer's address seems wrong and, unasked, updates it in the system. Its envelope allows only drafting. What should govern this initiative? *Choose one.*

- **A.** Initiative is welcome when it fixes a clear error, as here
- **B.** It may update records it is confident about, and log each one
- **C.** It may draft or recommend the change, but not make it itself
- **D.** It may change records, if the owner reviews them that week

**3.** A delegation map is drawn for month-end. Which TWO belong on it? *Choose two.*

- **A.** The model and effort used for each step
- **B.** How long each step took last month
- **C.** Each step, and who does it: the worker or a person
- **D.** What supports each step: files, tools, approvals

**4.** A weekly worker reads its case file, which says a customer was "on hold as of Monday." It's now Thursday. How should the worker treat that? *Choose one.*

- **A.** As the truth now: the case file is the official record
- **B.** As outdated, so the worker ignores it and starts the case over
- **C.** As a memory to delete: it is more than three days old
- **D.** As the latest known, with its date; check before acting

**5.** A weekly report job must run every Monday without anyone starting it. Which TWO must its job sheet state? *Choose two.*

- **A.** The trigger and the exact inputs it reads
- **B.** The model's settings for each weekly run
- **C.** The chart style the report should use
- **D.** Who checks the output, and by when

**6.** A recurring job sometimes runs before the new sales file arrives. What is the best fix? *Choose one.*

- **A.** Run it twice each Monday, so one of the runs sees the new file
- **B.** Move it to Monday evening and have a person review the output
- **C.** Check the input is there and current; stop with a message if not
- **D.** Let it use last week's file when the new one hasn't arrived yet

**7.** Which task is the best fit for an agent that runs on its own? *Choose one.*

- **A.** Deciding whether to end a contract with a late supplier
- **B.** A repeated report with clear inputs, checked by a person
- **C.** Negotiating a price live with a customer on a call
- **D.** Approving exceptions to the expense policy after review

**8.** While preparing a report, a worker also emails a supplier it thinks is late. No one asked it to. What should govern this? *Choose one.*

- **A.** A rule on unasked actions: it may suggest, never contact outsiders
- **B.** Nothing more: the email was helpful, and the supplier really was late
- **C.** A larger model, which judges better when to email suppliers
- **D.** A review of its sent emails at the end of each week

**9.** A worker in a shared team project gets a request from a new intern to change a shared policy file. What should happen? *Choose one.*

- **A.** Make the change: the intern is a member of the project
- **B.** Make the change, then have the owner review and approve it
- **C.** Ask Claude to judge whether the change is reasonable
- **D.** Draft it for the file's named owner, whose approval counts

**10.** A manager asks a worker to research how three competitors price a service and recommend one option. Which surface and setup fit best? *Choose one.*

- **A.** A project with research on, holding the brief and the work
- **B.** A quick chat, with the three competitors' names pasted in
- **C.** A spreadsheet artifact filled in from the model's own knowledge
- **D.** A scheduled task that checks the competitors' prices each week

**11.** Which description of a weekly report job is best for the people who rely on it? *Choose one.*

- **A.** "It's fully automated and hands-free, so nobody needs to touch it now"
- **B.** "Mondays at 7 it drafts the report and never sends; Maria reviews it"
- **C.** "It only drafts, so please keep doing the whole review yourself by hand"
- **D.** "It runs by itself and checks its own work, so you can trust the result"

**12.** A recurring job is being handed to a new owner. Which handover is complete enough? *Choose one.*

- **A.** Their name as owner, where the setup lives, the checks, a run watched together
- **B.** A copy of the instructions emailed to them, and a promise of help if needed
- **C.** Access to the folder, so they can work out the job from its files over time
- **D.** The last month's outputs, so they can see what good results look like for it

**13.** A Thursday job writes a note for the payment run. How should the team know if a run fails? *Choose one.*

- **A.** The job emails an error message whenever one of its steps goes wrong
- **B.** The worker adds a line to its own note saying the run went as planned
- **C.** A person looks for the note at a set time, and reviews by hand if it is missing
- **D.** The team waits until a payment goes wrong, and then traces the error back to the job

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. B.** Started by something happening is event-triggered; started by the clock is scheduled (A). A manually started run (C) needs a person, and "continuously running" (D) isn't a kind of trigger. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**2. C.** Unasked initiative stays inside the authority already granted, so executing beyond drafting breaks the envelope. A, B and D let it act beyond drafting. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**3. C, D.** A delegation map lists the steps, who does each and what supports it. The model (A) and past timings (B) aren't part of it. *Domain 4: Workflow Design and Integration. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**4. D.** A case file shows the latest known state with its date, not the truth now (A). Ignoring it (B) or deleting it (C) throws away useful state. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**5. A, D.** Every run needs its trigger, its inputs and a named checker. Model settings (B) and chart style (C) don't govern the run. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**6. C.** A job should check its inputs and stop rather than guess. Running twice (A) or later with a review of the output (B) still doesn't check the input, and last week's file (D) gives wrong figures. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**7. B.** Clear, repeated, checkable work fits an agent that runs on its own. The others need a person's judgment or authority. *Domain 3: Capability, Model, and Context Selection. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**8. A.** Initiative needs its own limits. Accepting it (B) allows unasked outward action, and a model (C) or a weekly review (D) doesn't stop it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**9. D.** In a shared room, the knowledge owner approves before the change. A skips the owner, B asks for approval only after the change is made, and C hands the decision to the model. *Domain 5: Configuration and Knowledge Management. Read:* [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/)

**10. A.** A research job needs search, citations and a place to keep the work. A plain chat (B) and the model's knowledge (C) don't cite current sources, and a schedule (D) isn't needed for a one-off. *Domain 3: Capability, Model, and Context Selection. Read:* [9.7 One deliverable, from question to plan](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/)

**11. B.** Say what runs and when, what it never does, and who still checks, by name. "Fully automated" (A) and "checks its own work" (D) promise more than the design does, and "it only drafts" (C) undersells it, so people redo work it already does. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**12. A.** A workflow outlasts its builder only if the next owner gets the essentials: their name as owner, where the instructions and knowledge live, what each run reads and makes, the checks and who does them, how to tell it failed, and one run watched together. B, C and D each give only part of that. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**13. C.** A failure check has to sit outside the run, because a run that fails quietly may send nothing at all. An error email (A) and the worker's own line (B) depend on the run working, and waiting for a wrong payment (D) is too late. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-21: recurring work` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-21-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/delegation-map.md`, with a baseline
- [ ] `work/jobs/` with both job sheets and their checks, committed before the runs, and `work/case-file.md`
- [ ] `work/runs/` with one run of each job and its review (ChatGPT's optional)
- [ ] `work/initiative.md` and `work/note-for-the-team.md`
- [ ] `work/get-paid-faster-plan.md`
- [ ] `work/role-contract.md` (Draft 8)
- [ ] **Checked:** the Monday report's totals compared with your step 2 figures, and every figure in the plan worked out by you
- [ ] `NOTES.md`: how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-21-done` and pushed

## References

- [Chapter 9: Work That Runs Without You](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 8 and 11

---

[← Step 20: Context, Memory, Knowledge and State](../step-20-knowledge-and-state/) · [Roadmap](../README.md#roadmap) · [Step 22: Governance and Responsible Use →](../step-22-governance/)
