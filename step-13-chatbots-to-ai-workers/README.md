# Step 13: From Chatbots to AI Workers

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 13` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

See Copperleaf's receivables work the way Part I of the book sees it. You place each receivables job on the ladder of interaction, from a single answer to a role held every week, then write five short briefs for jobs on the ladder, run each one, check it, and hand one real task off to run on its own in your app.

> 🍃 **Copperleaf's ask:** Amira keeps reading that AI agents will run whole departments. She wants to know which of Copperleaf's receivables jobs an AI can really take today, and which it can't.

> ⏱️ **About 5 to 6 hours**, including the reading. Good places to pause: after instruction 2, after instruction 4, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Each of the five briefs in instruction 3 is a good stopping point too.

> ⭐ **Core path: about 2 to 3½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instructions marked ➕ (4 and 6), and do everything else. Read [1.1 The ladder of interaction](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 7.** In class: instructions 1 to 3 and 5. At home: instruction 7, the must-read lesson, the Check yourself round, the practice questions. Skip the ➕ instructions ([class 7 workspace](../docs/classes/class-07.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🆓 **On the free route:** you have no cloud project, so skip what instruction 5 marks *cloud run only* (the push and the branch review). Hand the task off by giving the complete instruction to a fresh ordinary chat with no other context, save its result yourself, and mark it **simulated: not run unattended**.

> 🎯 **The AI skill in this step:** telling a single answer from a delegated job and from a role held every week, and writing a short brief for each. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [1.1 The ladder of interaction](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/): the ladder you place Copperleaf's jobs on.
- [1.2 The same text box, a different destination](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/same-text-box/): why one request can be a chat, a task or a role.
- [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/): what a tool call is, where it runs, and what that place decides about a job.
- [1.4 Continuity, execution and persistence](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/continuity-execution-persistence/): what separates a chat from a worker.
- [1.5 Hand off a task in your own app](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/both-ai-vendors/): the hand-off you do in this step.
- [1.6 The paradigm and the products](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/paradigm-and-products/): reading a product announcement for Amira.
- [Lab 1: a real job, checked](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Part I of the book is about one change: the same text box now leads either to an answer or to work. On the **ladder of interaction**, each rung up (from a search, to a chat, to a task, to an AI Worker that holds a role) does more for you and needs more control. Three ideas separate a chat from a worker, and a manager must keep them apart: **continuity** (does the work carry on over time?), the **execution environment** (where does the work actually run?) and **persistence** (where is the result kept, so it is still there next week?).

Amira's question is the right one. Some of Copperleaf's work is ready to hand off today; some isn't, because it needs a judgment, an authority or a check that only a person can give. Placing each job on the ladder, and testing a few, gives her a real answer instead of a headline.

## What you will learn

- The four rungs of the ladder, and why each rung up needs more control.
- Continuity, execution and persistence: what each means and why a manager keeps them apart.
- Where each job runs, what that place decides, and where its result is kept.
- How to hand a task off so it runs without you, and check what survived.
- Four questions to ask of any product announcement.

## What you will make

- `work/ladder.md`: Copperleaf's receivables jobs placed on the ladder, each with what it would need to move up
- `work/briefs/`: five short briefs, one per job, each with its result (your checks go in `work/my-checks.md`)
- `work/where-it-lives.md`: where each job ran, what it could reach, what left your computer and where each result is kept, checked the next day
- `work/hand-off.md`: one task handed off to run on its own, and what came back
- `work/announcement-for-amira.md`: one product announcement read with the book's four questions
- `NOTES.md`: how the two apps compared (if you did the optional ChatGPT part), and your answer to Amira's question
- the checker's report on the hand-off, beside its result, unedited, with Claude's review beside it

## Key concepts

- **Ladder of interaction:** search, chat, task and AI Worker: four rungs, each doing more and needing more control.
- **Continuity:** whether work carries on across time, beyond one conversation.
- **Tool call:** the model's request for an action, such as opening a file, which a piece of software carries out.
- **Agent loop:** one tool call after another, where each result helps the AI choose the next step, until the loop stops.
- **Execution environment:** where the work actually runs: your computer, or a borrowed desk in the cloud.
- **Persistence:** where a result is kept so that it is still there later.
- **Hand-off:** giving a task to the app to run on its own, and coming back for the result.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them: quote the line (rule 1), a job report opens with its control totals (rule 3), figures come from the checked file, exactly (rule 4), and the work only drafts (rule 5). Log every check as you go: type `Log:` in your Step 13 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 13 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 13". In it, copy step-13-chatbots-to-ai-workers/start/my-checks.md to step-13-chatbots-to-ai-workers/work/my-checks.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Place the jobs on the ladder.** Paste:

```text
I'm doing Step 13 of the bootcamp. List Copperleaf's receivables jobs as you understand them from the copperleaf folder and the policy (for example: answering "what is our payment term?", matching payments, the aged report, drafting reminders, deciding a hold, the month-end report, handling a dispute, answering a customer email). For each, say which rung of the book's ladder of interaction it belongs on today (chapter 1.1), and what would have to be true for it to move one rung up. Save it as step-13-chatbots-to-ai-workers/work/ladder.md. Mark any job that needs a person's decision under the policy, quoting the policy line that says so.
```

You don't check every row. Check the edges: the job you are least sure of, against chapter 1.1's description of its rung, and two jobs marked "needs a person", by finding each quoted line in the policy with Ctrl+F (Cmd+F on a Mac). `Log:` all three.

**3. Five briefs.** Make the folder `work/briefs/`. For each job below, paste the brief, let it run, then paste the check prompt. Save each brief and its result in its own file, `work/briefs/01-....md` to `05-....md`.

1. *A question:*

   ```text
   From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
   ```

2. *A sheet for Ben:*

   ```text
   From step-04-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
   ```

3. *What falls due this week:*

   ```text
   From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
   ```

4. *Match a remittance:*

   ```text
   Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
   ```

5. *A note for Rosa:*

   ```text
   Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.
   ```

The check prompt, after each one:

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

A check prompt is the AI marking its own work, so then check each result yourself, with a tool or a figure you already trust, and `Log:` each one:

- **Brief 1:** open `customers.csv` in your spreadsheet and sum the credit limit column with one formula.
- **Brief 2:** the sheet's overdue total and customer count must match what you checked in step 04. Don't re-add the rows.
- **Brief 3:** the edges of the week. Is an invoice due on Monday 2 or Friday 6 November in or out? If an invoice was part paid, Ctrl+F its number in `copperleaf/payments-week-44.csv`: is the amount listed what is left?
- **Brief 4:** Ctrl+F the payment in `payments-week-44.csv` and each invoice number in the email. Do the invoice amounts add up to the payment, to the cent?
- **Brief 5:** every figure in the note is one of the four results you just checked, and nothing else.

**➕ 4. Where did each job run, and where does its result live?** Paste:

```text
Make step-13-chatbots-to-ai-workers/work/where-it-lives.md: for each of the five briefs, where the work ran (this computer, or somewhere else), what it could reach there, whose account or permission it used, what left my computer, and where its result is kept now (a file in my folder, only in this chat, or a download). Where you can't tell, write "not sure" instead of guessing. Say what would be lost if I deleted this thread.
```

Check one row yourself against [What does the place decide?](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/#what-does-the-place-decide) in lesson 1.3. A file can stay in your folder while what Claude read from it still goes to the model in the cloud. Does the row say so?

Tomorrow, in the main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and give it only `What did we find in the five briefs yesterday?` Then check what survived: the files, or the chat? Back in your Step 13 thread, `Log:` what you found.

**5. Hand off one task.** Choose brief 3 ("what falls due this week") and hand it off so it runs without you watching, as a scheduled task in your cloud project, `learn-ai-at-work-cloud`, which you set up in [step 7](../step-07-overnight-client-job/README.md):

1. *Cloud run only.* In GitHub Desktop, commit what you have made so far in this step and click **Push origin**. A cloud run starts from a copy of your fork, so its branch then starts from the same files you have.
2. In the cloud project's main chat, ask for a scheduled task that runs once, at a time you choose. Start your request the way step 7's prompt starts, so that the task is created inside the project. Write its instruction so it is complete on its own. Tell it to save its result as `step-13-chatbots-to-ai-workers/work/hand-off-result.md`, to send nothing, and to commit its work to a new branch and push that branch, without pushing to `main`, merging or opening a pull request.
3. Close the app or step away.
4. *Cloud run only.* When it is done, review the run's branch in GitHub Desktop before you keep it, then merge it into `main` ([Finding things in the apps](../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) shows how).

Ask a thread to use the [work-checker skill](../docs/work-checker.md) to run `compare` on the result and brief 3's checked result, matched on invoice number and amount, and save the report beside the result. Look into every exception, and `Log:` the comparison. Then, in your Step 13 thread, paste:

```text
Write step-13-chatbots-to-ai-workers/work/hand-off.md from what I tell you: ask me how I handed it off, where it ran, how long it took and whether its result matched brief 3, one at a time, and write my words.
```

**➕ 6. Read a product announcement.** Find one recent announcement from Anthropic or OpenAI about agents or AI that "does work for you". Not sure where to look? As of December 2026, the two companies ship the same **three layers** of product (not the three layers of protection from step 05): **chat** (ChatGPT and Claude: they answer, run tasks on a cloud computer or, in the desktop apps, on folders on your own computer, hand back artifacts such as documents and slides, and keep your work in Projects), **proactive** ([Dots](https://openai.com/index/introducing-dots/) and [Claude Duet](https://claude.com/product/claude-duet): it comes to you first, within standing rules you set) and **hands-on** ([Skydive](https://openai.com/index/meet-skydive/) and [Claude in Chrome](https://claude.com/chrome): it works your computer or browser for you, signed in as you). Any product in the proactive or hands-on layer makes a good announcement to read. Chapter 1.6 applies the four questions to all three layers. Watch question 3 most: a hands-on tool acts **as you**, while the AI Worker you manage acts **as itself**, with its own identity, written limits and a named owner. Paste its link and:

```text
Read this announcement with the four questions in chapter 1.6 of The AI Agent Factory, and write step-13-chatbots-to-ai-workers/work/announcement-for-amira.md: half a page for Copperleaf's owner on what is lasting, what is this product today, what it would and wouldn't change for Copperleaf's receivables work, and the date of the announcement. After every claim about the announcement, quote the sentence it comes from.
```

Open the announcement and find each quoted sentence with Ctrl+F. A claim whose sentence you can't find comes out of the note. `Log:` how many you found.

<img src="../assets/three-layers-of-ai.png" alt="The Three Layers of AI Products, and the Next One. Layer 1, Chat (ChatGPT, Claude): it answers, runs tasks on a cloud computer or on your own files through the desktop app, and hands back artifacts; you start the work. Layer 2, Proactive (OpenAI Dots, Claude Duet): it comes to you first; you set standing rules and approve what matters. Layer 3, Hands-on (OpenAI Skydive, Claude in Chrome): it works a computer or browser for you, signed in as you; you approve the actions that matter. Layer 4, Physical, a dashed forecast for 2027 (Anthropic's Model Hardware Standard, in research preview): it senses and acts in the physical world; you set the limits, and only a person can restart a machine after a stop. Each layer lists the book chapters and Panaversity bootcamps that teach it. Along the bottom: in every layer, people set the limits, AI acts within them, and people stay accountable." width="100%">

**7. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-13-chatbots-to-ai-workers/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. My answer to Amira: which of Copperleaf's jobs an AI can take today, and which it can't, and why.
2. One prompt I changed before pasting it, and why.
3. If I repeated the briefs in ChatGPT: how the two apps compared, and where their results live.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach the files the five briefs use, and run each brief and its check prompt. Save ChatGPT's results as `work/briefs/chatgpt-01.md` to `chatgpt-05.md` (download the sheet).
2. Hand off one task in ChatGPT as well, with its scheduled tasks or its agent, if your plan has one ([1.5](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/both-ai-vendors/) shows how), and note where it ran and where its result was kept.
3. Compare the two apps on each brief, and on where their results live; instruction 7 records it in `NOTES.md`.

## Check it

- [ ] **The ladder's edges are checked:** the job you were least sure of against chapter 1.1, and two "needs a person" lines found in the policy with Ctrl+F.
- [ ] **Every brief was checked twice:** by the check prompt, and by you with a tool or a figure you already trust (a spreadsheet sum, step 04's overdue total, the week's edges, the payment row), each logged in `my-checks.md`.
- [ ] **Brief 4 adds up.** The two invoices in the remittance add up to the payment, to the cent.
- [ ] **You checked what survived** in a fresh thread the next day.
- [ ] **The hand-off sent nothing** and changed nothing but its result file.
- [ ] **The announcement note is true to the announcement,** every quoted sentence found by you, and dated.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

For the briefs with one right answer: the credit limits in `customers.csv` add up to **198,500**; the overdue sheet matches step 04 (**17,765.64** across eight customers); the invoices due from 2 to 6 November are INV-4247 (**50.50** left after its part payment) and INV-4251 (**818.52**), **869.02** in all; and the Westgate remittance covers INV-4197 and INV-4256, **2,838.61**.

</details>

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Name four jobs from Copperleaf, one at a time, and ask me where each belongs on the ladder. Then ask me why more freedom isn't always better. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-13.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 13 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all twelve on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 13.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 13.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: The thirty-day list

> An insurance broker in Cluj looks after the policies of 900 small companies. A policy is a contract with an insurer, mostly for one year.
>
> Ioana set up an AI task in the cloud. Every night at 2 a.m., it reads the table of policies on the firm's cloud drive, and lists the policies that end within 30 days. The table has no names of persons in it, and new policies enter it only on the first working day of a month. The list arrives in the task's conversation, in Ioana's account.
>
> Three advisers work in this table all day, and phone the companies whose policies end soon. In November, new clients send in old contracts, some with 300 pages. They land in a folder on the cloud drive. One or two come nearly every day, often after 6 p.m., when Ioana has gone home.
>
> **Constraints**
>
> 1. The advisers start at 8 a.m. They can open the cloud drive, but not Ioana's account, and have no AI account of their own.
> 2. The office computers are switched off from 6 p.m. to 8 a.m.
> 3. The task at 2 a.m. may read everything on the cloud drive. It may write only in one column of the table of policies.

**1.** The advisers want the list each morning without asking Ioana. Where should the task put it from now on? *Choose one.*

- **A.** In a shared folder on the cloud drive, as a new file
- **B.** In the table of policies, as a mark beside each one
- **C.** In the task's conversation, as it does today
- **D.** In a folder on the advisers' office computer

**2.** Ioana will be on holiday from 9 to 15 November. The account is locked for these seven days, so the task can't run. How do the advisers get what they need? *Choose one.*

- **A.** The advisers go on with the marks from the last normal run
- **B.** One adviser gets the password to Ioana's account for the week
- **C.** The last run before the holiday covers the next 37 days
- **D.** One adviser runs the saved instructions in their own account

**3.** Before the first phone call to a new client, an adviser needs a list of the gaps in the old contract. How should Ioana set this up? *Choose one.*

- **A.** As a single task, which Ioana hands over for a contract
- **B.** As a second task that runs each night, with its own brief
- **C.** As a chat, in which the adviser asks about the contract
- **D.** As a new line in the instructions of the task at 2 a.m.

#### Case 2: Orders on a website

> A dental group in Medellin has five clinics. Each week they type their stock into a sheet on the cloud drive. Four clinics do this late on Wednesday, up to midnight. The fifth does it on Thursday, between 7 and 7:30 a.m. Then Mariela orders what is missing on a supplier's website. The website has no connection for other software, so somebody must sign in and click.
>
> Two AI tools could help. The browser tool works on Mariela's computer, with the logins of the browser that it uses. The cloud tool runs at any hour, also on a schedule. It reaches the cloud drive, and any app that has a connection. It needs five minutes to list the missing goods.
>
> Mariela's usual browser is also signed in to the patients' records.
>
> An order that is sent twice counts as two orders. The website lists new orders only the next morning. The supplier's staff see them at once, and answer the phone all day. What is ordered by noon on Thursday arrives on Friday.
>
> **Constraints**
>
> 1. Patients' records must be out of reach for every AI tool.
> 2. Mariela approves each order before it goes to the supplier.
> 3. Mariela's computer is on from 8 a.m. to 5 p.m.

**4.** Which tool should place the order with the supplier, and how? *Choose one.*

- **A.** The cloud tool, with the login to the supplier's website in its brief
- **B.** The cloud tool, through a connection to the supplier's website
- **C.** The browser tool, in the browser that Mariela uses every day
- **D.** The browser tool, in a second browser only for this supplier

**5.** Mariela wants to find the list of missing goods ready at 8 a.m. on Thursday. How should it be made? *Choose one.*

- **A.** By the cloud tool, on Wednesday at 10 p.m.
- **B.** By the cloud tool, on Thursday at 7:40 a.m.
- **C.** By the cloud tool, on Thursday at 6 a.m.
- **D.** By the browser tool, on Thursday at 7:40 a.m.

**6.** On Thursday at 10 a.m., Mariela approves an order. The tool clicks "Send", and the page stops with no answer. What should Mariela do first? *Choose one.*

- **A.** Phone the supplier, and ask if the order is there
- **B.** Let the tool click "Send" on the page once more
- **C.** Ask the tool if the order was sent or not
- **D.** Look for the order in the list on the website

#### Single questions

**7.** A task worked through the night on a list of 212 shop addresses. The new list has 212 rows. Its message says, "Done. All addresses are now correct." What shows best if this is true? *Choose one.*

- **A.** Check that each row has a street, a house number and a town in it
- **B.** Compare some addresses in the new list with the shops' own letters
- **C.** Read the message to the end, and look at the steps that it describes
- **D.** Ask the task to go through its list again, and to report any mistake

**8.** A firm's rule says that tenants' names may not go to an AI service. A manager connects a folder of rental contracts to an AI app and says, "That's fine, the files stay on our computer." Which reply is right? *Choose one.*

- **A.** "What the AI reads usually goes to the cloud, so take the names out."
- **B.** "That's right, if we delete the conversation on the day the work is finished."
- **C.** "We should put the folder on a cloud drive with a password before we start."
- **D.** "That's right, because the app opens the files on our computer and copies none."

**9.** A company announces an AI that "works alone for your team". A team leader must say what it would mean for the team's control. Which two questions should they ask first? *Choose two.*

- **A.** Where are its results kept when a run has ended?
- **B.** Whose account does it use when it does something?
- **C.** How many teams like this one use it already?
- **D.** How much better is it than the version before it?

**10.** A clerk attaches 15 contracts, types "Can you help with these?", and gets one friendly paragraph. The clerk had hoped for a table of end dates, and says, "This app is too weak." What should change first? *Choose one.*

- **A.** The request, so that it names the table and what goes in it
- **B.** The model, so that a stronger one works out what is needed
- **C.** The files, so that all of the contracts are in one document
- **D.** The plan, so that the app has more features for documents

**11.** The same words, "Add up this month's orders", go to a chat and to a nightly task. The chat gives the right sum. The task gives the sum of last month. Where should the team look first? *Choose one.*

- **A.** At the model that each of the two was using
- **B.** At the time that each of them had for the work
- **C.** At the wording, which may need more detail
- **D.** At the file that each of the two could open

**12.** A cloud task handed back a report. The report mentions a table of details, which the task made but never handed over. Its machine has been cleared, and the team needs the table. What should they do? *Choose one.*

- **A.** Ask in the same conversation for the table that it made
- **B.** Run the job again, and name the table as a result
- **C.** Copy the figures out of the report into a table by hand
- **D.** Search the account for the table under the report's date

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. B.** The advisers have the table open all day, and the task may write in one of its columns (constraint 3). So the result is saved where they can reach it. (A) is the usual place for a shared result. This task has no right to save a file there. (C) keeps the list safe, but only Ioana can open that account. (D) is a known place too, but these computers are off when the task runs at 2 a.m. *Domain 4: Workflow Design and Integration. Read:* [1.4 Continuity, execution and persistence](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/continuity-execution-persistence/)

**2. C.** No new policies enter the table in that week, so everything is known before the holiday. Seven more days in the rule bring in each policy that would have come up while Ioana is away. (A) is easy, but it misses the policies that reach the 30 days during the week. (B) breaks the rule that each account belongs to one person, and the account is locked anyway. (D) is a good plan for a longer absence, but the advisers have no AI account (constraint 1). *Domain 5: Configuration and Knowledge Management. Read:* [1.4 Continuity, execution and persistence](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/continuity-execution-persistence/)

**3. B.** Such contracts come nearly every day, often when Ioana has gone. Work that keeps coming back should start by itself, and it needs its own brief, rights and place for the lists. (A) is right for a contract now and then. Here Ioana would have to start one nearly every evening from home. (C) is good for a few short questions. The advisers have no AI account, and some contracts have 300 pages. (D) saves a set-up, but that task may write only in one column of the table, and a list of gaps doesn't fit there. *Domain 4: Workflow Design and Integration. Read:* [1.1 The ladder of interaction](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/)

**4. D.** The website needs somebody to sign in and click, and the browser tool can do that. A second browser holds no login for the records, so they are out of reach (constraint 1). (A) puts a password into a text, and the tool still can't click on a site without a connection. (B) is the best way into an app that has a connection. This website has none. (C) saves a sign-in, but this browser is also signed in to the patients' records. *Domain 3: Capability, Model, and Context Selection. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**5. B.** The last clinic types its stock by 7:30 a.m. on Thursday, and the list takes five minutes. The cloud tool can do this before Mariela's computer is on. (A) has the list ready overnight, but some clinics are still typing then. (C) leaves more time if something goes wrong, but the fifth clinic's stock would be missing. (D) has the right time, but Mariela's computer is off until 8 a.m. (constraint 3). *Domain 4: Workflow Design and Integration. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**6. A.** The order may have gone through although no answer came back. The supplier's staff can see it at once, so there is still time to order before noon. (B) is quick, but the website would count it as a second order. (C) gives the tool's guess. It saw the same page stop as Mariela did. (D) is the right first look when the list is up to date. This one shows new orders only the next morning, after the time for Friday's delivery. *Domain 4: Workflow Design and Integration. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**7. B.** "Done" is only the task's report. A few addresses compared with a source that the task didn't write show whether the work is right. (A) finds rows with gaps. A row can be complete and still give an old address. (C) shows what the task says it did. The list itself can still be wrong. (D) is one more report from the same task, and it can miss the same mistakes. *Domain 2: Output Evaluation and Quality Control. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**8. A.** A file can stay in its folder while its text goes to the model in the cloud. So the rule about names is broken as soon as the AI reads a contract. (B) removes the talk later. The names have already gone out by then. (C) changes who can open the folder. The AI would still read the names. (D) is true for the file, but not for what the AI reads in it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**9. A, B.** The account decides what the AI can open and in whose name it acts. The place of the results decides whether the team can find and check them later. (C) shows that others trust it, but not what it may do in this team. (D) helps when a team compares models. It says nothing about control. *Domain 3: Capability, Model, and Context Selection. Read:* [1.6 The paradigm and the products](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/paradigm-and-products/)

**10. A.** The same box gives an answer or does a whole job, mostly by what a person writes. This request didn't say that a finished table was wanted. (B) may guess better, but it still has to guess. The clerk knows what is needed. (C) changes how the contracts arrive, and not what the clerk asked for. (D) may help later. Nothing here shows yet that the app can't make the table. *Domain 3: Capability, Model, and Context Selection. Read:* [1.2 The same text box, a different destination](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/same-text-box/)

**11. D.** The two run in different places and may reach different files. A clean sum of the wrong month points to an old file, not to weak thinking. (A) can matter for hard work. A weaker model wouldn't bring back last month's orders. (B) can cut a job short. This one was finished, with other data. (C) can cause wrong results, but the same words worked in the chat. *Domain 3: Capability, Model, and Context Selection. Read:* [1.3 Where the work runs](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/where-the-work-runs/)

**12. B.** The table lived only on the machine, and that is gone. A new run can make it again, if the brief names it and says where to save it. (A) reaches the talk, which was kept. The file was not, so the AI could only build a new one or guess. (C) gives a table of what the report says, but the details aren't in the report. (D) finds what was handed over. The table never was. *Domain 4: Workflow Design and Integration. Read:* [1.4 Continuity, execution and persistence](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/continuity-execution-persistence/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 13 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `hand-off.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-13: the ladder and five briefs` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/ladder.md`
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/briefs/` with five briefs and their results (ChatGPT's runs optional)
- [ ] `work/where-it-lives.md`, `work/hand-off.md` and `work/hand-off-result.md`
- [ ] `work/announcement-for-amira.md`
- [ ] **Checked:** each brief by you with a tool or a figure you already trust, and the hand-off's control totals compared with brief 3's
- [ ] `NOTES.md`: your answer to Amira, which jobs an AI can take today and which it can't, and one prompt you changed before pasting it, and why
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 1: From Chatbots to AI Workers](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/overview/)
- Copperleaf's [files](../copperleaf/) and [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 12: Critical Thinking and Judgment](../step-12-critical-thinking/) · [Roadmap](../README.md#roadmap) · [Step 14: The Role Contract →](../step-14-role-contract/)
