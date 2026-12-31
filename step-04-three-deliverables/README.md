# Step 04: One Job, Three Deliverables

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 04` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Turn one set of checked figures into the three things a business uses: a sheet, a one-page memo and five slides. You make them as Claude **artifacts**, improve them with Claude, save a copy of each in your folder, and teach your Worker to keep every figure straight.

> 🍃 **Copperleaf's ask:** Amira, Copperleaf's owner, asks every month how much customers owe and who is late. She wants one sheet she can sort, one page she can read, and slides she can show the bank.

> ⏱️ **About 3½ to 4 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after instruction 7. Your artifacts stay in Claude's **Artifacts** tab, and your log and files stay in your folder, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 1½ to 2 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instructions marked ➕ (4a, 5a, 9 and 10), and do everything else. Read [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 3.** In class: instructions 1 to 6, and 7a (the fourth rule, which step 05 needs in the same class). At home: instructions 7 and 8, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 3 workspace](../docs/classes/class-03.md); [how the semester edition works](../docs/semester-edition.md)).

> 🎯 **The AI skill in this step:** turning one set of checked figures into a sheet, a doc and slides, each fit for its reader, and keeping all three true to the figures. Copperleaf is only the material.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. **Days overdue** = 2 November minus the due date. The age bands are not yet due, 1 to 30, 31 to 60, 61 to 90 and over 90 days ([Receivables in five minutes](../copperleaf/README.md#receivables-in-five-minutes)).
> - Rosa has decided on the eight payments that needed a person in step 03: apply three, hold five. Her decisions are in [`start/rosas-decisions.md`](start/rosas-decisions.md). Read it once; you don't work them out.
> - A disputed invoice goes on its own line, never in the bands.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start. Each is short: read the part on Claude, and skim the rest.

- [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/): the pattern this step follows. Start here.
- [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/): an artifact and the copies you save from it.
- [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/), [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/) and [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/): how you and Claude edit each one. Read each just before its instruction.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, at the end: your submission checklist asks for its scores.

[Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) gives the overview, and [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/), [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/) and [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/) go with the optional instructions 9 and 10.

## Why this step matters

Real work arrives in shapes: a sheet someone sorts, a page someone signs, slides someone presents. The skill is not "make slides". It is keeping one set of facts true in every shape: if the sheet says customers owe one amount and the slides say another, the bank stops trusting all of it. So you check the figures once, at the source, and compare every deliverable with them, never with each other.

An **aged receivables report** is one of the first things an owner, an auditor or a bank asks for, so it is worth getting exactly right.

## What you will learn

- How to ask for a sheet, a doc or a deck, and judge whether it suits its reader.
- How to keep three deliverables true to one set of checked figures.
- How to improve an artifact yourself and with Claude, and how an artifact differs from a copy saved from it.
- How to check who can open an artifact before anyone else sees it.

## What you will make

- Three artifacts in Claude's **Artifacts** tab: the sheet **Copperleaf aged receivables**, the doc **Overdue accounts memo** (one page to Amira) and the slides **Monday meeting** (five slides)
- A copy of each in `work/claude/`: `aged-receivables.xlsx`, `overdue-memo.docx` and `monday-slides.pptx`
- `work/claude/figures.csv`: the checked figures every later step uses
- `work/my-checks.md`: your log of every check and change. Claude writes the rows; you give the results
- `NOTES.md`, recorded by Claude as you answer, and one new line in your project instructions: figures come from the checked file
- Optional: `work/chatgpt/` and, on a paid plan, `work/dashboard-note.md`
- `work/checker-figures.md` and `work/checker-ages.md`: the work-checker skill's reports on your figures, unedited, with Claude's reviews beside them

## Key concepts

- **Aged receivables:** what customers owe, sorted by how late it is. *A queue of debts, oldest first.*
- **Age band:** a range of days overdue: not yet due, 1 to 30, 31 to 60, 61 to 90 and over 90. *Buckets sorted by lateness.*
- **Roll-forward:** what was open, minus what was paid, equals what is open now. *Opening balance to closing balance.*
- **Artifact:** a live sheet, doc or deck that you and Claude keep editing. It stays in your Claude account and starts private. *A live document on Claude's shelf.*
- **Copy:** a file saved or exported from an artifact, such as a Word or Excel file. *A photocopy: it never updates.*
- **Connector:** a link that lets the app read another service, such as Google Drive, instead of a file you upload. *A pipe to the live source.*

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

Do this step's work in one [thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) called **Step 04**: a thread can reach the files on your computer, and the main chat can't. Your project instructions already cover plans, commits, the copperleaf folder and quoting sources, so the prompts don't repeat them. Log every check and change: type `Log:` and say what you did (several at once is fine); Claude adds the rows and asks you for the results.

> 🆓 **On the free route:** docs and slides work on every plan, but sheets need a paid plan. Make the book's free-plan version instead: in instruction 4, ask for a doc called "Aged receivables sheet" that holds only the two tables, and in instruction 7 save it as a Word copy, `work/claude/aged-receivables.docx`. Its totals are Claude's own arithmetic, not formulas, so check each band total against `checker-figures.md`. Without a project on your folder, download each copy and move it into `work/claude/` yourself (Step 00, A9).

**1. Start your Step 04 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 04". In it, create step-04-three-deliverables/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Settle the figures first.** One set of figures, then three shapes. Paste:

```text
Step 04: settle the figures. Make no deliverables yet.
Start from copperleaf/invoices.csv (the ledger before last week's payments). Use only these files, no connectors or web search. Apply the payments marked "matched" in step-03-first-whole-job/work/claude/payment-matches.csv (with any correction in step-03-first-whole-job/work/my-checks.md) and the three Rosa approved in step-04-three-deliverables/start/rosas-decisions.md, exactly as she says. Leave every other payment unapplied.
Save step-04-three-deliverables/work/claude/figures.csv: every invoice still open on Monday 2 November 2026, with customer, invoice date, due date, amount open, days overdue (2 November minus the due date) and age band (not yet due, 1-30, 31-60, 61-90, over 90). Disputed invoices get their own line, not a band.
Then show me: open before the payments, minus applied, equals open now; applied plus unallocated; each band total; the disputed total; the five customers who owe most.
```

If it shows a plan first, check it matches the brief and reply `Go ahead`. If it says it can't run code or create files, see [Step 00, A6](../step-00-readiness-check/README.md#first-accounts-and-apps): exact figures for 40 rows need code, not mental arithmetic.

**3. Check the figures before anything else.** A mistake here would be copied into all three deliverables. In your Step 04 thread, paste:

```text
Use the work-checker skill on step-04-three-deliverables/work/claude/figures.csv: the total of amount_open by age_band, with duplicates checked on invoice_no, saved as step-04-three-deliverables/work/checker-figures.md; and the ages worked out again as of 2026-11-02, checking days_overdue and age_band, saved as step-04-three-deliverables/work/checker-ages.md. Write your review beside each. Don't edit the reports, and don't fix anything.
```

Then log each check:

1. **Open now.** `checker-figures.md`'s **Sum of `amount_open`** must equal Claude's "open now", with no duplicates, and its totals by `age_band` must equal Claude's band totals and disputed total.
2. **It ties to last week's cash.** Claude's applied plus unallocated must equal your control total of last week's payments from step 03 (`checker-payments.md`). Every payment is either applied or waiting. If they differ, ask the skill which payments the figures applied, and compare them with step 03's matches and Rosa's three decisions.
3. **The edges.** Press **Ctrl+F** (Windows) or **Command+F** (Mac) and find three invoices: **INV-4197** (Rosa's decision cleared it, so it isn't there), **INV-4247** (a part payment: what is left should match Rosa's file) and **INV-4199** (disputed, on its own line, not in a band).
4. **Every age, and the rule behind them.** `checker-ages.md` works out every invoice's days overdue and band again from its due date: any exception is a row to look into. Then ask:

   ```text
   In one line: how did you work out days overdue and the age band?
   ```

   Is it the rule your prompt gave? The checker shows the rows agree; the rule tells you they will agree next month too.

When all four pass, type `Log: checked figures: the open total, each band total, the overdue total (1 to 90 days) and the disputed total, from your report`. Every deliverable is compared with this row.

**4. Make the sheet.** Paste:

```text
Using only step-04-three-deliverables/work/claude/figures.csv, make a sheet called "Copperleaf aged receivables" with two tabs:
1. "Invoices": every row, with a filter on the header row, sorted by days overdue, oldest first.
2. "Summary": the total in each age band and the disputed total, using formulas that add up the Invoices tab (not typed numbers), then one row per customer with its total and its oldest days overdue.
Tell me which cell holds the grand total. Don't save a file yet.
```

Click the grand total: it should show a formula, not a typed number. Harbourline paid nothing last week (try Ctrl/Cmd+F in `copperleaf/payments-week-44.csv`), so its total on the Summary tab should equal the C001 total you checked in Step 00. Read it as Amira would: can she sort it by customer and by days overdue? If not, ask for it. Log what you found.

**➕ 4a. Work in the sheet yourself (about 7 minutes).** A sheet is live too ([Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)). On the free route, skip this.

1. **Ask Claude about some cells.** On the Summary tab, select one band total and ask Claude which rows of the Invoices tab it adds up. Check the answer against the formula you see.
2. **Type in it yourself,** for a small fix, such as a clearer column heading.
3. **Look at the version history.** Open **Version history** and see the versions Claude and you made. Don't restore one: restoring an old version also removes every edit made after it.

Log what you did.

**5. Make the memo.** Paste:

```text
Using only figures.csv and copperleaf/policies/credit-and-collections-policy.md, write a one-page doc to Amira called "Overdue accounts memo". Cover the total owed, how much is overdue, and each account with an invoice more than 30 days overdue: what sections 4 and 5 call for now. Put the decisions that need Rosa or Amira in a short list at the top. Recommend nothing the policy doesn't support. End with a Sources list: each policy claim with its section and exact line. Don't save a file yet.
```

Check two things, and log each:

1. **Its figures.** The total owed and the overdue total are exactly your checked figures.
2. **Its policy claims.** Take the Sources list. Open the policy in your fork on GitHub and find each section 5 line with Ctrl/Cmd+F: search 3 or 4 words from the middle of the line, because bold marks can block a longer search. (You checked 4.1 in step 01, so just see it's the same line.) Then ask of each: is it the rule in force, not an older one? Does the memo say everything the line says, for every account it applies to? And does any line of the memo go beyond the policy, such as a promise or a payment plan the policy doesn't give? If so, tell Claude what to fix, and check again.

**➕ 5a. Improve the memo for its reader (about 15 minutes).** A doc is live: you and Claude both work on it. Read it as Amira would: can she find the decisions and the key figure in a minute? Then improve it once in each of the book's four ways ([Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)):

1. **Type** a small fix yourself, such as a heading.
2. **Select some words and click Ask Claude** (Anthropic calls it Edit with Claude) to change only those words, for example to shorten one paragraph.
3. **Select some words and click Comment.** Keep **@Claude** in the box, write the change, for example `make it clear who decides this hold`, and send it with **Send to Claude** ticked. Claude makes it and says why.
4. **Ask in the chat** for the biggest change your reading found, ending `Keep every figure as in figures.csv, and tell me what you changed.`

After each change, glance at the total owed and the overdue total, and log it, for example `Log: memo, comment: asked who decides the hold; Claude named Rosa; figures unchanged`. Grading work in rounds, with a second AI's review, is the [Dr. Gilsdorf method](../step-06-second-opinion/README.md#the-dr-gilsdorf-method), which you learn in step 06.

**6. Make the slides.** Paste:

```text
Turn the Overdue accounts memo into five slides for Amira's Monday meeting, called "Monday meeting": 1) title and report date, 2) total owed and how much is overdue, 3) a bar chart of the age bands, with each amount on its bar, 4) the five largest balances, 5) what needs a decision this week. Every number comes from figures.csv, exactly, never rounded. Put the source file and date in a small footer on slides 2 to 5. Don't save a file yet.
```

Read it as the bank would: one point a slide, nothing that needs explaining. Change it once in each of the book's three ways ([Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)), logging each: **type** a small fix yourself (a shorter title), click **Comment**, click a slide and write a change with **Send to Claude** ticked, and **ask in the chat** for the biggest change your reading found, ending `Keep every figure as in figures.csv, and tell me what you changed.`

Then check every figure on slides 2 to 4 against your checked figures: the same, and not rounded (36,878.25, never "36.9k": a rounded number can hide a mistake). Does slide 5 ask for any decision the memo doesn't support? Log it. Present the deck as Amira would see it: click **Present**, press **F** for full screen, and use the arrow keys. Press **Escape** to end.

**7. Check who can open them, then save a copy of each.** A new artifact is private. Open **Share** on each of the three and confirm only you can open it (on the Free plan, Share may offer less, or nothing). Don't share them: nothing goes out before the checks are done and the right person has signed. And open artifacts others share with you only if you trust them: a page can hide instructions that try to trick an AI.

A copy doesn't change when its artifact does, so save copies only now, when all three are final. Paste:

```text
Save a copy of each artifact in step-04-three-deliverables/work/claude/: the "Copperleaf aged receivables" sheet as aged-receivables.xlsx, the "Overdue accounts memo" doc as overdue-memo.docx and the "Monday meeting" slides as monday-slides.pptx. Don't change the artifacts.
```

If saving fails, export each one yourself (the arrow beside its name, then **Export**) into `work/claude/`. Open each copy and find the total owed: it should be your checked figure.

See that a copy is only a copy: type one word into the memo artifact, and it doesn't appear in `overdue-memo.docx`. Delete the word again. If you change an artifact later, save its copy again. Log it.

**7a. Keep a rule, and see it work.** Paste in your Step 04 thread:

```text
Suggest one line for our project instructions that makes this step's main check automatic, such as "Take every figure for a deliverable from the checked figures file, exactly as written, and name that file on it." Show it; don't add it yourself.
```

Don't add it yet. First see what your Worker does without it. In your project's main chat, send:

```text
In a new thread that sees only this message: Amira wants one slide for the bank on what customers owe Copperleaf as of 2 November 2026, and whether any account goes on hold. Use only the files in this folder, no connectors or web search.
```

Open that [thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) and read its own reply and slide, not the main chat's summary. Compare it with your checked figures: which file did it use, are the total owed and overdue total yours, are they rounded, and is the file named on the slide? Log what you see.

Now add the line to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)). It is your Worker's fourth rule. Send the same message again, open the new thread, and compare in the same way: your checked figures, unrounded, `figures.csv` named on the slide, and the hold answered with section 4.1 quoted (your first rule). If the second slide is no better than the first, tighten the line and try once more. Log the before and after. Amira's Monday pack is ready, and your Worker now keeps the figures straight without being told.

**8. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-04-three-deliverables/NOTES.md, in the layout of docs/notes-template.md. Write the three artifacts' names and where their copies are. Then ask me one at a time, push back once on a vague answer, and write my words:
1. Which reader each deliverable is for, and one thing I changed to suit them. Ask me; don't answer for me.
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

**➕ 9. Optional, on a paid plan: a dashboard through a connector.** Put your checked `figures.csv` (not `copperleaf/invoices.csv`, which is from before last week's payments) in your own Google Drive and open it as a Google Sheet. Connect Google Drive in Claude, and Google Sheets if listed separately ([Skills and connectors](../step-00-readiness-check/README.md#skills-and-connectors)). Ask for the age bands and the five largest balances as a Claude Data dashboard that reads from that sheet. Check it as the book's [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/) page says: open the query behind the total owed, answer three questions (what is counted, which dates, what is left out), and check the total is your checked figure. In `work/dashboard-note.md`, write what the query showed, when a connector beats an upload (data that changes every week) and when it doesn't (a one-off job, or data that must not leave your computer).

**➕ 10. Optional: one more kind of artifact.** The book shows three more forms: [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/), [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/) and [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/). Try one with the same figures, for example a whiteboard that plans Monday's chase-up calls (paid plan), or a one-page printable handout of the age bands. In `NOTES.md`, write which reader it would suit better than the sheet, the doc or the slides, and why.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `copperleaf/invoices.csv`, `copperleaf/policies/credit-and-collections-policy.md`, `start/rosas-decisions.md` and your checked `step-03-first-whole-job/work/claude/payment-matches.csv` (or your `work/chatgpt/` copy, if you work only in ChatGPT).
2. Paste the prompts from instructions 2, 4, 5 and 6 in turn, changing `work/claude/` to `work/chatgpt/` and asking for each one as a file to download. (ChatGPT's own pages and slides live in **Space**, on Pro, Business and Enterprise plans; a file to download works on every plan.)
3. Download the files into `work/chatgpt/`, open each one, and compare its figures with your checked figures from Claude's run (instruction 3). You check against the source once; the second run is compared with the checked one.
4. In `NOTES.md`, compare: did both apps get the same band totals? Which made the better sheet, memo and slides for their readers, and why? Where did each app keep the files before you downloaded them?

> 💡 Working only in ChatGPT? Later steps read files you made here, such as `step-04-three-deliverables/work/claude/figures.csv`. Wherever a step names a file in a `work/claude/` folder, use your copy in the matching `work/chatgpt/` folder instead (and the other way round if you work only in Claude). Do instruction 3's checks on your own run.

## Check it

You logged these as you went, so this is one read of `work/my-checks.md`. Every row has your result in your words.

- [ ] **The figures tie out.** Open now and each band total equal the work-checker skill's totals in `checker-figures.md`, and applied plus unallocated equals your step 03 control total of last week's payments.
- [ ] **The edges are right.** INV-4197 isn't open, INV-4247 shows only what Rosa's file leaves open, and INV-4199 is on its own line, not in a band.
- [ ] **Every age, and the rule behind them.** `checker-ages.md` has no exception you haven't looked into, and Claude's one-line rule is the one your prompt gave.
- [ ] **The sheet uses formulas.** The grand total shows a formula, and Harbourline's total equals your Step 00 C001 total. (On the free route, each band total matches `checker-figures.md`.)
- [ ] **Each deliverable matches the checked figures,** not each other: the memo's and the slides' total owed and overdue total are your checked figures, with nothing rounded.
- [ ] **The memo's policy claims hold.** You found each section 5 line, each is the rule in force, and the memo leaves out nothing the lines say and adds nothing they don't.
- [ ] **All three are still private,** and **the copies match**: each copy shows the checked total owed, and the memo copy has your changes.
- [ ] **The rule works.** Your project instructions have the fourth rule, and your log compares the fresh thread's slide before and after it: after, it used your checked figures, unrounded, with the file named.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

With Rosa's three decisions applied and the other five payments held, so that **2,413.22** is unallocated, your figures as of 2 November 2026 should be:

| Band | Amount |
| --- | --- |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed (INV-4199, on its own line) | 1,084.06 |
| **Total still open** | **36,878.25** |

The overdue total (1 to 90 days) is **17,765.64**. The roll-forward: **65,832.94** open before the payments, minus **28,954.69** applied, equals **36,878.25**; and 28,954.69 applied plus 2,413.22 unallocated equals **31,367.91**, last week's payments. If your total is **40,048.40**, the run applied only the exact matches and left out Rosa's decisions; if it is 36,382.79, it applied Riverside's payment, which nobody has confirmed yet.

The oldest invoice is INV-4141 (Harbourline), **72** days overdue, in the 61 to 90 band. Harbourline's total is **10,211.79**, as in Step 00. Because INV-4141 is more than 60 days overdue, section 4.1 puts Harbourline on hold, and because its limit (25,000) is above 10,000, section 4.3 says the Owner is told the same day. A memo that leaves that out has left out part of the rule.

</details>

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-04.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Seventeen questions, written like the exam's: each says how many answers to choose. The first eight are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other nine stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 04 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all seventeen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 04.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 04.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: May at the tile works

> Hela looks after the sales figures of Dar Zitoun, a tile maker in Nabeul, Tunisia. On Monday, Hela compared every line of May's sales file with the invoices, and all lines were right. The file holds only sales. Returned tiles are in a file of their own.
>
> From the file, Claude has made three things: a sheet for the sales team, a doc for the owner, and five slides for the bank. Each one is an artifact, a page in Hela's Claude account. Hela can change it at any time, and can share it by link.
>
> **Constraints**
>
> 1. The sales total counts only what was sold. Returned tiles will get a line of their own later. Claude hasn't had their file yet.
> 2. The owner keeps the doc beside the phone. When a shop calls, the owner looks up how its kind of tile has sold.
> 3. The bank keeps each month's report in its records, and there it must stay as it was.

**1.** The doc and the slides give two different sales totals for May. What should Hela do first? *Choose one.*

- **A.** Add up the invoices of May once more
- **B.** Compare both totals with the sales file
- **C.** Ask Claude which of the two is right
- **D.** Change the slides to the doc's total

**2.** Hela adds up all the lines of the sales file, and gets 405,800 dinars. The sheet gives a sales total of 412,000. What should Hela do next? *Choose one.*

- **A.** Type 405,800 into the sheet as the sales total
- **B.** Look for sales that the sheet has counted twice
- **C.** Compare the sales file with the invoices again
- **D.** See if the returned tiles come to 6,200 dinars

**3.** The slides are checked, and the owner has signed them. How should they go to the bank? *Choose one.*

- **A.** As a link for comments
- **B.** As a link for reading only
- **C.** As a PDF by email
- **D.** As a PowerPoint file

**4.** The doc for the owner lists all 60 kinds of tile on one page, in small letters. The figures are right. What should Hela ask Claude for? *Choose one.*

- **A.** The same list in larger letters, on two pages
- **B.** A short text about how the sales went in May
- **C.** The best and the weakest sellers, with their figures
- **D.** The same list, with a picture of each kind of tile

#### Case 2: A report for 300 parents

> Adjoa runs the office of the Ankobra Youth League in Ghana, with 24 football teams. Each Saturday, the coaches type the scores into a file in the league's Google Drive. The same Drive holds the phone numbers of the players' parents.
>
> With Claude, Adjoa makes a new table of the teams each week. Now Adjoa also makes the yearly report, as a doc in Claude. The treasurer will type the money figures into it. The chair wants to write remarks beside the text, but not change it.
>
> On Friday evening, Adjoa shows five slides on a screen to 300 parents. When they come in, each one gets the printed report, with the full table.
>
> **Constraints**
>
> 1. The league does not allow anyone to connect Claude to its Drive. Single files without private data can be uploaded.
> 2. The print shop prints on Friday at noon. After that, it takes no changes.

**5.** How should Claude get the scores for the weekly table? *Choose one.*

- **A.** Adjoa uploads the new score file each week
- **B.** Claude reads the score file in Drive by itself
- **C.** Claude keeps the scores of each week in its memory
- **D.** Adjoa uploads the score file once, for all weeks

**6.** Adjoa shares the doc of the report. A Viewer can read it, a Commenter can also write comments, and an Editor can also change the text. Which rights fit? *Choose one.*

- **A.** Treasurer: Commenter. Chair: Viewer
- **B.** Treasurer: Editor. Chair: Editor
- **C.** Treasurer: Editor. Chair: Commenter
- **D.** Treasurer: Commenter. Chair: Commenter

**7.** Slide 3 shows the points, goals and cards of all 24 teams. All of the figures are right. Which change is best? *Choose one.*

- **A.** Show the first three teams in large letters
- **B.** Spread the 24 teams over three slides
- **C.** Keep the slide, and read the table out
- **D.** Show the points of all 24 teams as a chart

**8.** It is Friday, 3 p.m. The treasurer finds a wrong sum in the report, and corrects it in the doc. What should Adjoa do about the report on paper? *Choose one.*

- **A.** Tell the parents the right sum in the evening
- **B.** Send a new PDF of the report to the print shop
- **C.** Put a slip with the right sum into each one
- **D.** Leave it as it is, as the doc is now right

#### Single questions

**9.** A clothes shop's planner asks Claude: "Turn my memo into five slides." The slides come back with whole paragraphs from the memo. The managers will see them for ten minutes. What should the planner add to the request? *Choose one.*

- **A.** "One point on each slide, with its main figure."
- **B.** "Ten slides, with half as much text on each."
- **C.** "A modern design, in the colours of our shops."
- **D.** "Every fact from the memo, and leave nothing out."

**10.** Claude has made a sheet with 30 orders and a total. A clerk types five new orders below the last one. The total doesn't change. What should the clerk look at first? *Choose one.*

- **A.** If Claude gets the same total in the chat
- **B.** If the five new amounts are typed correctly
- **C.** Which version of the sheet is the newest
- **D.** Which rows the total's formula adds up

**11.** A flower shop asks Claude for a memo about a supplier. Claude got only this list, made on 30 March.

```text
Order   Promised   Arrived
501     3 March    3 March
502     10 March   14 March
503     17 March   24 March
504     24 March   not yet
```

Which two sentences should be deleted from the memo? *Choose two.*

- **A.** "Two orders came late, by 4 and by 7 days."
- **B.** "Order 504 is now six days late."
- **C.** "Order 504 will arrive in early April."
- **D.** "The supplier has trouble with its vans."

**12.** Claude has used code to work out how many days late each of a water company's 300 bills is. The clerk can't read code. How can the clerk best find out if the code follows the right rule? *Choose one.*

- **A.** Work out a few bills by hand, with one paid early
- **B.** Look if all of the 300 results seem to be possible
- **C.** Let Claude run the code again on all of the 300 bills
- **D.** Ask Claude if the code follows the company's rule

**13.** Four people in a furniture shop want to change how they handle returned goods. They have loose ideas, no figures, and no agreement on the steps. Which should they ask Claude for first? *Choose one.*

- **A.** A whiteboard, to group the ideas and order the steps
- **B.** A one-page doc that tells the staff the new steps
- **C.** A sheet, to compare what each of the ideas would cost
- **D.** Five slides that show the manager the best idea

**14.** A bakery wants a poster for its window. Its colours and letters are saved in Claude. The owner wants to try two layouts, and to move the parts around. What should the owner ask Claude for? *Choose one.*

- **A.** One slide in the bakery's colours, as a picture
- **B.** A doc, with a big title and a photo on one page
- **C.** A text that tells a print shop what to make
- **D.** A design, with two versions next to each other

**15.** A lawyer has approved a long doc in Claude, except for one sentence. A clerk wants Claude to write this sentence again, and nothing else may change. What is the best way? *Choose one.*

- **A.** Copy the doc to a new chat, and ask for the change there
- **B.** Ask Claude in the chat for a better version of the doc
- **C.** Ask Claude in the chat to improve that section
- **D.** Select the sentence, and ask Claude to change it

**16.** On Monday, Claude makes slides about a shop's stock from a file in Google Drive. The staff change this file every day. The manager wants to show Thursday's stock on Thursday. What should happen before the meeting? *Choose one.*

- **A.** Claude reads the file again, and a person checks the new slides
- **B.** Nothing, as the slides came from the file and follow its changes
- **C.** A person checks the slides against the file as it was on Monday
- **D.** A person writes on the first slide that the figures are from Monday

**17.** A team makes its reports in a Claude project, each in a new thread. Every month, Claude rounds the figures, and someone has to put the exact ones back. What should the team change? *Choose one.*

- **A.** Add a rule on exact figures to the project's instructions
- **B.** Ask for exact figures in the thread of the last report
- **C.** Write a comment about exact figures on each finished report
- **D.** Give one person the job of correcting the figures each month

### Answers

<details>
<summary>Open the answers only after you have answered all seventeen</summary>

**1. B.** The sales file has already been compared with the invoices, line by line. So it is the source that Hela can trust, and it shows which total is wrong. (A) is right when nobody has checked the file. Here it repeats Monday's work. (C) gets one more claim from the app that made both totals. (D) makes the two agree, but both can then be wrong. Nothing shows that the doc is right. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables, "Check before you call it done"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/#check-before-you-call-it-done)

**2. B.** The file holds only sales, and Hela has checked every line of it. So the sheet's total is too high by 6,200 dinars, and a sale that is counted twice would explain this. (A) brings the right number, but the mistake stays in the sheet. The lines and the total would no longer agree. (C) was done on Monday, and all lines were right. It can't explain the difference. (D) is right when the returned tiles are in the same file, as minus amounts. Here they are in a file of their own, and Claude hasn't had it yet (constraint 1). *Domain 2: Output Evaluation and Quality Control. Read:* [Data, "How to trust a number"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/#how-to-trust-a-number)

**3. C.** The report must stay as it was in the bank's records (constraint 3). A PDF is a fixed copy, so it doesn't change when Hela goes on working on the slides. (A) suits a reader who works on the text with Hela. The bank only keeps the report. (B) is right when the bank should always see the newest state. Here the page behind the link could change later. (D) is also a copy, but it is made to be edited. A PDF is the usual form for something that must stay as it is. *Domain 3: Capability, Model, and Context Selection. Read:* [Build Something, "Artifact, file, connected app or website?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/#artifact-file-connected-app-or-website)

**4. A.** A shop can call about any of the 60 kinds (constraint 2), so all of them have to stay. Larger letters make the right line quick to find while the owner is on the phone. (B) is pleasant to read, but the owner couldn't find one kind of tile in it. (C) is right when the owner wants to choose which tiles to make. Here a shop may ask about a kind that was left out. (D) helps a customer to choose. The owner knows the tiles, and the pictures would make the list much longer. *Domain 1: Task Definition and Prompting. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**5. A.** The league doesn't allow a connection to Drive, because of the private data in it (constraint 1). An uploaded file is only a copy, and the scores change every week, so each week needs a new one. (B) is the best way for a file that changes often. But it needs a connection to Drive, and the league forbids it. (C) isn't made to hold data. It keeps notes in Claude's own words, and a score could get lost. (D) is enough for a file that never changes. Here the table would soon show old scores. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**6. C.** The treasurer types figures into the doc, and needs to change it. The chair writes remarks, but doesn't change the text. So each gets what the job needs, and no more. (A) gives both too little. The treasurer couldn't type the figures, and the chair couldn't write remarks. (B) is simple, but then the chair could change the text by mistake. (D) is right when the treasurer also only writes remarks. Here Adjoa would have to type the money figures. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/#share-it-and-save-a-copy)

**7. A.** The parents have the full table on paper in their hands. So the slide can make one point that everyone in the hall can read. (B) is right when the slides are the only place where parents can find their team. Here it repeats the paper. (C) takes long for 24 teams, and the parents can already read all of it on paper. (D) gives a quick picture of all teams, but 24 names on one slide stay too small for a hall. *Domain 2: Output Evaluation and Quality Control. Read:* [Slides, "Check it before you present it"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/#check-it-before-you-present-it)

**8. C.** The reports have been printed, and the shop takes no more changes (constraint 2). A copy doesn't follow the doc. A slip brings the right sum to everyone who reads the paper. (A) is honest and quick, but the paper goes home with the wrong sum on it. (B) is right before the shop prints. Now it comes three hours too late. (D) forgets that paper is a copy. The parents would read the wrong sum. *Domain 4: Workflow Design and Integration. Read:* [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/)

**9. A.** People in a meeting can't read paragraphs and listen at the same time. One point with its figure is quick to see, and the details stay in the memo. (B) makes each slide lighter, but the managers still get the whole memo to read in ten minutes. (C) makes the slides look better, but the paragraphs stay. (D) is right for the memo itself. On slides, it brings back the long text. *Domain 1: Task Definition and Prompting. Read:* [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)

**10. D.** A formula often stops at the old last row. Then new rows below it don't count, and the total stays the same. (A) gives a number to compare, but the cell in the sheet would stay wrong for the next order too. (B) is worth a look, but even an amount with a typing mistake would move the total. (C) helps when changes have been lost. Here the clerk can see the five orders in the sheet. *Domain 2: Output Evaluation and Quality Control. Read:* [Sheets, "Check it before you share it"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/#check-it-before-you-share-it)

**11. C, D.** The list says nothing about vans, and nothing about April. Claude has added a reason and a promise that its source doesn't give. (A) follows from the list: 10 to 14 March, and 17 to 24 March. (B) follows from the list too: promised for 24 March, and not there on 30 March. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables, "Check before you call it done"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/#check-before-you-call-it-done)

**12. A.** Code does the same thing for each bill, so a wrong rule makes the same kind of mistake again and again. A few bills worked out by hand show it, and a bill that was paid early tests a special case. (B) finds only the strange ones. A result that is one day too high still looks possible. (C) gives the same 300 numbers again. Code with a wrong rule is wrong in the same way each time. (D) may help to find a mistake, but a yes from Claude is a claim, not a check. *Domain 2: Output Evaluation and Quality Control. Read:* [Data, "How to trust a number"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/#how-to-trust-a-number)

**13. A.** The group is still thinking. On a whiteboard, everyone can add ideas and move them, until the steps are clear. A doc or slides can come after that. (B) is right when the steps are agreed. Now it would fix one version before the group has chosen. (C) is a good next step, but there are no figures to put in yet. (D) needs a best idea, and nobody has chosen one yet. *Domain 3: Capability, Model, and Context Selection. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**14. D.** Claude Design is made for things that people look at. It uses the saved colours and letters, shows several versions side by side, and lets the owner move each part. (A) can work for a simple sign. But a slide is part of a talk, and two layouts are easier to compare in a design. (B) is good for a text that people read. It isn't made for moving parts around on a page. (C) leaves the work to others, and the owner can't see or try a layout. *Domain 3: Capability, Model, and Context Selection. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**15. D.** When the clerk selects the words and clicks Ask Claude, Claude changes only those words. The approved text stays as it is. (A) makes a second version of an approved text, and people may mix up the two. (B) is a good way to make a big change. Here it could also change sentences that the lawyer has approved. (C) is closer, but the other sentences of the section could change too. *Domain 3: Capability, Model, and Context Selection. Read:* [Docs, "Change it"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/#change-it)

**16. A.** Slides show what Claude read when it made them. For Thursday's stock, Claude has to read the file on Thursday, and new figures need a new check. (B) would work if slides followed the file. But slides aren't linked to the file, so they keep the old numbers. (C) shows that Monday's figures were right, but the stock has changed since then. (D) is honest, and right when old figures are good enough. The manager wants Thursday's. *Domain 4: Workflow Design and Integration. Read:* [Slides, "Build it from a connected app"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/#build-it-from-a-connected-app)

**17. A.** Every new thread starts from the project's instructions. A rule that is written there once reaches all later reports. (B) reaches only that thread. Next month's report starts in a new one. (C) helps with the report that is there, but the next thread doesn't start from it. (D) finds the mistake each time, but it doesn't stop it. *Domain 5: Configuration and Knowledge Management. Read:* [Work in a project, "What is in a project?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#what-is-in-a-project)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 04 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-04: three deliverables` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/claude/` with `figures.csv` and a copy of each artifact: `aged-receivables.xlsx` (`aged-receivables.docx` on the free route), `overdue-memo.docx` and `monday-slides.pptx`
- [ ] Optional: `work/chatgpt/` with ChatGPT's files
- [ ] `work/my-checks.md`: every check and every change, with your result on each
- [ ] **Checked:** the figures tied to your own column sum and your step 03 total, the edges and one age checked by you, and each deliverable compared with the checked figures
- [ ] Your project instructions have the fourth rule: figures come from the checked file, exactly, with the file named
- [ ] `NOTES.md`: the name of each artifact and where its copy is, which reader each suits, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] Optional: `work/dashboard-note.md`
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

> 🎉 **Your first win.** When steps 1 to 4 have passed, about 14½ to 16½ hours in, Step 00 included, you have done something most people who use AI never do: you handed an AI a whole job, checked what came back against its sources instead of trusting it, and turned one set of checked figures into a sheet, a memo and slides for real readers. That skill is useful at work tomorrow, in any job. It is not a level or a certificate, just a good moment to notice how far you have come, and to tell someone. The first finish line, AI Work Practitioner, is at step 12 ([Three finish lines](../README.md#milestones-and-pacing)).

## References

- [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) and [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (Anthropic): how Claude makes sheets, documents and slides
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4 and 5

---

[← Step 03: Your First Whole Job](../step-03-first-whole-job/) · [Roadmap](../README.md#roadmap) · [Step 05: Behind the Screen: A Safe Desk for the Work →](../step-05-behind-the-screen/)
