# Step 09: One Setup for the Month-End

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 09` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Follow the book's fourth case. Copperleaf's month-end receivables report takes two days of copying between files. You join the features you already use (a project, a skill, and a small script that Claude writes and you check by its results, not by reading it) into one setup, run it for October, and check the report before Rosa sees it. This step ends the first milestone.

> 🍃 **Copperleaf's ask:** Rosa wants the month-end receivables report ready on the first working morning of each month, built the same way every time, whoever runs it.

> ⏱️ **About 5 to 7 hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 3½ to 5 hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [What the setup did](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/what-the-setup-did/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 5 (second half).** In class: instructions 1 to 5, and a defence rehearsal in pairs. At home: instructions 6 to 8, **defence 1**, the must-read lesson, the Check yourself round and the practice questions ([class 5 workspace](../docs/classes/class-05.md); [how the semester edition works](../docs/semester-edition.md)).

> 🆓 **On the free route:** skills work on the free plan too, so add the skill as written. If your plan won't take an upload, paste the skill's steps into an ordinary chat instead and mark it **simulated**. The script, the run and the tests work as written.

> 🎯 **The AI skill in this step:** joining a project, a skill and a small script into one setup that runs the same way every month, testing it by its results instead of reading its code, and fixing it through a corrections file the next run picks up. Copperleaf is only the material you practise on. The facts below are all the receivables knowledge this step needs.
>
> **Facts for this step**
>
> - The run date is **Monday 2 November 2026**. The report must agree with your checked step 04 figures (`step-04-three-deliverables/work/claude/figures.csv`). If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.
> - Rosa's decisions on last week's unmatched payments are in [`step-04-three-deliverables/start/rosas-decisions.md`](../step-04-three-deliverables/start/rosas-decisions.md).
> - A payment is applied only when payer, reference and amount match one open invoice, or a person has confirmed it (policy 8.1). An account goes on hold when an invoice is more than 60 days overdue, or the balance is more than 10 percent over its limit (policy 4.1).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Case 4: Nisha's Month-End](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/overview/): the case this step follows.
- [Two days of copying](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/two-days-of-copying/): the problem the setup solves.
- [One place for Northgate](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/one-place-for-lakeshore/): keeping a client's files in one place.
- [The run](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/the-run/): what the month-end run does, step by step.
- [Lab: build the month-end](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/lab-build-the-month-end/): the book's version of the setup. The Copperleaf job below replaces it.
- [What the setup did](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/what-the-setup-did/): what each part of the setup was for.
- [Final assessment: four questions](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/final-assessment-four-questions/): the final assessment for the whole first section.
- [Exhibits](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/exhibits/): the case's documents.
- [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/questions-for-discussion/): the questions you answer in your notes.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

In steps 3 to 8 you used each feature on its own: a brief, deliverables, a project, a scheduled run, a second opinion, a skill. Month-end work is where they come together. A report that is rebuilt by hand each month comes out slightly different each time, depending on who builds it. A **setup** fixes that: the project holds the files and the standing instructions, the skill holds the steps, and a small script does the arithmetic the same way every time. Then any of the team can run it and get the same report.

You don't need to read code. You check a script the way an accountant checks a calculator: give it inputs whose answer you already know, and see if it gets that answer.

## What you will learn

- How a project, a skill and a script divide one recurring job between them.
- How to check a script by its results, using figures you have already checked.
- How to fix a mistake by hand, then make the next run pick it up.
- What each part of a setup is for, and what still needs a person.

## What you will make

- `work/month-end/instructions.md`: the standing instructions for the month-end job
- `work/month-end/skill/copperleaf-month-end/SKILL.md`: the skill with the job's steps
- `work/month-end/build_report.py`: the script Claude writes, which you check by its results
- `work/month-end/corrections.csv`: corrections a person has confirmed, read by every run
- `work/month-end/october-report.md`: October's report, from the first run and again after a correction
- `work/test-and-approval.md`: how you tested the setup, and Rosa's approval
- `NOTES.md`: your answers to the four final-assessment questions and the discussion questions
- A recorded project defence, because this step ends milestone 1
- `work/checker-report.md`: the checker's report on the October report, unedited, with Claude's review beside it

## Key concepts

- **Setup:** the project, instructions, skill and script that together do a recurring job the same way each time.
- **Script:** a short program that does the arithmetic. Claude writes it; you check it by its results.
- **Check by results:** run the script on inputs whose answer you already know, and compare.
- **Corrections file:** a file of fixes a person has confirmed, which every run applies, so a fix made by hand isn't lost next month.
- **Month-end report:** the summary of what customers owe at the end of a month: totals by age band, overdue accounts, holds, disputes and unmatched money.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold seven rules, so the prompts don't repeat them: the report will quote its policy lines (rule 1), open with its control totals (rule 3), take figures from checked files (rule 4) and draft only (rule 5). Log every test as you go: type `Log:` in your Step 09 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 09 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 09". In it, copy step-09-month-end-setup/start/test-and-approval.md to step-09-month-end-setup/work/test-and-approval.md: it lists this step's tests, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a test or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Make the two files the job needs.** Paste:

```text
Make two files, and nothing else yet:

1. step-09-month-end-setup/work/month-end/instructions.md: standing instructions for Copperleaf's month-end receivables report. Inputs: copperleaf/invoices.csv, copperleaf/payments-week-44.csv, copperleaf/customers.csv, the policy, and work/month-end/corrections.csv. Rules: apply a payment only when payer, reference and amount match one open invoice exactly, or when corrections.csv confirms it (policy 8.1); hold everything else as unallocated; age every open invoice as of the run date; keep disputed invoices out of the bands; say at the top which files and policy version were used, then the control totals: open before the payments, applied, open now, and unallocated.
2. step-09-month-end-setup/work/month-end/corrections.csv, with the columns payment_id, invoice_no, amount, confirmed_by, date and note, and one row for each payment Rosa approved in step-04-three-deliverables/start/rosas-decisions.md (one row for each invoice a payment pays), confirmed by Rosa on 2 November 2026.

Show me both before saving.
```

Check the corrections file in one move: put it beside `rosas-decisions.md` and see one row for each invoice a payment Rosa approved pays, with nothing else. `Log:` it.

**3. Build the setup.** Paste:

```text
Now write two more files:

1. step-09-month-end-setup/work/month-end/build_report.py, a short Python script that follows instructions.md exactly and writes step-09-month-end-setup/work/month-end/october-report.md with: run date and inputs; total open; totals by band (not yet due, 1-30, 31-60, 61-90, over 90); disputed total; unallocated payments with their total; the five largest balances against their credit limits; accounts that meet the hold rule in policy 4.1, each with the 4.1 line it meets and the figure that triggers it, and under them the account closest to each trigger that doesn't meet it (the oldest invoice under 60 days, and the highest balance as a share of its limit); and invoices at the 45-day final-notice stage. Add short comments that say why, not what.
2. step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md: the steps to run it: read instructions.md, run the script with the run date, check the report's totals add up, list anything unallocated or needing a person, and stop; never send.

Explain in five plain sentences what the script does. Then wait.
```

**4. Run it for October.** Paste:

```text
Run build_report.py with the run date 2026-11-02, the first working morning of November. Show me the report.
```

> 💡 **The script needs Python, and you don't have to install it yourself first.** Python is a programming language, and `build_report.py` is a short program in it. Claude writes it and runs it for you. Often it runs on Claude's own computer in the cloud, which already has Python. If it runs on your computer and Claude says Python isn't installed: on a Mac, a window may offer to install the "command line developer tools"; click **Install**, wait for it to finish, and ask Claude to try again. On Windows, install Python from [python.org](https://www.python.org/downloads/) (on the first screen, tick **Add python.exe to PATH**), restart Claude Desktop, and ask again. If you would rather install nothing, ask: `Run build_report.py on your own computer in the cloud, not mine, and save the report into my folder.` You never need to read or edit the code; you test it by its results, below.

**5. Test it by its results.** You don't read the code: you test what it produces, against figures you have already checked. `Log:` each test.

1. **The roll-forward.** Ask the thread to use the [work-checker skill](../docs/work-checker.md) to run `figures` command on `october-report.md` against your checked `figures.csv` and `copperleaf/payments-week-44.csv`, saved as `work/checker-report.md`: every figure it can't place is an exception you look into. Then the control totals should tie to your step 04 checks: open before **minus** applied equals open now, and applied **plus** unallocated equals your step 03 total of last week's payments. Open now must be your checked total from step 04's `my-checks.md`.
2. **The bands.** The checker's report shows where each band total and the disputed total come from; any it marks "not found" is one to compare with your checked step 04 figures. If any differ, find out which one is right before going on.
3. **The hold list, at its edges.** For each account on the list, find the 4.1 line it quotes in the policy on GitHub (**Ctrl+F** or **Command+F**). Then look at the two "closest" accounts the report names: sort your checked `figures.csv` by `days_overdue` to confirm the oldest invoice under 60 days, and check the share of its limit against 4.1's "more than 10 percent over". Neither should be on hold.

**6. Fix it by hand, then run again.** Riverside Deli's payment with the reference "OCT STATEMENT" was unallocated. Pretend Ben has now phoned Riverside, and they confirmed it pays INV-4220. Add one row to `work/month-end/corrections.csv` by asking Claude:

```text
Add a row to corrections.csv: PAY-9037 pays INV-4220 in full (495.46), confirmed by Ben by phone on 2 November 2026. Change nothing else.
```

Run the script again. Check that only what should change did, with one subtraction each: the total open, the 1 to 30 days band and the unallocated total each fall by exactly 495.46, every other band is the same, and **Ctrl+F** or **Command+F** for INV-4220 finds it no longer open. `Log:` it.

**7. Add the skill to the project.** Zip the `skill/copperleaf-month-end` folder and add it as in step 8 ([Skills and connectors](../step-00-readiness-check/README.md#skills-and-connectors)). In the main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) to run `Run the Copperleaf month-end report for the run date 2026-11-02.` Compare its control totals and band totals with your corrected run, line by line. `Log:` it.

**8. Approve it, then finish.** Ask the thread to add Rosa's approval at the end of `work/test-and-approval.md`, naming the files it covers (instructions, skill, script and corrections file) and the date, only if every test above passed. Then do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/check-yourself/) round on your own, without AI help, and paste:

```text
Help me finish step-09-month-end-setup/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. My answers to the case's four questions: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/final-assessment-four-questions/
2. My answers to the case's questions for discussion. Ask me; don't answer for me.
3. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
4. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
5. What I learned.
6. What was hard, and how I got past it.
7. What I'll learn next on my own.
```

Then record your defence (below).

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach the five input files, `instructions.md` and `build_report.py`.
2. Ask ChatGPT to run the script with the run date 2026-11-02 (it runs code in its own environment) and give you the report to download. Save it as `work/chatgpt-october-report.md`.
3. Compare it with Claude's report: every figure must match, because the script and the inputs are the same. If anything differs, find out why.

> 🌍 **Optional: in your own field.** Think of one task you repeat every month in your own work. Write its standing instructions (inputs, rules, what it never does) in `NOTES.md`, as you did for the month-end report, and say how you would test the setup by its results. Describe it with made-up examples, never real data. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

## Check it

You logged these as you went, so this is one read of `work/test-and-approval.md`. Every row has your result in your words.

- [ ] **The corrections file** has one row for each invoice a payment Rosa approved pays, and nothing else.
- [ ] **The roll-forward ties** to your step 04 and step 03 checked totals, and every band and the disputed total match your checked figures.
- [ ] **The hold list is right at its edges.** Each listed account's 4.1 line found, and neither "closest" account meets 4.1.
- [ ] **The correction worked, and only it.** Three totals fell by exactly 495.46, and nothing else changed.
- [ ] **Same result, fresh thread.** The skill's run matches your corrected run line by line.
- [ ] **The run says what it used,** at the top, and **nothing else changed** outside this step's folder.
- [ ] **Approved after the evidence.** Rosa's approval comes after every test passed, and names the four files.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

Before your correction, the October report shows the same figures as step 04: open before **65,832.94**, applied **28,954.69**, total open **36,878.25**, unallocated **2,413.22** (applied plus unallocated **31,367.91**, last week's payments). The only account on hold is **Harbourline** (INV-4141, 72 days overdue, 4.1). The oldest invoice under 60 days is Harbourline's INV-4161 (58 days, the 45-day final-notice stage); the highest share of a limit is **The Lantern Room**, 6,484.91 against 7,000 (about 93 percent), which is under its limit, not more than 10 percent over it. After you add the correction row confirming PAY-9037 against INV-4220: total open **36,382.79**, the 1 to 30 band **11,946.45**, unallocated money down from **2,413.22** to **1,917.76**, and INV-4220 drops off the reminder list. No other band changes.

</details>

### Good, weak and failed: compare your own work

These examples are made up and show no Copperleaf figures. Compare your own files with them before you tick the boxes above.

**The top of `october-report.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Run date: Monday 2 November 2026. Inputs: `invoices.csv`, `payments-week-44.csv`, `customers.csv`, `corrections.csv` (every row a person confirmed). Policy: credit and collections policy, version 4.0. Made by the `copperleaf-month-end` skill." | Anyone can tell exactly what this report was made from, and rerun it |
| ⚠️ Weak | "October receivables report." | The figures may be right, but nobody can tell which files or which policy they came from |
| ❌ Failed | No header, and the total open differs from your checked step 4 figures with no explanation | Nobody can tell whether the inputs, the rules or the script went wrong, so none of its figures can be trusted, however right they look |

**A test in `work/test-and-approval.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Fresh-thread test: ran the skill in a new thread. Total open, every band, the disputed total and the hold list match run 1 line by line (table below). Correction test: added one confirmed row; only that invoice, its band, the total open and the unallocated total changed, each by the same amount. Rosa read both tests and approved on 2 November." | Each test says what was run, what was compared, and what was found, and the approval comes after the evidence |
| ⚠️ Weak | "Tested in a new thread, works. Rosa approved." | No comparison is shown, so the approval rests on a claim |
| ❌ Failed | The correction run also changed a band it shouldn't have, and the file still says "approved" | A test that fails must stop the approval. Fix the setup, run both tests again, then ask |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me how I know that the script is right when I can't read its code. Then ask me what I would check first if November's report looked wrong. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-09.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 09 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 09.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 09.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Six gyms, one report

> Tomás makes the monthly report of Cumbre Viva, a chain of six gyms in Chile. Each gym puts a file with its members, visits and income on the shared drive on the 1st. The drive is new, and holds only this year's files.
>
> Claude runs a setup that Tomás has built: instructions, a skill, a script for the sums, and a corrections file for single mistakes in the data. Each run reads all of them, and makes one pack: the report, the slides and the cover.
>
> For August and September, the script's income agreed with totals counted by hand. In October, Tomás rewrote its part for Talca, a gym with two cash desks. The gyms' files have kept the same form.
>
> **Constraints**
>
> 1. Paula, the owner, reads the report on the 4th. It goes to the investors on the 5th.
> 2. In Osorno, card payments from the last two days of a month reach the file only on the evening of the 2nd.
> 3. The investors count only paying members. In every gym's file, people on a free week stand among the members, marked "free".
> 4. The instructions say that slide 2 shows visits beside last year's visits.

**1.** For October, the setup shows 9 percent more income in Talca than the bank does. The other five gyms agree with the bank. What should Tomás do first? *Choose one.*

- **A.** Compare Talca's October file with an older one
- **B.** Ask Talca to send its October file again
- **C.** Test the script on Talca's September file
- **D.** Use the bank's figure for Talca in this pack

**2.** The manager in Temuco writes: "14 of the members in your pack are only on a free week." All three pieces show the wrong number. How should Tomás correct it? *Choose one.*

- **A.** Ask Temuco for a new file, and rerun
- **B.** Write a rule in the instructions, and rerun
- **C.** Put the 14 in the corrections file, and rerun
- **D.** Correct the number in all three pieces

**3.** After the October pack, Tomás set the run to start by itself on the 1st at 10 p.m. In both packs since then, Osorno's income was too low. Which change is best? *Choose one.*

- **A.** Tell the run to stop if a file is missing
- **B.** Start the run on the morning of the 5th
- **C.** Start the run on the morning of the 3rd
- **D.** Add the missing income to the corrections

**4.** Slide 2 shows this year's visits, but not last year's. What should Tomás do? *Choose one.*

- **A.** Ask for the comparison in the request
- **B.** Put last year's files on the drive
- **C.** Type last year's figures into the slide
- **D.** Add a line on this to the instructions

#### Case 2: Hours into bills

> Dilini looks after the bills of Kandula Law Office in Kandy, Sri Lanka. Eight lawyers write their hours in a shared sheet. Beside each entry they type a kind, "work" or "travel", and a short note. Clients appear only as numbers.
>
> A setup in Claude turns the sheet into 40 bills. A script multiplies the hours by the rates, and a run note lists every bill that differs from the run before. The script was tested once, on five bills for office work with known totals. Before each run, Dilini compares every kind with its note.
>
> The October bills are finished, and none of them has travel. Ruwan, the partner, has compared all 40 with the clients' fee letters, and has signed them.
>
> **Constraints**
>
> 1. Travel costs half the normal rate, as the fee letters say.
> 2. No bill leaves the office unless Ruwan has signed that version of it.
> 3. From 1 November, new fee letters hold, with a third kind of hour, "court".
> 4. Each month's bills are made in the first week of the next month. Dilini is on leave from 10 December until the end of January.

**5.** A client complains about an August bill: three hours of driving to Colombo were billed at the full rate. Which check would most likely have found this? *Choose one.*

- **A.** Comparing the month's total with the month before
- **B.** Adding up the hours of each bill in a spreadsheet
- **C.** Reading the note beside each "work" entry in the sheet
- **D.** Testing the script on a travel bill with a known total

**6.** After the signing, two entries for client 17 and client 31 are corrected, and the setup runs again. The run note lists only these two bills. What must Ruwan read and sign now? *Choose one.*

- **A.** The run note with the two changes
- **B.** No bill, as the setup is the same
- **C.** The two bills that have changed
- **D.** All 40 bills of the new run

**7.** Nuwan will make the December bills alone, in January. Which test shows best that Nuwan can do it? *Choose one.*

- **A.** Nuwan makes November's bills, and Dilini checks them
- **B.** Nuwan makes the October bills again, and compares them
- **C.** Nuwan explains each step to Dilini in a meeting
- **D.** Nuwan writes a guide, and Dilini corrects it

#### Single questions

**8.** A coordinator's monthly report takes ten hours. Collecting the files takes one, and copying and adding figures takes six. Phoning about doubtful entries takes one, and reading and approving takes two. Which part should a first setup take over? *Choose one.*

- **A.** The reading and approving
- **B.** The collecting of files
- **C.** The copying and adding
- **D.** The calls about doubts

**9.** A team has built a setup for its monthly stock report. Until now, people made and checked the report by hand. Before anyone relies on it, which TWO tests show most? *Choose two.*

- **A.** Ask Claude to read the whole setup and list weak points
- **B.** Run it on last month, and compare with that report
- **C.** Run it on this month, and see if it ends without an error
- **D.** Run it in a new thread, and compare it with the first run

**10.** An assistant checks each run with a calculator. The assistant takes the closing balance from the run's own note, adds and subtracts, and gets the same result. Which extra check adds most? *Choose one.*

- **A.** Compare that balance with the bank's own statement
- **B.** Compare the result with the one from last month
- **C.** Ask a second AI to do the sum from the same note
- **D.** Do the same sum once more in a separate spreadsheet

**11.** A monthly run used a sales file from the 1st, although a newer one from the 3rd was in the folder. Nobody noticed for a week. Which line in the instructions helps most from now on? *Choose one.*

- **A.** "Use the sales file of the 3rd, and leave the one of the 1st out."
- **B.** "Read all the files in the folder carefully before you start work."
- **C.** "Use the sales file that agrees best with last month's figures."
- **D.** "Use the newest sales file, and give its name and date on top."

**12.** Only one volunteer knows how a food bank's monthly report is made, and that person leaves soon. Each month the volunteer also corrects the same wrong entries from memory. Which two things should be made first, so that the job goes on? *Choose two.*

- **A.** A folder with the best reports of past years
- **B.** A skill that holds the steps in order
- **C.** A note that asks Claude to remember the job
- **D.** A list of the entries to correct each month

**13.** A property office uses a Claude setup to turn an owner's bills into a yearly cost statement. A person has compared each figure with its bill. The owner wants to show the statement to a bank, for a loan. Nobody knows if the owner handed in every bill. Which line should stand on it? *Choose one.*

- **A.** "Made by a setup that has passed all of its tests this year."
- **B.** "Made from the bills we received. We can't say if any are missing."
- **C.** "All costs of the year, checked by our office against the bills."
- **D.** "Made with the help of AI. Please check the figures before use."

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** The files have the same form as before, but the script's part for Talca is new. September's total was counted by hand, so this test shows if the new part counts wrongly. (A) is right when the gym has changed its program or its file. Here the form is the same, and the script is what changed. (B) helps when a file arrived incomplete. That would more likely give too little income than too much. (D) makes this month's figure right, but the mistake stays in the script for November. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "How do we learn from each job?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-learn-from-each-job)

**2. B.** Every gym's file has such people, and the investors never count them (constraint 3). A rule in the instructions leaves them out for all six gyms, now and in each later month. (A) is right when the file itself is wrong. This file is right, and marks these people as "free". (C) is the place for a single mistake in one month's file. This comes back every month, in every gym. (D) works if no place is forgotten, but only for Temuco and only this month. *Domain 4: Workflow Design and Integration. Read:* [The run, "What the first run got wrong"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/the-run/#what-the-first-run-got-wrong)

**3. C.** Osorno's file is complete only on the evening of the 2nd (constraint 2). A run on the 3rd reads complete files, and Paula still has the report on the 4th. (A) is a good rule for a missing file. Osorno's file is there on the 1st, but it isn't complete. (B) gives complete files too, but Paula reads the report on the 4th. (D) repairs by hand each month what a later start solves for good. *Domain 4: Workflow Design and Integration. Read:* [What the setup did](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/what-the-setup-did/)

**4. B.** The instructions already ask for the comparison (constraint 4). But the drive holds only this year's files, so no run can find last year's visits. (A) is right for a wish that holds for one month only. It gives the run no figures either. (C) is quick today, and the same work comes back every month. (D) is right when the instructions don't mention the comparison. Here a second line would ask again for figures that the run can't reach. *Domain 5: Configuration and Knowledge Management. Read:* [One place for Northgate, "Where are the files?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/one-place-for-lakeshore/#3-where-are-the-files-where-they-already-are)

**5. D.** Dilini compares each kind with its note, so the entry was probably marked "travel". But the script was tested only on office work, so nobody has seen if it gives travel the half rate. (A) can show a big jump, but three hours among 40 bills don't stand out. (B) gives the same sum. The number of hours is right, and the rate is wrong. (C) is right when nobody checks the marks. Here Dilini does it before each run. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "How do you build an AI Worker for any profession?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-build-an-ai-worker-for-any-profession)

**6. C.** The other 38 are the versions that Ruwan has already signed. Constraint 2 asks for a new signature only where a bill is new. (A) shows what is different, but the clients receive the bills, not the note. (B) trusts the setup. The two new versions haven't been read by the person who answers for them. (D) is right when a change touches every bill. Here it repeats the reading of 38 signed bills. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Wednesday morning, "A new approval"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/wednesday-morning/#a-new-approval)

**7. A.** The November bills are the first with the new fee letters and the new kind of hour (constraint 3). Dilini is still there in the first week of December to check them. (B) is right when the method stays the same, as these answers are known. But October has the old rates and no "court" hours. (C) shows what Nuwan remembers. The gaps appear only when Nuwan does the work. (D) is worth having. It doesn't show that Nuwan can get the right bills with it. *Domain 4: Workflow Design and Integration. Read:* [What the setup did](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/what-the-setup-did/)

**8. C.** It is the longest part, it follows fixed rules, and its result can be compared with last month's report. People keep the calls and the approval. (A) would save two hours, but it is the part where a person answers for the report. (B) can follow later. Alone, it saves one hour out of ten. (D) needs a talk with people who know the entries, and it takes only one hour. *Domain 4: Workflow Design and Integration. Read:* [Two days of copying](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/two-days-of-copying/)

**9. B, D.** Last month's report was checked, so the first test has a known answer. A new thread knows only what is written in the setup, and nothing from the chat where it was built. So if both runs agree, the method is in the setup. (A) can bring useful ideas, but it is the maker's opinion of its own work. (C) shows that the setup runs. A wrong total also comes without an error. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "How do you build an AI Worker for any profession?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-build-an-ai-worker-for-any-profession)

**10. A.** The sum is right, but it starts from a number that the run wrote itself. The bank's statement is a source outside the run. (B) can raise a question, but the result may rightly change from month to month. (C) uses the same note, so a wrong balance would stay wrong. (D) repeats a step that is already proved. *Domain 2: Output Evaluation and Quality Control. Read:* [Wednesday morning, "The old habit"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/wednesday-morning/#the-old-habit)

**11. D.** It gives a rule that fits every month, and it makes the choice visible. A reader sees at once if an old file was used. (A) is clear for this month, but next month there are other files with other dates. (B) asks for care, and doesn't say which file is the right one. (C) sounds like a check, but it prefers old figures when sales have really changed. *Domain 5: Configuration and Knowledge Management. Read:* [What the setup did, "The firm's new rule and new habit"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/what-the-setup-did/#the-firms-new-rule-and-new-habit)

**12. B, D.** The steps and the corrections are what lives only in the volunteer's head. Written down in files that each run reads, they stay when the person goes. (A) shows what the result looks like, but not how it is made or which entries were corrected. (C) depends on what Claude writes down in its own words. It isn't a full list that anyone can check. *Domain 4: Workflow Design and Integration. Read:* [One place for Northgate, "Where does the method live?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/one-place-for-lakeshore/#2-where-does-the-method-live-in-a-skill)

**13. B.** The bank will rely on the statement. The line says what it was made from, and where the office's check ends. (A) speaks for the method. A good setup also gives too low a total when bills are missing. (C) is true about the check, but "all costs" promises something that nobody has tested. (D) is open about the tool, but the bank can't check the figures, and a person has done it already. The open point is the missing bills. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Friday's decision, "How far may it run alone?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/fridays-decision/#how-far-may-it-run-alone)

</details>

## Record your defence

This step ends milestone 1, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show the setup running; trace one figure in the report back to the invoices; explain one thing the setup may never do and how you made sure; and show one change you made to what Claude produced.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 09 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks, your notes and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `test-and-approval.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-09: month-end setup and October report` and click **Commit to main**.
3. This step ends milestone 1, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-1-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 1. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 1, the tag `milestone-1-done`, one screenshot with its defence video link. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/month-end/` with `instructions.md`, `corrections.csv`, `build_report.py`, the skill and `october-report.md`
- [ ] `work/test-and-approval.md`, with the test by results, the correction rerun and Rosa's approval
- [ ] Optional: `work/chatgpt-october-report.md`
- [ ] **Checked:** the report's roll-forward tied to your checked step 03 and 04 totals, its bands compared with your checked figures, the hold list checked at its edges against policy 4.1, and the correction rerun checked by subtraction
- [ ] `NOTES.md`: your answers to the [four questions](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/final-assessment-four-questions/) and the discussion questions
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-1-done` and pushed

## References

- [Case 4: Nisha's Month-End](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/overview/)
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (Anthropic)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4 and 8

---

[← Step 08: A Worker the Whole Team Shares](../step-08-shared-worker/) · [Roadmap](../README.md#roadmap) · [Step 10: The Big Picture: From Chatbot to AI Worker →](../step-10-the-big-picture/)
