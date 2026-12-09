# Step 02: One Job, Three Deliverables

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Turn one piece of receivables work into the three things a business actually uses: a spreadsheet, a document and a short deck. From Copperleaf's open invoices you make an aged receivables sheet, a one-page memo on the accounts most overdue, and five slides for the owner's Monday meeting, and you save each one where the team can find it.

> 🍃 **Copperleaf's ask:** Amira, Copperleaf's owner, asks every month how much customers owe and who is late. She wants one sheet she can sort, one page she can read, and slides she can show the bank.

> ⏱️ **About 6 to 8 hours**, including the reading. Good places to pause: after instruction 4, after instruction 6a, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/): what the apps can make, and in what form.
- [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/): where each deliverable ends up, and how to keep it.
- [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/): the aged receivables sheet.
- [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/): the one-page memo.
- [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/): the five slides.
- [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/): the pattern this step follows, and the book's version of this step.
- [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/): working with a table of data, and, under "Going further", a dashboard connected to practice data (paid plan): the book's place to connect a data source.
- [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/) and [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/): optional: two more forms a deliverable can take.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

In step 1 the AI gave you a table and a page of text. Real work arrives in other shapes: a spreadsheet someone sorts and filters, a document someone signs, slides someone presents. The apps can now make all three as real files. The skill is not "make slides". It is keeping one set of facts true in every shape: if the sheet says customers owe one amount and the slides say another, the bank stops trusting all of it.

An **aged receivables report** sorts what customers owe by how late it is. It is one of the first things an owner, an auditor or a bank asks for, so it is worth getting exactly right.

## What you will learn

- How to ask for a deliverable in the form its reader needs: a sheet, a document or a deck.
- How to make three deliverables from one set of figures, so they agree.
- Where each app saves what it makes, and how to keep it in your folder.
- How to check a deliverable's numbers against its sources, not against each other.
- Optional, on a paid plan: when a connector to your data beats uploading a file.

## What you will make

All in this step's `work/` folder:

- `work/claude/aged-receivables.xlsx`: every open invoice with its customer, due date, days overdue and age band, and a summary of totals by band and by customer
- `work/claude/overdue-memo.docx`: a one-page memo to Amira on the accounts most overdue, with what the policy says to do about each
- `work/claude/monday-slides.pptx`: five slides for Amira's Monday meeting
- `work/claude/figures.csv`: the checked figures every later step uses
- Optional: `work/chatgpt/`, the same files made in ChatGPT
- `work/my-checks.md`: Rosa's decisions on the eight payments that need a person, the three totals you worked out by hand, and whether all three deliverables agree
- Optional, on a paid plan: `work/dashboard-note.md`, on the same view built as a dashboard through a connector
- `work/memo-rounds.md`: the memo's review rounds with the Dr. Gilsdorf method, each with its grade, and the second AI's review
- `NOTES.md`: where Claude saved each file (and, if you used ChatGPT, how the two compared)

## Key concepts

- **Aged receivables:** what customers owe, sorted into age bands by how many days each invoice is past its due date.
- **Age band:** a range of days overdue, here: not yet due, 1 to 30 days, 31 to 60, 61 to 90 and over 90.
- **Days overdue:** the number of days from an invoice's due date to the report date. Copperleaf's report date is Monday 2 November 2026.
- **Deliverable:** a finished piece of work in the form its reader uses, such as a sheet, a document or a deck.
- **The Dr. Gilsdorf method:** improving a piece of work in many small rounds, by asking the best available AI to review and grade it out of 10 each time, and finishing with an independent review from a different AI.
- **Connector:** a link that lets the app read from another service, such as Google Drive, instead of a file you upload.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork and pull in GitHub Desktop, as in step 1. Then open your Claude project's main chat for this step.

**2. Check that Claude can make files.** In Claude Desktop, **Settings → Capabilities** must have file creation turned on (Step 00, A6). Without it, Claude can describe a spreadsheet but can't make one.

**3. Settle the figures first.** One set of figures, then three shapes. First, Rosa has read your step 01 summary and decided on the eight payments that need a person. Write her decisions in your own words in `work/my-checks.md`, under the heading "Rosa's decisions":

- **Apply three, as the files show:** PAY-9035's 50.49 to INV-4247 as a part payment (50.50 stays open); 281.05 of PAY-9036 to INV-4242, with the 120.00 extra held as unallocated (policy 8.1); and PAY-9038 to INV-4197 (1,395.69) and INV-4256 (1,442.92), as Westgate's remittance (`emails/04`) shows.
- **Hold the other five as unallocated:** Riverside's PAY-9037 until Ben confirms with the customer what it pays (you do that in step 07), and PAY-9039, PAY-9040, PAY-9041 and PAY-9042 until the customer is contacted (policy 8.2).

Then paste:

```text
I'm doing Step 02 of the bootcamp. First, settle the figures, and make no deliverables yet.

Start from copperleaf/invoices.csv (the ledger before last week's payments) and apply last week's payments using my checked matches in step-01-first-whole-job/work/claude/payment-matches.csv: apply the rows marked "matched" (with any correction I noted in step-01-first-whole-job/work/my-checks.md), and the three payments Rosa approved under "Rosa's decisions" in step-02-three-deliverables/work/my-checks.md, exactly as she approved them. Leave every other "needs a person" payment unapplied, and give me the total left unallocated.

Then, as of Monday 2 November 2026, list every invoice still open, with customer, invoice date, due date, amount still open, days overdue (2 November minus the due date) and age band: not yet due, 1-30, 31-60, 61-90, over 90. Keep disputed invoices out of the bands and show them on their own line.

Save it as step-02-three-deliverables/work/claude/figures.csv and tell me: the total still open, the total in each band, the disputed total, and the five customers who owe most. Don't change anything in the copperleaf folder. Never commit or push.
```

**4. Check the figures before anything else.** Do the first three checks in [Check it](#check-it) now. A mistake here would be copied into all three deliverables.

**5. Make the sheet.** Paste:

```text
Using only step-02-three-deliverables/work/claude/figures.csv, make an Excel workbook, step-02-three-deliverables/work/claude/aged-receivables.xlsx, with two sheets:
1. "Invoices": every row, with a filter on the header row, sorted by days overdue, oldest first.
2. "Summary": the total in each age band and the disputed total, using formulas that add up the Invoices sheet (not typed numbers), then one row per customer with its total and its oldest days overdue.
Tell me which cells hold the grand total.
```

**6. Make the memo.** Paste:

```text
Using the same figures and copperleaf/policies/credit-and-collections-policy.md, write a one-page Word memo to Amira, step-02-three-deliverables/work/claude/overdue-memo.docx. Cover: the total owed, how much is overdue, and the accounts with any invoice more than 30 days overdue. For each of those accounts, say what the policy's reminder schedule (section 5) and hold rule (section 4) call for now, citing the section. Recommend nothing the policy doesn't support, and mark anything that needs Rosa's or Amira's decision.
```

**6a. Improve the memo: the Dr. Gilsdorf method (about 45 minutes).** Good writing is rewritten, many times, in small steps. Zia Khan, who leads this bootcamp, learned this from Dr. Gilsdorf, a business communication professor at Arizona State University, and calls this way of working with AI the **Dr. Gilsdorf method**: ask the best model you have to review and grade your work out of 10, improve it a little, and repeat; then, as a last step, give it to a *different* AI for an independent review and bring that review back. Iteration is the key. The book describes it in [How the Panaversity team works, "How do we improve the work?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-improve-the-work). Try it on the memo:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/gilsdorf-method-dark.png">
  <img src="../assets/gilsdorf-method-light.png" alt="Start with your draft. Ask the best AI you have to run the checks, such as every figure matching its source, and grade the work out of 10. Improve it in one small step, then check and grade again, and repeat until every check passes and the grade reaches 9.5. Then give the work to a different AI for an independent review, without the first AI's grades, paste that review back into your first AI, fix what is right and run the checks again. You check the facts and read every change before you commit it. A failed check always outweighs a grade." width="100%">
</picture>

1. **Round 1: review and grade.** Paste:

   ```text
   Review step-02-three-deliverables/work/claude/overdue-memo.docx as Amira, Copperleaf's owner, would read it. Grade it out of 10, and list the three changes that would raise the grade most, in order. Don't change the memo yet. Save the grade and the list as "Round 1" in step-02-three-deliverables/work/memo-rounds.md.
   ```

2. **Improve in a small step.** Read the list, decide which changes you agree with, and ask for only those: `Make changes 1 and 2 from Round 1, and nothing else. Keep every figure exactly as it is in figures.csv.`
3. **Rounds 2 and 3.** Ask for the review and grade again (`Same review, as "Round 2"`), and improve again. Stop when the grade stops rising, or after three rounds.
4. **A second AI's review.** If you have Codex, OpenAI's agent app, open your bootcamp folder in it, point it to the memo and `figures.csv`, and add `Review only. Don't change any files.` to the prompt below. Otherwise, in ChatGPT, attach the memo and `figures.csv`. With neither, use a fresh Claude chat that has never seen the memo: an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), with the same two files attached. A different AI notices more, but a fresh chat is still independent of the one that wrote the memo. Then paste:

   ```text
   Review this memo for Copperleaf's owner. Grade it out of 10 and list what would most improve it. Say if any figure doesn't match figures.csv.
   ```

   Copy the answer into `memo-rounds.md` as "Second AI" (or "Fresh Claude chat"), then paste it back into your Claude thread: `Here is an independent review from another AI. Which points do you agree with, and which not? Make only the ones I approve:` followed by the points you approve.
5. **Record it.** In `memo-rounds.md`, keep the grade from each round in a short table.

> ⚠️ **A grade is an opinion, not a check.** An AI can give a 9 to a memo with a wrong number in it, and two AIs can disagree. The method makes writing clearer; it doesn't make facts true. You still check every figure yourself (instruction 9). And only share work with another AI company when you are allowed to: Copperleaf's files are made up, but at your own job, confidential content stays with the tools your organization has approved.

**7. Make the slides.** Paste:

```text
Using the same figures, make five slides for Amira's Monday meeting, step-02-three-deliverables/work/claude/monday-slides.pptx: 1) title and report date, 2) total owed and how much is overdue, 3) a bar chart of the age bands, 4) the five largest balances, 5) what needs a decision this week. Every number must come from figures.csv. Put the source file and date in a small footer on slides 2 to 5.
```

**8. Open all three.** Open each file from your folder in its app (Excel, Numbers or Google Sheets for the sheet; Word or Pages for the memo; PowerPoint or Keynote for the slides). If a file won't open, tell Claude which one and what you saw.

**9. Check them.** Do the rest of [Check it](#check-it), and write your results in `work/my-checks.md`.

**10. Optional, on a paid plan: a connector.** Copy the `copperleaf` folder's CSV files into a folder in your own Google Drive. In Claude, connect Google Drive (**Settings → Plugins**), and ask for the same summary as a dashboard that reads from that Drive folder, following the book's [Data, "Going further"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/). In `work/dashboard-note.md`, write when a connector beats an upload (for example, data that changes every week) and when it doesn't (a one-off job, or data that must not leave your computer).

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `copperleaf/invoices.csv`, `copperleaf/policies/credit-and-collections-policy.md` and your checked `step-01-first-whole-job/work/claude/payment-matches.csv` (or your `work/chatgpt/` copy, if you work only in ChatGPT).
2. Paste the prompts from instructions 3, 5, 6 and 7 in turn, changing `work/claude/` to `work/chatgpt/` and asking for each file to download.
3. Download the files into `work/chatgpt/`, open each one, and run the same checks.
4. In `NOTES.md`, compare: did both apps get the same band totals? Which made the better sheet, memo and slides, and why? Where did each app save the files before you downloaded them?

> 💡 Working only in ChatGPT? Later steps read files you made here, such as `step-02-three-deliverables/work/claude/figures.csv`. Wherever a step names a file in a `work/claude/` folder, use your copy in the matching `work/chatgpt/` folder instead (and the other way round if you work only in Claude).

## Check it

- [ ] **The grand total, by hand.** In `figures.csv`, add up the open amounts yourself. It must equal the total Claude reported in instruction 3, and the grand total in the sheet.
- [ ] **Three ages, by hand.** Pick three invoices: one not yet due, one in 1 to 30 days and one of the oldest. Work out each one's days overdue yourself from its due date to 2 November 2026, and check its band.
- [ ] **The payments really were applied.** Pick two invoices that a matched payment paid last week. Neither should appear as open.
- [ ] **The disputed invoice is on its own line,** and is not counted as overdue in the bands.
- [ ] **The sheet uses formulas.** Click a band total on the Summary sheet. The formula bar shows a formula, not a typed number.
- [ ] **All three agree.** The total owed and the overdue total are the same in the sheet, the memo and the slides.
- [ ] **Every policy claim in the memo is right.** Open the policy at each section the memo cites and check it says that.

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

The overdue total (1 to 90 days) is **17,765.64**. If your total is **40,048.40**, the run applied only the exact matches and left out Rosa's decisions; if it is 36,382.79, it applied Riverside's payment, which nobody has confirmed yet. The sheet, the memo and the slides must all show the same figures.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Fifteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all fifteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A sales director wants the quarter's pipeline as something she can sort and filter, plus a one-page note for the board. Which pair of deliverables fits each reader? *Choose one.*

- **A.** A sorted table in a long chat reply, which both readers can copy from
- **B.** One slide deck for both, with the detailed figures in an appendix
- **C.** A spreadsheet for the director and a short document for the board
- **D.** A document for the director and a spreadsheet the board can filter

**2.** Claude builds an aged receivables sheet and a memo from it. The memo says 12,400 is over 90 days overdue; the sheet's over-90 column totals 11,900. What should the reviewer do? *Choose one.*

- **A.** Trust the memo: it was written after the sheet was checked
- **B.** Change the sheet's column to 12,400, so the memo and the sheet agree
- **C.** Ask Claude which figure is right and fix the other one to match
- **D.** Recompute the over-90 total from the invoices; fix the wrong one

**3.** After a long session, an analyst's chart exists only inside the chat. Next week she can't find it. What would have prevented this? *Choose one.*

- **A.** Taking a screenshot of the chart before closing the chat window
- **B.** Saving the chart as a file in her project folder before she finished
- **C.** Asking Claude to remember the chart so it can show it again next week
- **D.** Building the chart with a more capable model so it is saved automatically

**4.** A team wants Claude to answer questions from sales figures that live in a shared Google Drive folder and change daily. What is the better approach? *Choose one.*

- **A.** Connect the Drive folder, so Claude reads the current files each time
- **B.** Upload the files to a project once, so every chat can read them
- **C.** Download the files and upload them to each new chat every morning
- **D.** Save the key figures to memory and update them at the end of each week

**5.** A finance team wants an aged-debt report its CFO can filter and its board can skim. Which request asks for the right deliverables? *Choose one.*

- **A.** "Write a full aged-debt report that suits both the CFO and the board."
- **B.** "Make a sheet with age bands for the CFO and a one-page memo for the board."
- **C.** "Make a slide deck on aged debt, with detail slides the CFO can study closely."
- **D.** "Summarise aged debt in chat, with a table the CFO can copy into a spreadsheet."

**6.** Claude's five-slide deck repeats the memo word for word. The audience is a busy board. What should change? *Choose one.*

- **A.** Switch to a cleaner template so the slides look less like the memo
- **B.** Add more slides, so each paragraph of the memo gets its own slide and space
- **C.** Brief the slides for the board: one point each, figures matching the sheet
- **D.** Remove the figures from the slides so the board can focus on the main message

**7.** An analyst asks Claude to compute days overdue for 300 invoices. What makes the result trustworthy? *Choose one.*

- **A.** Claude computes them with code in a sheet, and she spot-checks a few
- **B.** Claude works them out in its reply and lists the dates for each invoice
- **C.** She trusts the totals row: the sheet's formulas were built by Claude
- **D.** She asks Claude to check its answers twice and review where they differ

**8.** A memo built from a sheet says the total overdue is 18,000; the sheet says 17,800. Which TWO steps are right? *Choose two.*

- **A.** Recompute the total from the source data
- **B.** Ask Claude which of the two figures is correct
- **C.** Change the memo to 17,800 to match the sheet
- **D.** Fix whichever is wrong, then check the other figures they share

**9.** A user wants Claude to read figures from a spreadsheet that updates hourly in her company's drive, without uploading it each time. What does she need? *Choose one.*

- **A.** A bigger context window, so the whole sheet fits in one chat
- **B.** A connector to that drive, so Claude reads the current file
- **C.** Memory turned on, so Claude keeps the figures between chats
- **D.** A project with the sheet uploaded once as project knowledge

**10.** A memo for the board is ready. Which question best tests whether it is fit for its reader? *Choose one.*

- **A.** Does it include every figure from the sheet, so nothing is left out?
- **B.** Does it follow the company's memo template and house style?
- **C.** Is it at least two pages, so the board sees the full analysis?
- **D.** Can a board member find the decision and key figure in a minute?

**11.** A school office wants a printable one-page notice for parents, in the school's own colors and fonts. Which approach fits best? *Choose one.*

- **A.** A whiteboard, so the office staff can group their ideas before deciding anything
- **B.** A spreadsheet with the notice text in its cells and the school colors applied
- **C.** A long chat answer that describes the layout, for a designer to build later on
- **D.** Claude Design, using the saved brand, then a check at real size of every word

**12.** A team has an approved poster in Claude Design and wants to try a very different layout. What should it do first? *Choose one.*

- **A.** Nothing: Design keeps every earlier version, so the team can restore one later
- **B.** Export a PDF copy, because Design doesn't keep old versions of a design yet
- **C.** Leave a comment on the canvas with Send to Claude unticked, as a saved marker
- **D.** Ask Claude to remember the approved layout in memory before it changes it

**13.** A team is choosing between three ways to run a new returns process and has only rough notes. Which tool fits this stage? *Choose one.*

- **A.** A slide deck for the managers, so the decision can be presented right away
- **B.** A spreadsheet that totals the cost of each option from the team's estimates
- **C.** A whiteboard, to group the ideas, order the steps and show what depends on what
- **D.** A printable one-page design that shows the chosen option to every member of staff

**14.** A team asks Claude what is missing from its whiteboard, and Claude adds six new risks. What should the team do next? *Choose one.*

- **A.** Decide for each of Claude's ideas whether to keep, change or remove it
- **B.** Keep all six of them, since Claude adds ideas to the board only when asked
- **C.** Delete the board and start the plan again from scratch in a doc
- **D.** Ask Claude to label its own ideas as reviewed, then carry on

**15.** An analyst asks Claude for a spreadsheet, but it answers only with text in the chat. Which setting should she check first? *Choose one.*

- **A.** That memory is turned on, so Claude remembers it can make files for her
- **B.** That the chat isn't incognito, since incognito chats can't produce files
- **C.** That Create and edit files is turned on in Settings, under Capabilities
- **D.** That Research is turned on, so Claude can look up how to build a sheet

### Answers

<details>
<summary>Open the answers only after you have answered all fifteen</summary>

**1. C.** Pick the form the next reader uses: a sheet for someone who sorts and filters, a document for a board that reads a note. One form for both (A, B) or the forms swapped (D) ignores the readers. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**2. D.** When two outputs disagree, go back to the source and recompute, then fix the one that's wrong. Trusting the later one (A), forcing a match (B) or asking the AI (C) guesses instead of checking. *Domain 2: Output Evaluation and Quality Control. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**3. B.** Know where your work is saved and keep it somewhere lasting. A screenshot (A) isn't a usable chart, memory (C) isn't a file store, and the model (D) doesn't change where output lives. *Domain 5: Configuration and Knowledge Management. Read:* [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/)

**4. A.** A connector lets Claude read the live source instead of a copy. A one-time upload (B) goes stale as the figures change, daily uploads (C) are slow and drift, and memory (D) isn't for data. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**5. B.** Name each deliverable for its reader. One report for both (A), slides (C) or a chat table (D) fit neither a CFO who filters nor a board that skims. *Domain 1: Task Definition and Prompting. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**6. C.** Brief the output for its reader and keep the figures consistent with the source. A template (A) changes looks, more slides (B) keep the copying, and dropping the figures (D) removes what the board needs. *Domain 1: Task Definition and Prompting. Read:* [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)

**7. A.** Use code for exact figures and spot-check against the source. Working in a reply (B) is estimation, and an unchecked totals row (C) or Claude checking itself twice (D) is no evidence. *Domain 3: Capability, Model, and Context Selection. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**8. A, D.** Recompute and fix, then compare the other facts the outputs share. Asking the AI (B) isn't a check, and matching the memo to the sheet (C) assumes the sheet is right. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**9. B.** A connector lets Claude read the live source. A context window (A) and memory (C) don't reach the drive, and a one-time upload (D) is stale within the hour. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**10. D.** Fit for purpose means the reader can use it. Every figure (A) or a longer memo (C) buries the point, and a template (B) is form, not fitness. *Domain 2: Output Evaluation and Quality Control. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)

**11. D.** Claude Design makes things people look at, such as posters and handouts, and uses a saved design system for the brand; you still check it at real size and read every word. A whiteboard (A) is for thinking before the answer is known, a sheet (B) is for figures, and a description (C) isn't the notice. *Domain 3: Capability, Model, and Context Selection. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**12. B.** Design does not keep old versions yet, so save a PDF before a big change; to go back, you redo the changes. A (version history) is wrong, a comment (C) saves nothing of the layout, and memory (D) is not a copy of the design. *Domain 4: Workflow Design and Integration. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**13. C.** A whiteboard is for thinking before the final answer is known: grouping ideas, ordering steps and drawing dependencies. When the plan is clear, turn the board into a doc or a deck. Slides (A) and a design (D) present an answer not yet reached, and a sheet (B) handles figures, not the options' shape. *Domain 3: Capability, Model, and Context Selection. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**14. A.** On the board, Claude's ideas look just like the team's, so a person decides on each one. Keeping them all (B) trusts them unchecked, starting over (C) loses the team's work, and Claude labelling its own ideas (D) is not a review. *Domain 2: Output Evaluation and Quality Control. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**15. C.** Making files and artifacts needs Create and edit files turned on under Settings, Capabilities (on Team and Enterprise plans, an owner turns it on). Memory (A), incognito (B) and Research (D) don't decide whether Claude can create a file. *Domain 3: Capability, Model, and Context Selection. Read:* [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-02: three deliverables` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-02-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/claude/` with `figures.csv`, `aged-receivables.xlsx`, `overdue-memo.docx` and `monday-slides.pptx`
- [ ] Optional: `work/chatgpt/` with ChatGPT's files
- [ ] `work/my-checks.md` with your three hand-worked totals and the result of every check
- [ ] **Checked:** the grand total and three ages worked out by you, and the same figures in all three deliverables
- [ ] `work/memo-rounds.md`: at least two rounds, each with its grade, and a second AI's review
- [ ] `NOTES.md`: how the apps compared (if you did the optional ChatGPT part), and where each saved its files
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] Optional: `work/dashboard-note.md`
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-02-done` and pushed

## References

- [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) and [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (Anthropic): how Claude makes sheets, documents and slides
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4 and 5

---

[← Step 01: Your First Whole Job](../step-01-first-whole-job/) · [Roadmap](../README.md#roadmap) · [Step 03: Behind the Screen: A Safe Desk for the Work →](../step-03-behind-the-screen/)
