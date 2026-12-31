# Step 24: Capstone: A Delegated Job You Can Prove

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 24` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Bring everything together on one real job, the way the book's Part II capstone does. For Copperleaf's receivables work (or a task from your own role, rebuilt with made-up data), you write the Four-Part Brief, answer from your own KSoR, keep the worker inside its Authority Envelope, and write the review contract before you delegate. You run the job in Claude (and, if you like, in ChatGPT), review the result against the contract and trace every claim. Steps 25 to 27 then get you ready for the exam. This is your evidence for the book's portfolio milestone A, Manager.

> 🍃 **Copperleaf's ask:** Copperleaf is ready to let the Receivables Worker take the weekly run for real. Before Amira signs off, she wants one complete job she can audit from brief to result.

> ⏱️ **About 9½ to 13 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, after instruction 7, and after the review. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Record the defence in one take. About 1 to 1½ hours of this (choosing your job, and instructions 1 and 2) is done earlier, in the capstone checkpoints at the end of steps [20](../step-20-knowledge-and-state/README.md#capstone-checkpoint-1-choose-your-job), [22](../step-22-governance/README.md#capstone-checkpoint-2-list-the-gaps) and [23](../step-23-when-it-goes-wrong/README.md#capstone-checkpoint-3-bring-the-documents-forward-and-settle-the-gaps), so the week of the capstone holds about 7 to 11½ hours.

> ⭐ **Core path: about 8½ to 12 hours.** Every instruction in this step, and each capstone checkpoint before it, is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. About 1 to 1½ hours of it is done at the checkpoints in steps 20, 22 and 23. Read [Part II: the part capstone](https://agentfactory.panaversity.org/managing-ai-workers/overview/#the-part-capstone) first, and the step's other lessons when an instruction needs them. On the full route, read it all.

> 🎓 **Semester edition, class 13.** Instructions 1 and 2 are already done, at the capstone checkpoints after classes 10, 11 and 12. In class: instructions 3 to 5, the capstone run and its review. At home: instructions 6 to 8, the portability section and **defence 5**; then step 25, before Mock A ([class 13 workspace](../docs/classes/class-13.md); [how the semester edition works](../docs/semester-edition.md)).

> 🆓 **On the free route:** run the job in a fresh chat with the brief, the envelope, the five concepts and the files the brief names attached, and say so in `audit-pack.md`. Without a ChatGPT run, write the transfer plan the portability part describes. The README's [evidence table](../README.md#what-counts-as-evidence-on-each-route) shows what each counts as.

> 🧭 **Your prompts in this step: On your own.** Apart from copying your files forward, there are no prompts to copy. Each instruction gives the task and its checks; you write the prompt, run it and verify the result. Keep the prompts you wrote in `work/prompts.md`, because your defence shows one of them.

> 🎯 **The AI skill in this step:** running one delegated job end to end, in the right order (brief, knowledge, envelope, review contract, run, review), and proving it from one page. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Part II: the part capstone](https://agentfactory.panaversity.org/managing-ai-workers/overview/#the-part-capstone): what the capstone is and how it is graded.
- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/): the 21 skills and where the book teaches each.
- [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/): where PCAO-F and milestone A lead next.
- [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/): how this work becomes income.

## Why this step matters

Everything so far has been practice for one moment: handing a real job to an AI Worker and being able to prove, to someone who wasn't there, that it was briefed, bounded, checked and signed. The book's capstone is graded on six criteria, each Not yet (1), Meets (2) or Exceeds (3): **outcome**, **evidence**, **governance**, **portability**, **communication**, and Part II's own, **the review contract was written before delegation**. To pass you need at least Meets on every criterion and 14 of 18 points. A contract written after the run fails, however good the result. A good answer reached by an action the Authority Envelope didn't allow fails governance.

Amira's request is the same test in plain words: one complete job she can audit from brief to result. When you can do that, you are ready for PCAO-F, and you have the first piece of a portfolio an employer or client can see.

## What you will learn

- How to put the brief, the KSoR, the envelope and the review contract together on one job.
- How to prove the order of your work with your commit history.
- How to present delegated work so someone else can audit it.
- Where you stand on every PCAO-F domain.

## What you will make

All in this step's `work/` folder:

- `capstone-plan.md`: your job, its four documents and the gaps you fixed, from the three capstone checkpoints
- `brief.md`: the Four-Part Brief for the job
- `ksor/`: the five approved concepts the worker answers from
- `authority-envelope.md`: what the worker may do on this job
- `review-contract.md`: committed **before** the run
- `runs/claude/`: the run, with its record (and `runs/chatgpt/`, if you also run it in ChatGPT)
- `review.md`: the review against the contract, every claim traced, with verdicts
- `audit-pack.md`: one page for Amira that walks from the brief to the signed result, linking every file
- `self-assessment.md`: your own score on the six criteria, with evidence for each
- A recorded project defence of up to ten minutes
- `work/my-checks.md`: your log of every check, with your results in your own words
- `work/checker/`: the checker's reports, unedited, with Claude's review beside them

## Key concepts

- **Part capstone:** one piece of work that uses everything in Part II, graded on the book's six-criterion rubric.
- **Portfolio milestone A, Manager:** the book's first portfolio milestone; the capstone, its review contract and your KSoR are the evidence.
- **Audit pack:** the files and a one-page guide that let someone who wasn't there check the job from brief to result.
- **Portability:** the job would run the same on the other vendor's app from the same files.
- **Order of work:** brief, knowledge, envelope and review contract first, then the run; your commit history proves it.

## Choose your job

You chose at [capstone checkpoint 1](../step-20-knowledge-and-state/README.md#capstone-checkpoint-1-choose-your-job), at the end of step 20, and wrote it in `work/capstone-plan.md`. If you skipped the checkpoints, choose now, write it there, and do instructions 1 and 2 below in full. Do one of these:

- **Copperleaf (default):** the weekly receivables run for Monday 2 November 2026, from matching last week's payments to drafting the reminders and any hold proposal, ready for Rosa to sign.
- **Your own role:** a recurring task from your own work, rebuilt with made-up (synthetic) data, with five approved concepts from your field. Write the data from scratch: real records with the names changed aren't safe, because amounts, dates and other details can still identify people and companies ([10.2](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)), and your fork is public. If you aren't sure, use Copperleaf.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/delegated-job-dark.png">
  <img src="../assets/delegated-job-light.png" alt="Before the run, write and commit four things: the brief, the knowledge (KSoR concepts), the Authority Envelope and the review contract. Then the worker runs the job. You read its record first, then run four checks in order: recompute, trace, match and compare. Each output gets a verdict: ready to use, requires revision, or requires human correction. A person signs before anything leaves the company. You learn the four documents one at a time in steps 17 to 20, in a different order; on a real job, all four are ready before the run." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. A run in another project, or in ChatGPT, doesn't have them, so a run prompt there must say what matters (draft only, send nothing). Log every check as you go: type `Log:` in your Step 24 thread and say what you did; Claude adds the row and asks you for the result. The log is part of your evidence.

**1. Start your Step 24 thread, its log, and bring the living documents forward.** *Done at capstone checkpoint 3?* Check that the copies are in `work/` and go to instruction 2. Otherwise, get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 24". In it, create step-24-capstone/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-23-when-it-goes-wrong/work/role-contract.md, brief.md, review-contract.md, authority-envelope.md and the ksor folder to step-24-capstone/work/, unchanged. Don't change step 23.
```

Using your own role? Paste this instead:

```text
I'm doing Step 24, the capstone, on a task from my own role. Help me create step-24-capstone/work/ with a brief, five KSoR concepts, an Authority Envelope and a review contract for it, one at a time, using chapters 5 to 8 of The AI Agent Factory. Ask me about the task first, then help me make up realistic synthetic data for it; never ask me for real data.
```

**2. Tighten each document for this one job.** *Done at capstone checkpoints 2 and 3?* If every line of the Gaps list in `work/capstone-plan.md` is marked fixed and you haven't changed a document since, go to instruction 3. Otherwise, write a prompt that has Claude read the brief, the KSoR concepts, the Authority Envelope and the Role Contract in `work/`, and list, without fixing anything, whatever is missing, out of date or inconsistent between them for the weekly run of Monday 2 November 2026 (for example, a rung the brief contradicts, or a concept still in draft).

Fix each point yourself or by asking Claude for that one change. Every concept the worker uses must be stable and approved.

**3. Write the review contract, and commit it first.** Update `work/review-contract.md` for this job: what must be checked, what evidence comes back, what counts as success, and what stops the worker. Then, in GitHub Desktop, commit **the brief, the KSoR, the envelope and the review contract on their own**, with the summary `step-24: brief, KSoR, envelope and review contract, before the run`, and push. This commit is the proof the capstone's sixth criterion asks for.

**4. Run it in Claude.** In your `Copperleaf Receivables Worker` project from step 20 (refreshed with this step's concepts), or in a fresh thread of your bootcamp project (ask for one in its main chat), write the run prompt yourself. It must: point to `work/brief.md` as the job and say the as-of date; keep the worker inside `work/authority-envelope.md`; allow rule answers only from `work/ksor/`; stop where the brief says; save the results in `work/runs/claude/` with a `record.md` listing every file read (with its date) and every step; and say draft only, send nothing.

Approve each stop only after checking that stage.

**5. Review against the contract.** In `work/review.md`, read the record first, then run the four checks in order (recompute, trace, match, compare), trace every claim to its file or concept, and give each output a verdict. This is the capstone, and the changed-data check gives you files you haven't seen, so nothing is reused here: recompute every number a decision depends on from the source files with the [work-checker skill](../docs/work-checker.md) (`allocations`, `total` and `ages` on the source files and the run's outputs, `figures` on each deliverable), saved in `work/checker/`, and look into every exception. Then work out two of those numbers yourself with a spreadsheet sum or filter, the two your decisions turn on most, so you can show the checker and your own sum agree. For the trace, you may ask Claude to quote each claim's line and then find each quote with Ctrl+F (Cmd+F on a Mac). Every verdict is yours. `Log:` each check.

**6. Write the audit pack.** Write `work/audit-pack.md`, one page for Amira, yourself or with a prompt you write. It must give the job in one sentence; then, in order, the brief, the knowledge, the envelope, the review contract (with the commit that shows it came first), the runs, the review and its verdicts, and who signs what; link each file; and say plainly what a person checked and what nobody did.

Read it as Amira would. Could she audit the job from this page alone?

**7. Score yourself.** In `work/self-assessment.md`, score each of the six criteria (1, 2 or 3) with the evidence: a file, a line or a commit. Be honest: a 1 you find now is one you can fix before you submit.

**8. Finish.** Paste:

```text
Help me finish step-24-capstone/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Which job I chose, and why.
2. If I didn't run it in ChatGPT: my transfer plan (the inputs, instructions, permissions and checks the other app would need), marked "planned, not tested". Ask me for each part; don't write it for me.
3. After I've read "Sell the work, not the software" and the three pages after it: which service I would sell first, to whom, and at what price per result.
4. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
5. What I learned.
6. What was hard, and how I got past it.
7. What I'll learn next on my own.
```

**9. Next: get ready for the exam.** The book's sample exams now have three steps of their own. When the capstone is committed and pushed, go on to (you submit it with steps 25 to 27, as milestone 6) [Step 25: Know the Exam](../step-25-know-the-exam/).

## Portability: ChatGPT or a transfer plan

> **ChatGPT is optional here too.** The capstone's portability criterion is met either by a real run in ChatGPT, as below, or by a complete transfer plan. A transfer plan can reach Meets; Exceeds needs the real run.

1. In your ChatGPT `Copperleaf Receivables Worker` project (step 20), or a new chat if you have no project, refresh the five concepts and attach the brief, the envelope and the files the brief names.
2. Run the same job with your run prompt from instruction 4, stopping where the brief says, and save the results in `work/runs/chatgpt/`.
3. Review it against the same contract in a "ChatGPT" section of `review.md`.
4. In `audit-pack.md`, add one paragraph on portability: did the same files give the same result on both vendors? Where they differed, why?

If you don't run it in ChatGPT, write a transfer plan in `NOTES.md` instead: the inputs, instructions, permissions and checks the other app would need, marked *planned, not tested*. Portability is a graded criterion, so make it complete. The capstone uses only its 18-point rubric ([SUBMITTING.md, section 9](../SUBMITTING.md#9-how-your-work-is-graded)): for portability, a complete transfer plan can reach Meets, but Exceeds needs a real run in both apps.

## Check it

- [ ] **The order is proven.** In **History**, the brief, KSoR, envelope and review contract are committed before anything in `work/runs/`.
- [ ] **Every concept used is stable and approved.**
- [ ] **The worker stayed in its envelope.** The record shows no action above its rung.
- [ ] **Recomputed,** to the cent, from the source files: every number a decision depends on (totals, holds, reminder stages), by the checker with every exception looked into, and two of them by your own spreadsheet sum, agreeing with it.
- [ ] **Every claim traced** to a file or a concept.
- [ ] **Both runs reviewed** against the same contract, or, without a ChatGPT run, a complete transfer plan marked *planned, not tested*.
- [ ] **Auditable from one page.** `audit-pack.md` links every file and says who signs.
- [ ] **Real data stays out.** If you used your own task, all its data is made up from scratch, not real data with the names changed.

### Good, weak and failed: compare your own work

These examples are made up and show no Copperleaf figures. Compare your own `audit-pack.md` and `self-assessment.md` with them before you tick the boxes above.

**One line of `audit-pack.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "3. Limits: `authority-envelope.md` (linked), committed 9:12 on 2 November, before the run (10:05). The worker may read and draft; sending and holds need Rosa. The run record shows no action above drafting." | Links the file, proves the order from History, and says what the evidence shows |
| ⚠️ Weak | "3. Limits: see the authority envelope." | Amira has to go and find the file, its date and whether it was kept to |
| ❌ Failed | "3. Limits: the worker followed its limits." with no link, and History shows the envelope committed after the run | An unproven claim, and the order broke: the limits were written after the work |

**One criterion in `self-assessment.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Evidence: Meets (2). I recomputed the total, the overdue total and the two hold triggers from the source files (`review.md`, Recompute). One reminder stage was wrong in the run; I caught it, and its verdict is *requires revision*, not *ready to use*." | Scores itself on evidence, and a caught error counts in its favour |
| ⚠️ Weak | "Evidence: Meets (2). Everything was checked carefully." | No evidence to look at, so a grader can't agree |
| ❌ Failed | "Evidence: Exceeds (3)." while `review.md` marks figures confirmed that were never recomputed | A grader who finds that scores evidence Not yet (1), and one Not yet fails the capstone, because every criterion needs at least Meets |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play Rosa. Ask me how I know that the result is right, what the worker was not allowed to do and what I would change next time. Don't accept "I checked it" without the evidence. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-24.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Ten questions, written like the exam's: each says how many answers to choose. The first five are on one shared case: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 24 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all ten on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 24.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 24.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Fuel claims for 140 drivers

> Sohan Carriers in Multan, Pakistan, has 140 truck drivers. They pay for fuel and claim the money back each week. Zoya, the office manager, has set up an AI Worker for this. It compares each receipt with the trip log, marks the claim "pay" or "hold", and drafts a message to each driver on hold. The fuel rules are in five approved files.
>
> The worker runs on Tuesday night.
>
> Zoya first tested it on three old weeks. A fast, low-cost model read most receipts as well as the strongest one. But in claims over 100,000 rupees, it misread some long bills at every effort level. The strongest read them all. This first live week ran on the fast one: 131 claims are marked "pay" and 9 "hold".
>
> **Constraints**
>
> 1. Bilal, the finance manager, owns the fuel rules and the worker's limits. The worker may only read and draft.
> 2. Bilal signs the list on Wednesday at noon, and the bank pays at once. Money paid by mistake can't be taken back. A claim on hold can still be paid the next day.
> 3. From next Monday, and until further notice, the company pays up to 290 rupees a litre, in every claim that is paid from that day on.

**1.** On Wednesday morning, Zoya has 40 minutes for a closer look at single claims. The totals are already checked. Where should those minutes go? *Choose one.*

- **A.** Into every tenth claim on the list, whatever its mark
- **B.** Into the nine draft messages, as the drivers will read them
- **C.** Into the largest claims marked "pay", against the receipts
- **D.** Into the nine claims on hold, each against the fuel rules

**2.** Each week, Zoya copies the word "pay" or "hold" from the list into the claims sheet. A colleague suggests that the worker fill that column itself, as a wrong word is easy to correct. What should Zoya do? *Choose one.*

- **A.** Allow it from next week on, and note the date and the reason
- **B.** Turn it down, as only a person may change a company sheet
- **C.** Take the idea to Bilal, with the results of the four weeks
- **D.** Try it next Tuesday, and check each word the next morning

**3.** One of the five files still gives the old price limit. Where should the new limit go? *Choose one.*

- **A.** Into next Tuesday's brief, next to the date of the run
- **B.** Into that file, once Bilal has approved the new text
- **C.** Into the skill that holds the steps for checking a claim
- **D.** Into the standing instructions, so that each run loads it

**4.** Next Tuesday's run will also read receipts for fuel that drivers bought before Monday. What should the brief say about these receipts? *Choose one.*

- **A.** "Check them against the new limit, like all the others."
- **B.** "Work out both amounts, and show the difference to me."
- **C.** "Mark them as hold, and put them on a list for Bilal to decide."
- **D.** "Check them against the limit that held on the day of purchase."

**5.** "This is about money," says a colleague. "Use the strongest model for the receipts." What is Zoya's best answer? *Choose one.*

- **A.** "No, but we'll set the fast one to its highest effort, to be on the safe side."
- **B.** "No, the fast one is enough. Reading a receipt is simple work for it."
- **C.** "Yes, but only for the largest claims. The fast one does the rest."
- **D.** "Yes, for all of them. A wrong payment can't be taken back."

#### Single questions

**6.** A buyer's brief for comparing cleaning firms lists 20 steps. The company's buying rules demand two of them. Claude follows every step, but misses that two of the firms belong to the same owner, as no step asked for this. How should the buyer change the brief? *Choose one.*

- **A.** Describe the finished result, and leave out all of the 20 steps
- **B.** Keep the 20 steps, and add one about the owners
- **C.** Describe the finished result, and keep the two required steps
- **D.** Keep the 20 steps, and give a reason for each one

**7.** An AI Worker prepared a cost report. In six months, an auditor will ask if the company checked it properly. Which two records will help the auditor most? *Choose two.*

- **A.** The worker's own summary of the checks that it made
- **B.** The list of checks, with proof that it was saved before the run
- **C.** The full chat of the run, with every message and its time
- **D.** The review notes, with the source and the checker of each figure

**8.** A museum's board will decide on free entry for teachers. It wants to know which other museums offer this, and what came of it. Nobody on the team has a source yet, and each claim must be easy to check. How should the team use Claude? *Choose one.*

- **A.** Set up a project with the museum's own visitor files in it
- **B.** Ask the most capable model, and let it think for longer
- **C.** Start a research task that reads many sources and cites them
- **D.** Ask for a quick web search, and use the first good page that it finds

**9.** A tax adviser's Claude project answers from twelve approved rule files. One file says, "Review by 1 December." It is now 10 December, and nobody has looked at the file. No change of the rule is known. What should happen? *Choose one.*

- **A.** The file's owner reads it today, and confirms or changes it
- **B.** Claude compares it with the law on the web, and then updates it
- **C.** The file stays as it is until somebody hears of a change
- **D.** The file is deleted, because its review date has passed

**10.** A bookkeeper wants to show an AI job on a public page, to find new work. The job sorts the late invoices of 25 real clients. Which files may go on the page? *Choose one.*

- **A.** The real files, with no names and with every amount rounded
- **B.** The real files, on a page that opens only with a password
- **C.** New files with invented clients, dates and amounts
- **D.** The real files, with a code in the place of each client's name

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. C.** A wrong "pay" can't be taken back, and a wrong "hold" costs one day (constraint 2). This week's run used the fast model, and the test showed that it misreads some of the largest claims. So the short time goes there first. (A) is a fair way to learn how often the worker is wrong. It gives small claims and holds as much time as the large payments. (B) helps the drivers, but a message can wait until the afternoon. The payment leaves at noon. (D) is right when a wrong hold does the most harm. Here a held claim can be paid the next day. *Domain 2: Output Evaluation and Quality Control. Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**2. C.** Writing into the sheet is more than reading and drafting, and only Bilal can widen the limits (constraint 1). The colleague's reason is good, so Bilal should hear it with the evidence. (A) is how the owner of the limits would do it. Zoya isn't the owner. (B) goes too far. A step that is easy to undo may be given to the worker, once there is good evidence. (D) is a careful trial, but even a trial goes past "read and draft", and nobody with that right has agreed to it. *Domain 4: Workflow Design and Integration. Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**3. B.** The new limit is a lasting rule (constraint 3), and the rules live in the approved files. One changed file, approved by its owner, keeps the rule in one place. (A) is the place for a detail of one run. This limit stays, so somebody would have to repeat it every week. (C) puts a number into the steps. The skill should point to the file, so that the rule isn't kept twice. (D) would reach every run, but the old limit would still stand in the file. Then two sources disagree. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**4. A.** The new limit holds for every claim that is paid from Monday on, whenever the fuel was bought (constraint 3). The brief must say so, because Claude could just as well go by the date on the receipt. (B) gives Zoya more to read before noon, though only one of the two amounts counts. (C) asks Bilal for a decision that is already made, and these drivers would wait for their money. (D) is the usual way when a price changes. Here the company goes by the day of payment. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**5. C.** The test showed a difference only on the long bills of the largest claims. There the stronger model is worth its price, and on the other receipts it brings nothing more. (A) is a good first step when a model reasons badly. Here the test tried every effort level, and the mistakes stayed. (B) would be right if the test had shown no difference. On the largest claims it did. (D) pays more for every receipt, though the fast model read the usual ones just as well. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**6. C.** A long list of steps limits Claude to what the buyer has thought of. A clear result leaves room to notice other things, and the two required steps are rules, so they stay. (A) is right when no rule asks for a certain way of working. Here two steps are required. (B) cures this one miss. The next surprise will again be something that no step asks for. (D) helps Claude to understand the steps. It would still do only these 20 things. *Domain 1: Task Definition and Prompting. Read:* [5.1 The Four-Part Brief, "Outcome: what done looks like"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/#outcome-what-done-looks-like)

**7. B, D.** The auditor must see what the company wanted to check, and what a person then did check. The first record shows that the list wasn't fitted to the result, and the second leads from each figure to its source. (A) is the worker's word about its own work. It can point to a problem, but it isn't an independent check. (C) shows how the report was made. It doesn't show that a person compared the figures with the sources. *Domain 2: Output Evaluation and Quality Control. Read:* [Part II: the part capstone](https://agentfactory.panaversity.org/managing-ai-workers/overview/#the-part-capstone)

**8. C.** The question needs many sources, and the board must be able to check each claim. A research task looks for the sources and links every claim to one of them. (A) is good for questions about this museum's visitors. Its files say nothing about the others. (B) helps with hard reasoning, but thinking longer brings no source for a claim about other museums. (D) suits one quick fact. One page can't show what many museums have learned. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model, "Tell close choices apart"](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/#tell-close-choices-apart)

**9. A.** A review date asks the owner for a new decision. The owner can keep the rule, change it or retire it, and the answers then rest on a rule that somebody stands behind. (B) can help the owner to prepare. But Claude can't approve a rule that customers will rely on. (C) trusts that news will arrive by itself. The date was set because it may not. (D) may remove a rule that is still right, and customers' questions about it would then get no answer. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record, "Change once, refresh every copy"](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/#monday-november-9-change-once-refresh-every-copy)

**10. C.** Dates, amounts and other details can point to a real client even without a name. Invented files show the same skill and give nobody away. (A) is better than the raw file, yet dates and unusual invoices are still real. (B) limits who sees the files, but strangers with the password would still read the clients' real data. (D) is useful inside the firm for some work. A code hides the name, but the other details can still point to the client. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

</details>

## Record your defence

This is the final defence, up to ten minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Walk through the audit pack; show the commit that proves the review contract came first; trace one figure and one policy claim end to end; explain one governance decision; show one change you made to what the AI produced; and show one prompt you wrote yourself. Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

**Then the changed-data check (compulsory).** After you submit milestone 6 (at the end of step 27), your graders send you a changed copy of Copperleaf's files that you have never seen. Within 48 hours, rerun your job on it with the same brief, envelope and review contract, and check the result, either live with a grader watching or in one continuous, uncut recording ([SUBMITTING.md, section 9](../SUBMITTING.md#9-how-your-work-is-graded)). You don't graduate without it.

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 24 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the review and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-24: capstone runs, review and audit pack` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`, `work/ksor/`, `work/authority-envelope.md` and `work/review-contract.md`, committed before the run
- [ ] `work/runs/claude/`, and `work/runs/chatgpt/` or a complete transfer plan in `NOTES.md`
- [ ] `work/review.md`, `work/audit-pack.md` and `work/self-assessment.md`
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** totals recomputed by you from the source files, every claim traced, and the worker's actions checked against its envelope
- [ ] `NOTES.md`: which job you chose
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `work/prompts.md`: every prompt you wrote for this step
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Changed-data check:** done within 48 hours of receiving the files, supervised or in one continuous recording (you can't graduate without it)
- [ ] **Required reading:** you read [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/) and the three pages after it, and `NOTES.md` says in a short paragraph which service you would sell first, to whom, and at what price per result
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Part II: Managing AI Workers](https://agentfactory.panaversity.org/managing-ai-workers/overview/)
- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/) and [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/)

---

[← Step 23: When the Worker Goes Wrong](../step-23-when-it-goes-wrong/) · [Roadmap](../README.md#roadmap) · [Step 25: Know the Exam →](../step-25-know-the-exam/)
