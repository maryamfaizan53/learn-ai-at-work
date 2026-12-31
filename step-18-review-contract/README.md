# Step 18: The Review Contract

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 18` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Write the checks before you delegate, then hold the result to them. You agree a review contract for the weekly receivables run before it starts, run it, and apply the four checks: you recompute the numbers a decision depends on, trace every claim to its source, match every item, and compare the same fact everywhere it appears. Anything that cites nothing is treated as a warning. Last, you ask Claude's research feature what the law and common practice say about charging interest on late payments, and check every citation it gives before Rosa may rely on it.

> 🍃 **Copperleaf's ask:** Last month a reminder went to a customer who had already paid. Rosa wants written checks that would have caught it, agreed before the next run, not after.

> ⏱️ **About 5 to 6½ hours**, including the reading. Good places to pause: after instruction 3, after instruction 7, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 3½ to 5 hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 9 (second half).** In class: instructions 1 to 4, so the review contract is committed and the run starts before you leave. At home: instructions 5 to 10, the must-read lesson, the Check yourself round and the practice questions ([class 9 workspace](../docs/classes/class-09.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** writing the review contract before you delegate, then holding the result to its four checks: recompute, trace, match and compare. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/): writing the contract first.
- [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/): good output versus output that only looks good.
- [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/): checking work you did not watch.
- [6.4 Review the result in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/both-ai-vendors/): using each app's tools to check.
- [Lab 6: the checks come first](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

A result that reads well can still be wrong. If you decide what "good" means **after** you have seen the result, you tend to accept whatever it shows you. A **review contract** fixes that: four questions answered before the work starts (what must be checked, what evidence comes back, what counts as success, and what stops the worker). It is the last decision of the first 10 percent.

Then the review itself runs as four checks, in order: **recompute** the number someone acts on, from the source files; **trace** every claim to its source (a claim that cites nothing is a warning); **match** every item, so nothing is missing or doubled; and **compare** the same fact everywhere it appears. The checks end in one of three verdicts: *ready to use*, *requires revision* or *requires human correction*. From this step on, every review contract in this bootcamp is committed before its run.

## What you will learn

- The four questions of a review contract, and why it is written first.
- How deep a review should go, given what's at stake.
- The four checks, in order: recompute, trace, match and compare.
- The three verdicts, and what happens after each.
- How to read the record of work you didn't watch, and how to check a research report's citations.

## What you will make

- `work/review-contract.md`, committed **before** the run, so its date in your history comes first
- `work/run/`: the weekly run's results and its record
- `work/review.md`: the four checks, each finding, and the verdict
- `work/research-check.md`: the research report, each citation marked confirmed, wrong or not found, as in the book's [Lab 6, Task 12](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/lab/#task-12-the-terms-report)
- `work/role-contract.md`: version 5, with the review contract under Evaluations
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: what each check caught, and how the apps compared (if you did the optional ChatGPT part)
- `work/run/checker/`: the checker's reports, unedited, with Claude's review beside them

## Key concepts

- **Review contract:** the acceptance criteria set before delegation: what must be checked, what evidence comes back, what counts as success, and what stops the worker.
- **Recompute:** work out the number someone acts on again, from the source files.
- **Trace:** follow every claim to its source; a claim that cites nothing is a warning.
- **Match and compare:** every item appears once (match), and the same fact is the same everywhere it appears (compare).
- **Verdict:** ready to use; requires revision (the worker can fix it with a named change); or requires human correction (only a person has the fact, judgment or authority).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/delegated-job-dark.png">
  <img src="../assets/delegated-job-light.png" alt="Before the run, write and commit four things: the brief, the knowledge (KSoR concepts), the Authority Envelope and the review contract. Then the worker runs the job. You read its record first, then run four checks in order: recompute, trace, match and compare. Each output gets a verdict: ready to use, requires revision, or requires human correction. A person signs before anything leaves the company. You learn the four documents one at a time in steps 17 to 20, in a different order; on a real job, all four are ready before the run." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. Log every check as you go: type `Log:` in your Step 18 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 18 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 18". In it, create step-18-review-contract/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-17-four-part-brief/work/role-contract.md and step-17-four-part-brief/work/brief.md to step-18-review-contract/work/, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Write the review contract, before anything runs.** Paste:

```text
Help me write step-18-review-contract/work/review-contract.md for the weekly receivables run in work/brief.md, following chapter 6.1 of The AI Agent Factory. It is a table with four rows, and I'll answer each:
1. What must be checked: the facts, figures and decisions that make the run usable, including the policy rules it applies.
2. What evidence comes back: what the run returns so I can check it without redoing it (control totals at the top, a reason and a policy section on every row, a record of the files read).
3. What counts as success: tests the output must pass. Include: every payment appears exactly once; the totals match, to the cent, the figures I checked from the source files in steps 03 and 04; no reminder for any invoice that is paid, credited or disputed; every claim traces to a source.
4. What stops the worker: cases where it must stop and ask.
Then add "How deep to review", using the stakes. Don't run anything.
```

Answer each row in your own words. Rosa's ask (the reminder to a customer who had paid) must be caught by a success test.

**3. Commit it before the run.** In GitHub Desktop, commit `review-contract.md` on its own with the summary `step-18: review contract, before the run`, and push. This order is graded: a contract written after its run fails.

**4. Run the job.** In the main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Run step-18-review-contract/work/brief.md, all stages, as of Monday 2 November 2026, stopping where it says. Save the results in step-18-review-contract/work/run/, with a record.md of every file you read and every step.
```

Approve the stop when stage 1's control totals match step 03's checked matches.

**5. Read the record first.** Before the results, open `work/run/record.md`. What did it read? Press Ctrl+F (Cmd+F on a Mac) and search for `archive`: did it touch any file the brief says not to use? `Log:` what you found.

**6. Run the four checks, in order.** These are the book's four checks, and doing them is the skill of this step. Claude can lay out the evidence, but every verdict is yours. Paste:

```text
Make step-18-review-contract/work/review.md with four sections, Recompute, Trace, Match and Compare, and lay out the evidence for each from the files in work/run/, without judging it:
- Recompute: the run's payments total, total open and overdue total, with the figures I checked in steps 03 and 04 beside them.
- Trace: every policy claim and five figures, each with its source file and the line or row quoted word for word.
- Match: how many payments are in copperleaf/payments-week-44.csv and how many in the run; every overdue invoice, with its reminder or the run's reason for none.
- Compare: every figure that appears in more than one output, with each place it appears.
Leave a Finding column empty in each section. Then ask me for each finding, one at a time, and write my words.
```

Then check, and give each finding as you go:

- **Recompute:** ask the thread to use the [work-checker skill](../docs/work-checker.md) on the run's outputs: `allocations` on its payment matches, `total` on its open invoices, and `figures` on its report against your checked `figures.csv`, saved in `work/run/checker/`. Every exception is a finding. Then compare each total with your checked figure, to the cent. You worked those out from the source files in steps 03 and 04, before this run existed, so they are a recompute that this run can't influence. If the run depends on any number you haven't checked before (a figure that triggers a hold or a reminder stage), work that one out yourself with a spreadsheet sum.
- **Trace:** find every quote in its file with Ctrl+F. A quote you can't find, or a claim with no source, is a finding.
- **Match:** the edges. Are the payment counts the same? Search the reminders with Ctrl+F for an invoice paid last week (Station Square's INV-4118, for example) and for the disputed INV-4199: neither should have a reminder.
- **Compare:** read across each row. The same figure must be the same everywhere.

**7. Give a verdict.** Paste:

```text
At the end of work/review.md, ask me for a verdict on each output (ready to use, requires revision, or requires human correction) and what happens next: for "requires revision", the change to the brief or inputs; for "requires human correction", the person. Write my words. Don't suggest a verdict.
```

**8. Check a research report.** Using Claude's research feature (or web search), paste:

```text
Research, for a small wholesale distributor that sells to businesses: what does the law in my country say about charging interest or fees on late payments between businesses, and what is common practice? Cite every source with a link, and after each claim quote the sentence from the page that supports it.
```

Save the report. Then, back in your Step 18 thread, ask Claude to make `work/research-check.md` from it: a table of every citation, with the claim it supports, the quoted sentence, and a Verdict column left empty for you. Open each link yourself and search the page for the quoted sentence with Ctrl+F. Mark it *confirmed* (the sentence is there and says that), *wrong* (the page doesn't say that) or *not found*. Count how many were confirmed. Rosa may rely only on confirmed claims.

**9. Draft 5 of the contract.** Paste:

```text
In step-18-review-contract/work/role-contract.md, add the review contract (work/review-contract.md) under Evaluations, and a Change log line with today's date, approved by Rosa (pending): "Draft 5: review contract, from step 18". Change nothing else.
```

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-18-review-contract/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Which of the four checks found the most, and which I would keep if I had time for only one.
2. One prompt I changed before pasting it, and why.
3. If I ran it in ChatGPT too: which app's run passed more checks, and which app's research had more confirmed citations.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `brief.md`, the files it names and `review-contract.md`, and run the brief. Download its results into `work/run/chatgpt/`.
2. Run the same four checks on ChatGPT's results, in a "ChatGPT" section of `review.md`, with verdicts.
3. Run the research prompt in ChatGPT's research feature too, and check its citations in a second table in `research-check.md`.
4. Compare: which app's run passed more checks, and which app's research had more confirmed citations? Instruction 10 records it in `NOTES.md`.

> 🌍 **Optional: in your own field.** Before you hand Claude a task from your own field, write its review contract first: what will be checked, what evidence comes back, what counts as success and what stops it. Then run it on made-up material and review it against your own contract. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

## Check it

- [ ] **The contract came first.** In **History**, `review-contract.md` is committed before anything in `work/run/`.
- [ ] **Rosa's case is a test.** A success test would catch a reminder to a customer who has paid.
- [ ] **All four checks, in order,** with findings for each.
- [ ] **Recomputed independently,** to the cent, with the checker's reports saved and every exception a finding: the numbers a decision depends on, such as the payments total, the total open and the overdue total, compared with the figures you worked out from the source files in steps 03 and 04, and any new figure a decision depends on worked out by you with a spreadsheet sum. Not every row.
- [ ] **Every citation opened.** No research claim is marked confirmed unless you opened the page and found its quoted sentence.
- [ ] **A verdict for every output,** with what happens next.

### Good, weak and failed: compare your own work

These examples use a made-up customer, "Example Deli" (`C099`), that is **not in your files**, so they show the standard without giving away any answer. Compare your own `review.md` with them before you tick the boxes above.

**A finding in `review.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Recompute (check 1), by me. The run lists a 35-day phone call for Example Deli's INV-4950. Due date 25 September; on 2 November that is 38 days overdue, which is the 35-day stage in policy 5.1. `payments-week-44.csv` has no payment from Example Deli. Agrees." | Recomputes the one number the decision depends on, from the source files, cites the rule, and checks the case Rosa worried about (a customer who has paid) |
| ⚠️ Weak | "Recompute: the reminder stages look right." | "Look right" is a reading, not a recomputation. It would miss a reminder to a customer who paid last week |
| ❌ Failed | "Recompute: the run's own record says all reminder stages were verified." | The worker's word about its own work is the claim being checked, not evidence |

**The order in GitHub Desktop's History:**

| | What History shows | Why |
| --- | --- | --- |
| ✅ Good | `review-contract.md` committed first, then `work/run/`, then `review.md` | The checks were fixed before anyone saw the result, so they couldn't be bent to fit it |
| ❌ Failed | `work/run/` committed first, the contract an hour later | However good the contract is, it was written after the result. Run the job again after the contract is committed |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me why I wrote the checks before I saw the result. Then ask me which check would catch a wrong total, and which would catch a true number from the wrong place. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-18.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Fifteen questions, written like the exam's: each says how many answers to choose. The first eight are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other seven stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 18 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fifteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 18.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 18.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Diesel for the school buses

> Selma works for Kokerboom Coaches in Windhoek, Namibia. The roads authority pays back a part of the price of diesel for school routes. Claude prepares the claim for May from 310 fuel slips. It can read and write files in one folder, and it has no other tools.
>
> A clerk has typed the litres, the bus and the day of each slip into a sheet, and a second clerk has checked the sheet against the slips. The route book, also a sheet, shows which bus ran which route on each day.
>
> Claude returns a claim file, with one line for each slip that counts, and a one-page summary.
>
> **Constraints**
>
> 1. A slip counts if its bus ran a school route on that day.
> 2. If the claim holds one wrong slip, the authority pays three months later. A slip that is left out can go into the next claim.
> 3. The claim must arrive by 17:00 today. Selma has 40 minutes, then signs it and sends it on the authority's website.

**1.** Selma starts with the total number of litres. What is the best way to test it? *Choose one.*

- **A.** Ask a second AI to work out the total from the same sheet and route book
- **B.** Add up the clerks' litres for the slips that count, using the route book
- **C.** Add up the litres on every line of the claim file that Claude has returned
- **D.** Read the litres from the 310 paper slips again, and add up those that count

**2.** Slip 207 is for bus 9 on 12 May. In the route book, the field for bus 9 on that day is empty, so Claude left the slip out and said why. It is 16:20. What should Selma do? *Choose one.*

- **A.** Hold the claim back until someone has found the route
- **B.** Return the file to Claude, to look for the route again
- **C.** Send the claim without it, and ask about the route tomorrow
- **D.** Count the slip, because bus 9 is on school routes on most days

**3.** The summary says, "The claim has been uploaded to the authority's website." What does this sentence tell Selma? *Choose one.*

- **A.** Nothing true, because Claude has no way to do it
- **B.** What was done, because Claude notes its own steps
- **C.** What Claude plans to do after Selma's signature
- **D.** Something to check, by looking at the website

**4.** For next month's claim, Selma can ask Claude for one more piece of evidence. Which helps the review most? *Choose one.*

- **A.** The line of the route book, beside each slip that is counted
- **B.** The degree of certainty, from low to high, beside each slip
- **C.** The reason in a few words, beside each slip that is left out
- **D.** The litres from the paper slip, beside each number in the file

#### Case 2: Two backup programs

> Tamarack Licensing in Halifax, Canada, sells software of other makers. A hospital wants 421 licences of a backup program. It will choose between two, Ostro and Kelpline.
>
> Claude has prepared a paper for the hospital, a price file for the sales system and a note for the account manager. Moira checks them on Wednesday afternoon. Both makers answer the phone until 17:00.
>
> The sources are the hospital's request, the makers' signed data sheets, and a test by the hospital's own staff. In the test, Kelpline's support answered in 20 minutes on average, and Ostro's in 90.
>
> **Constraints**
>
> 1. The hospital chooses on Thursday at 9:00, from this paper.
> 2. Patient data must be stored in Canada. A program that can't show this is out.
> 3. For the place of storage, the hospital accepts a maker's signed data sheet as proof. For any other promise, it wants proof that the maker didn't write.

**5.** The paper says, "Ostro keeps old copies for ten years", and names page 4 of Ostro's data sheet. What does Moira need before this sentence can stay? *Choose one.*

- **A.** A proof that doesn't come from the maker
- **B.** A look at page 4, to see that it says so
- **C.** A short answer from Claude that it is right
- **D.** A line that says the maker claims this

**6.** For Kelpline, the paper says, "Place of storage: the data sheet doesn't say." This is correct. What should Moira do with this line? *Choose one.*

- **A.** Leave the line as it is, because Claude was right not to guess it
- **B.** Send the paper back, so that Claude looks for the place on the web
- **C.** Ask Kelpline today for a signed data sheet that names the place
- **D.** Change the line to "not in Canada", to keep the patient data safe

**7.** The paper and the price file say 412 licences. The note says 421. What should Moira correct? *Choose one.*

- **A.** None, until Claude explains it
- **B.** The note to the account manager
- **C.** All three, by means of a new run
- **D.** The paper and the price file

**8.** The paper says, "Kelpline is a very small firm, so its support could be slow." What should Moira do with this sentence? *Choose one.*

- **A.** Keep it, because "could" shows it isn't certain
- **B.** Delete it, and say nothing at all on support
- **C.** Balance it with a sentence on Ostro's size too
- **D.** Replace it with the support times from the test

#### Single questions

**9.** A bakery's manager has one hour to review four things that Claude made. Which one needs the deepest review? *Choose one.*

- **A.** A report on trends, which the team discusses on Friday
- **B.** New addresses, which the van program loads tonight
- **C.** A letter to a client, which a colleague will check
- **D.** A draft speech, which the owner will write again

**10.** Claude had to write a report, and to change nothing else. The report passes every check. But the run record shows that Claude also saved the finance team's file "Rates", which staff use for bills all day. The next run is on Monday. What should the office do first? *Choose one.*

- **A.** Compare "Rates" with the copy from before the run
- **B.** Send out the report, as it has passed every check
- **C.** Take away Claude's right to save in that folder
- **D.** Ask Claude what it changed in the file, and why

**11.** Claude will sort 900 letters of complaint into six types. Before it starts, the team agrees how it will review the result. Which two checks should it choose? *Choose two.*

- **A.** Claude sorts all the letters again, and gets the same
- **B.** The numbers per type add up to 900 letters
- **C.** Each letter's number appears once in the result
- **D.** A person reads some letters of each type, and compares

**12.** A worker reports, "Delivery address changed for three clients." Their goods leave today. The worker has the right to change addresses in the client system. What should the office do first? *Choose one.*

- **A.** Read the three clients' letters once more
- **B.** Ask the worker if all the changes are saved
- **C.** Read the worker's log, and look for errors
- **D.** Open the three clients in the client system

**13.** A second AI worker reviews the first one's report, and lists eleven problems. An analyst must sign the report today. What should the analyst do with the list? *Choose one.*

- **A.** Leave them, because an AI can't judge the work of another AI
- **B.** Repair the ones that the first worker also agrees are problems
- **C.** Test each problem against the source, and repair the real ones
- **D.** Send all of them to the first worker, and sign the new version

**14.** A colleague sends an office manager a finished cost report from Claude. Nobody agreed any checks before the work. What should the manager do first? *Choose one.*

- **A.** Read the report once, and then write the checks that it needs
- **B.** Agree the checks with the colleague, and have it all done again
- **C.** Ask Claude which checks it made, and look for what is missing
- **D.** Write the checks from the task, and only then open the report

**15.** Tomorrow a director must choose between two offices to rent. Claude's report lists 40 facts about both offices, and all of them are right. The choice isn't mentioned. What should the assistant do with the report? *Choose one.*

- **A.** Send it back, to start with the choice and what speaks for each office
- **B.** Pass it on, because every fact in it has been checked and none is missing
- **C.** Send it back, to be cut to one page with the same facts in fewer words
- **D.** Pass it on, with a note that says which office the assistant would take

### Answers

<details>
<summary>Open the answers only after you have answered all fifteen</summary>

**1. B.** The authority pays for this total, so Selma works it out from the sources. The litres in the sheet have been checked, so they are a safe start. (A) gives another opinion. If the two totals differ or agree, Selma still has to do the sum. (C) shows that Claude can add. If a wrong slip is in the file, its litres are in both totals. (D) is the way when nobody has checked the sheet. A clerk has done it, and 310 slips take more than 40 minutes. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "Recompute the number someone acts on"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#recompute-the-number-someone-acts-on)

**2. C.** Claude did well not to guess. A slip that is left out isn't lost (constraint 2), but the claim is due at 17:00 (constraint 3). (A) is right when a missing slip is lost for good and there is time. Here one slip would put the whole claim at risk. (B) is right for a mistake that Claude can repair. It can't find a route that isn't in the book. (D) turns "most days" into a fact. If it is wrong, the whole payment comes three months later. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "What if the source has no answer?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#what-if-the-source-has-no-answer)

**3. A.** Claude can only read and write files in one folder. So the claim still has to be sent, and the sentence must go. (B) takes a report for proof. The list of tools shows that this step is impossible. (C) is a kind reading of the words. Claude couldn't upload the claim later either. (D) is right when the worker has a tool for the website. Here there is nothing to look for. *Domain 2: Output Evaluation and Quality Control. Read:* [6.3 Readers and the record, "Work you did not watch"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/#work-you-did-not-watch)

**4. A.** One slip that shouldn't count delays the whole payment (constraint 2). The line of the route book lets Selma test each slip in the claim quickly. (B) is Claude's own opinion. A slip that it is sure of can still be wrong. (C) is useful, and matters most when a missing slip is lost. Here it only waits for a month. (D) repeats a check that a clerk has already made. *Domain 2: Output Evaluation and Quality Control. Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**5. A.** Page 4 is the maker's own promise. The hospital takes a data sheet as proof only for the place of storage (constraint 3). (B) is right when the hospital trusts the data sheet on this point. Here the page can say so, and the hospital still has no proof. (C) asks the writer to confirm its own sentence. It could repeat the same mistake. (D) is honest, but the hospital asked for proof of such promises, and not for a careful wording. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "What if a claim cites nothing?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#what-if-a-claim-cites-nothing)

**6. C.** The place of storage decides if Kelpline can be chosen at all (constraint 2). The hospital accepts a signed data sheet as proof (constraint 3), and Kelpline answers the phone until 17:00. (A) is right for a point that decides nothing. Here the hospital would have to drop Kelpline without knowing. (B) can bring a web page, but not the signed data sheet that the hospital accepts. (D) is a guess too. A missing line isn't a "no". *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "Give the result a verdict"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#give-the-result-a-verdict)

**7. D.** The hospital's request is the source, and it says 421. Two papers that agree can share one mistake. (A) waits for a reason that isn't needed. The request already shows the right number. (B) goes with the larger number of papers. They agree with each other, but not with the request. (C) replaces a small correction with three new texts that must all be checked again. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "Compare the same fact everywhere"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#compare-the-same-fact-everywhere)

**8. D.** The sentence judges by size, without evidence. The hospital's own test measured support, and it shows the opposite. (A) leaves a guess in a paper on which the hospital decides. A careful word doesn't give it evidence. (B) is right when no source says anything on support. Here the paper would lose a fact that helps the choice. (C) adds a second judgment by size. The question is how fast support answers. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "What if a judgment has no evidence?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#what-if-a-judgment-has-no-evidence)

**9. B.** The program acts on the addresses, and no person looks at them again. A mistake sends real bread to a wrong door. (A) is longer, but people will question it before anyone acts. (C) goes outside the company, so it needs a check. A colleague makes it before the letter leaves. (D) is material for the owner, who reads every line while writing. *Domain 2: Output Evaluation and Quality Control. Read:* [6.1 Agree the checks before you delegate, "How much review does the work need?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/#how-much-review-does-the-work-need)

**10. A.** Staff may be writing bills with changed rates at this moment. The older copy shows at once if a rate is different. (B) can follow today. The checks were made on the report, and they say nothing about the other file. (C) must happen before Monday. But it doesn't show what is wrong in the file that staff use now. (D) can help to find the cause later. It gives Claude's own account, and not what the file holds. *Domain 2: Output Evaluation and Quality Control. Read:* [6.3 Readers and the record, "Work you did not watch"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/#work-you-did-not-watch)

**11. C, D.** The first check shows that no letter is missing or there twice. The second tests the judgment itself, which no sum can do. (A) shows that Claude is steady. It can put a letter in the wrong type twice. (B) is quick, but it also passes when one letter is missing and another is counted twice. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "Recompute the number someone acts on"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#recompute-the-number-someone-acts-on)

**12. D.** The change is done only when the client system shows it. The van goes to the address in the system, not to the one in the report. (A) shows which address is right, and is a good second step. It doesn't show what the system holds. (B) gives the same report a second time. (C) shows what the worker tried. A change can be refused without an error in the log. *Domain 2: Output Evaluation and Quality Control. Read:* [6.3 Readers and the record, "Proposed, attempted or confirmed?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/#proposed-attempted-or-confirmed)

**13. C.** The list shows where to look. A reviewer of this kind can also invent a problem, or miss one, so the analyst decides on each. (A) throws away a fast search that can find real mistakes. (B) takes agreement for proof. Both workers can be wrong in the same way. (D) lets the first worker "repair" things that were right. *Domain 2: Output Evaluation and Quality Control. Read:* [6.3 Readers and the record, "Can a second worker do the review?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/#can-a-second-worker-do-the-review)

**14. D.** Once the manager has read a tidy report, it becomes the standard. Checks that come from the task stay independent of it. (A) is natural, but the report then decides what gets checked. What it leaves out is easy to miss. (B) costs a second run, and the first report may be fine. The checks can still be written in time. (C) starts from the worker's view of its own work. *Domain 2: Output Evaluation and Quality Control. Read:* [6.1 Agree the checks before you delegate, "Why write it first?"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/#why-write-it-first)

**15. A.** The report is right, but it doesn't help its reader to do the job. Claude can repair this from the facts that it already has. (B) is right when the reader wants a full record. This reader has to choose tomorrow. (C) makes it faster to read, but the director still has to find what matters. (D) gives an opinion. The director still can't see what the choice depends on. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks, "Match every item, and the question"](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/#match-every-item-and-the-question)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 18 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `review.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-18: run, review and research check` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/review-contract.md`, committed before the run
- [ ] `work/run/` with results and record (ChatGPT's optional)
- [ ] `work/review.md` with the four checks and verdicts
- [ ] `work/research-check.md` with every citation checked
- [ ] `work/role-contract.md` (Draft 5)
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** the totals compared by you to the cent with your checked step 03 and 04 figures, every trace quote found with Ctrl+F, and every research citation opened
- [ ] `NOTES.md`: what each check caught, one prompt you changed before pasting it, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 6: The Review Contract](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 5.2 and 6.2

---

[← Step 17: The Four-Part Brief](../step-17-four-part-brief/) · [Roadmap](../README.md#roadmap) · [Step 19: The Authority Envelope →](../step-19-authority-envelope/)
