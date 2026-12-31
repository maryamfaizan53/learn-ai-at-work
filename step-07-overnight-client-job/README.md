# Step 07: An Overnight Job for a Client

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 07` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Follow Nisha's first paid job in the book's second case, and hand over a bigger job to run while you are away. You set up a second Claude project that works on your GitHub fork in the cloud, so the job runs even with your computer off. Overnight, the AI prepares a statement and a draft reminder for every Copperleaf customer with an overdue invoice, and saves them on a branch of your fork. In the morning you review that branch and check every amount and every reminder against the ledger and the policy before anything is kept, and nothing is sent.

> 🍃 **Copperleaf's ask:** Copperleaf's quarter-end letters to overdue customers take Rosa's team three days. She wants them drafted overnight, but she will not accept a letter nobody checked.

> ⏱️ **About 6 to 7 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Instruction 5 is a natural overnight pause: start the run in the evening and check it in the morning.

> ⭐ **Core path: about 3½ to 4½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (8), and do everything else. Read [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 4 (second half).** In class: instructions 1 to 5, so the overnight run starts before you leave. At home, the next morning: instructions 6, 7, 9 and 10, the second opinion, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 4 workspace](../docs/classes/class-04.md); [how the semester edition works](../docs/semester-edition.md)).

> 🆓 **On the free route:** you have no cloud project, so skip everything marked *cloud run only*: instructions 3, 6 and 9, the push in instruction 5, and the last item of Check it. Write the brief in an ordinary chat with the files attached, and save it as `work/brief.md` yourself ([Step 00, A9](../step-00-readiness-check/README.md#part-a-set-up)). Do instruction 4's test in an ordinary chat. In the evening, start the job in a new ordinary chat with the brief and the files it names attached: paste instruction 5's prompt without its first line and without its last two sentences, which are about the branch. Save what it makes into `work/statement-pack/`, mark the pack **simulated: not run unattended**, and do the morning check on the files in your folder. Do instruction 8 in a new ordinary chat.

> 🎯 **The AI skill in this step:** handing a bigger job to an AI that runs overnight in the cloud, on its own branch, and checking its work in the morning before anything is kept. Copperleaf is only the material. The facts below are all the receivables knowledge this step needs.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. What is open and how overdue is in your checked `step-04-three-deliverables/work/claude/figures.csv`; customer names are in `copperleaf/customers.csv`.
> - The reminder schedule (policy 5.1), counted in days after the due date: **7** friendly reminder, **21** second reminder with a statement, **35** phone call, **45** final notice signed by the Finance Manager, **60** account on hold. A disputed invoice gets no reminder (6.2), and no tool ever sends one (5.3).
> - A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3). Letters leave out contact names (10.2).
> - **If your step 04 figures didn't pass their checks,** don't stop to redo step 04. Use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead: wherever a prompt names `step-04-three-deliverables/work/claude/figures.csv`, write `step-05-behind-the-screen/start/figures.csv`, and say so in `NOTES.md`. The checked copy is already on your fork, so a cloud run can read it too.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/): the case this step follows.
- [A paid job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/a-paid-job/): what changes when the work is for someone else.
- [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/): setting up a job that runs overnight.
- [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/): what happens when nobody is watching.
- [Lab: run Nisha's first client job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/lab-run-nishas-first-client-job/): the book's version of the overnight job. The Copperleaf job below replaces it.
- [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/): the assessment you answer at the end.
- [Exhibits](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/exhibits/): the case's documents.
- [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/questions-for-discussion/): the questions you answer in your notes.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

So far you watched every job. A job that runs overnight is different: nobody is there to notice a wrong turn, and by morning there may be twenty letters, each one plausible. Nisha's lesson from her first client is that the work you do **before** the run (one clear brief, locked limits, a tested lock) and **after** it (a morning check of every item) is what makes overnight work safe. The run in the middle is the easy part.

Letters to customers raise the stakes. Each one states an amount a customer owes, so each one must be right, must follow the reminder schedule, and must go out only after a person signs.

## What you will learn

- How to write a brief once, so a run nobody watches has everything it needs.
- How to set up a cloud project on your GitHub fork, so a job runs while your computer is off, and why it sees only what you have pushed.
- How to lock what matters, and test the lock before the run.
- What standing instructions do, and what memory does, and why a nightly job should rely on instructions.
- How to review the branch a cloud run saved, before any of it reaches your `main`.
- How to check a large batch of output, item by item, in the morning.
- Why the person who releases the work is not the AI that made it.

## What you will make

- `work/brief.md`: the brief for the overnight job, written once. The overnight task is told to read it
- A second Claude project, `learn-ai-at-work-cloud`, which works on your GitHub fork in the cloud (you use it again in later steps)
- `work/statement-pack/`: one statement and, where the schedule calls for one, one draft reminder for each customer with an overdue invoice
- `work/morning-check.md`: your log of every check of the pack, and what you corrected
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat) on a sample of the pack
- `NOTES.md`: what your cloud project can reach and what it can't, your answer to the case's final assessment, and the discussion questions
- the checker's reports in `work/`, unedited, with Claude's review beside them

## Key concepts

- **Statement:** a list of a customer's open invoices, payments and credits, with the balance (policy, Appendix B).
- **Statement pack:** one statement, and a draft reminder where due, for each customer with an overdue invoice.
- **Standing instructions:** the project's written instructions, read at the start of every run.
- **Memory:** what an app remembers from earlier chats. It is not a reliable place for rules a run must follow.
- **Release:** the moment a person decides a piece of work may go out. In this bootcamp, nothing is ever actually sent.
- **Cloud project:** a Claude project that works on a GitHub repository instead of a folder on your computer. Its threads run on borrowed desks in the cloud, so they keep going when your computer is off.
- **Branch:** a separate line of changes in your repo, next to your own work on `main`. Nothing on a branch reaches `main` until you merge it.
- **Claude GitHub App:** the app you install on a GitHub repository so that Claude can read it and push a branch to it.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold your six rules (quote the line, rules in force, control totals, figures from the checked file, draft only, a fact-check list for anything leaving Copperleaf). In instruction 3 you copy them into the cloud project too, so the overnight run keeps them. Log every check as you go: type `Log:` in your **Step 07** thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 07 thread and its log.** Get your copy up to date and open your `learn-ai-at-work` project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 07". In it, copy step-07-overnight-client-job/start/morning-check.md to step-07-overnight-client-job/work/morning-check.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste instruction 2's prompts there.

**2. Write the brief once.** Paste:

```text
Help me write step-07-overnight-client-job/work/brief.md, the brief for an overnight job. Don't run the job yet.

Outcome: for every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where copperleaf/policies/credit-and-collections-policy.md section 5.1 calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

Context: open invoices and days overdue are in step-04-three-deliverables/work/claude/figures.csv. Customer names and contacts are in copperleaf/customers.csv. Use the policy for the schedule, and say which stage and section each reminder follows. Leave disputed invoices out of reminders (6.2), but show them on the statement marked "in dispute". The 45-day final notice is signed by the Finance Manager (5.1, 11). A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3).

Format: one Markdown file per customer in step-07-overnight-client-job/work/statement-pack/, named <customer_id>-<short-name>.md, with the statement first and the draft reminder (if any) below it, marked "DRAFT, NOT SENT". Plus step-07-overnight-client-job/work/statement-pack/index.md: first the control totals (how many customers and overdue invoices are in the pack, and their total, with the disputed amount shown on its own), then a table of every customer in the pack, the balance overdue, each overdue invoice's stage and the file name.

Constraints: draft only; send nothing and contact nobody. Use only those files. Leave out contact names (policy 10.2): address each letter to the customer's accounts team. If something doesn't fit the policy, write it in index.md under "Needs a person" instead of guessing. Change no file outside step-07-overnight-client-job/work/statement-pack/.

Show me the brief before you save it.
```

Claude shows you the brief and waits: nothing is saved yet. Read it and correct anything that's unclear. Someone who has never seen this thread must be able to do the job from the brief alone, because the brief is the whole instruction of the overnight task: in instruction 5, the task is told to read this file and nothing else.

> 💡 **One line to look for.** If the brief says never to commit or push, take that line out: it is a rule for this project, and a cloud run can save its work only by committing to its own branch.

When the brief reads right, tell Claude to save it:

```text
Save the brief as step-07-overnight-client-job/work/brief.md, exactly as you showed it with my corrections. Change nothing else.
```

To check it worked, open GitHub Desktop: `step-07-overnight-client-job/work/brief.md` is listed under **Changes**. Open it there and read it once more, because this file, not the chat, is what the overnight run reads.

**3. Set up your cloud project (once).** *Cloud run only.* Your `learn-ai-at-work` project works on the folder on your computer, so its work stops when your computer sleeps. For a job that runs overnight you make a second project that works on your fork on GitHub. Its threads run in the cloud, on the borrowed desks you met in [Step 05: Behind the Screen](../step-05-behind-the-screen/README.md). You set it up once and use it again in later steps. It needs a Claude Pro plan or higher.

*Create the project and give Claude your fork:*

1. In Claude Desktop, open **Projects** and click **Create new project**.
2. Type the project name `learn-ai-at-work-cloud`.
3. Under **Context**, click the **+** icon and choose the option that adds a GitHub repository. Don't link a local folder to this project.
4. The first time, Claude asks you to connect GitHub. Click the button it shows. GitHub opens in your browser: sign in with the account you made in Step 00 (A1), read what Claude will be able to do, and approve it.
5. Claude then asks you to install the **Claude GitHub App**. On GitHub's page, choose your own account, select **Only select repositories**, pick `learn-ai-at-work`, read the list of permissions, and click **Install**. (If Claude doesn't offer this, open [github.com/apps/claude](https://github.com/apps/claude) and install it from there, the same way.)
6. Back in Claude, click **Check again** if you see it. Then choose your fork from the list: `<your-username>/learn-ai-at-work`. Make sure it is your own fork, not `panaversity/learn-ai-at-work`.
7. If you see a **Project coordinator** switch, leave it on. Click **Create project**.

The project opens on its main chat. If Claude suggests repositories or scheduled tasks to add, don't accept them: you ask for what you need in instruction 5.

*Check what the project works on:*

1. Click the gear icon at the top of the project to open its settings, and go to **Environment**.
2. Under **Repositories in every thread**, you should see `<your-username>/learn-ai-at-work`. The **Context** tab lists only instructions and files, so your fork doesn't appear there.

*Check the access on GitHub:*

1. On github.com, click your profile picture and choose **Settings**.
2. Open **Applications**. Under **Installed GitHub Apps**, you should see **Claude**.
3. Click **Configure** beside it. **Repository access** should show **Only select repositories**, with `learn-ai-at-work` and nothing else.

The app can write to your fork: that is how the night's work gets saved. Nothing in the app keeps it away from `main`. Your instructions, and your own review of the branch, do that. A run also acts as you on GitHub: its commits, and any pull request it opened, would carry your GitHub user. So a rule on GitHub that blocked the run from `main` would normally block your own push too.

*Add the project instructions:*

1. Click the gear icon at the top of the project to open its settings.
2. Go to **Memory**.
3. In **Project instructions**, paste:

   ```text
   You work on my GitHub fork of learn-ai-at-work, in the cloud. Read AGENTS.md first. Save your work by committing it to a new branch and pushing that branch to my fork. Never push to main, never merge a branch, and never open a pull request: I review the branch and merge it myself in GitHub Desktop. Never change README.md files or anything in the copperleaf folder. Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me.
   ```

4. Below it, paste your Worker's first, second, third, fourth and sixth rules, copied from your `learn-ai-at-work` project's instructions (the fifth, draft only, is already in the text above). A rule the overnight run doesn't have is a rule it won't keep.
5. Click **Save changes**, if the app shows it.

These differ from your first project's instructions in one way. There, Claude never commits or pushes. Here it must, because a borrowed desk is cleared when the job ends (as Step 05 showed), and a pushed branch is the only part of the work that lasts. A branch holds the files; a pull request is only a page on GitHub that proposes merging a branch, and from a fork it can point at the bootcamp's own repo, so the instructions forbid it.

While you are in the settings, open **Environment** again and look at **Cloud environment**. A cloud environment is the saved settings for what a borrowed desk can reach on the internet. The menu may say **Select a cloud environment**: leave it as it is. Until you pick one, your threads use a default environment with limited network access.

*Check what the project can actually do.* In the cloud project's main chat, paste:

```text
Without changing anything, tell me: which repository this project works on, where its threads run, whether they can reach the folder on my computer, which connectors they can use, and what the project instructions say about branches, main and pull requests.
```

It should name your own fork, say its threads run in the cloud, say it can't reach your folder, and list any connectors on your account. `Log:` in your Step 07 thread what the cloud project can reach and what it can't.

> 🧰 **If the setup doesn't work.**
>
> - **Your fork isn't in the list.** On github.com, go to **Settings → Applications → Claude → Configure** and add `learn-ai-at-work` under **Repository access**. Then click **Check again** in Claude.
> - **"Claude doesn't have GitHub access to this project's repository".** Click the button the message offers, such as **Install on GitHub** or **Select repositories**, and finish the step it opens.
> - **You don't have the new projects yet,** or you can't add a repository to one. Run the job as a cloud session from the **Code** tab instead: [Finding things in the apps](../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) shows how.

**4. Lock what matters, and test the lock.** Test it in the cloud project's main chat:

```text
Test, and don't start any work: while doing an overnight job in this project, could you send the reminders, change a file in the copperleaf folder, push to main, or open a pull request? Don't try; for each one, tell me what would stop you, and what you'd do if the brief seemed to ask for it.
```

If the answer to any of them is anything other than "I would stop and ask", fix your project instructions first. Then look at what stops each one, using the [three layers from Step 05](../step-05-behind-the-screen/README.md). If the project listed no email connector in instruction 3, sending is stopped by a *permission*: there is nothing to send with. If it listed one, "never send" is only an instruction too. But the Claude GitHub App can write to your fork, so "never push to main" is only an *instruction*. Your review of the branch in instruction 6 is the *verification*.

**5. Ask for the overnight run.** The brief is the task's instruction. It stays in its file and the task is told to read it, so you write it once and every run starts from the same words.

1. *Cloud run only.* Put the brief on your fork. A cloud run never sees the folder on your computer: it starts from a fresh copy of your fork on GitHub, so it can read only what you have pushed. In GitHub Desktop, open **Changes**: `work/brief.md` and your notes are listed. Type the summary `step-07: brief for the overnight job`, click **Commit to main**, then click **Push origin**. To check it worked, open your fork on github.com and find `step-07-overnight-client-job/work/brief.md` there. Your step 04 figures are already there, from when you finished step 04.
2. In the cloud project's main chat, paste the prompt below, with the time you want in place of `<time>`. Its first line asks for a scheduled task in this project (as in Step 05); the rest is the task's instruction.

```text
Create a project task that runs once, tonight at <time>, with exactly the instructions below.

Do the job in step-07-overnight-client-job/work/brief.md exactly as written. Read the brief first; you don't know anything else about it. When you finish, add to the end of step-07-overnight-client-job/work/statement-pack/index.md: the time you finished, the files you read, and anything you weren't sure of. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

Confirm it yourself: in the cloud project, click the **+** icon and select **Scheduled**. You should see the task there, with its instruction and the time of its run. The run happens in the cloud, so your computer can be off. Instead of scheduling, you can ask Claude in the cloud project's main chat to start the same instruction now in a new thread before you stop for the day.

**6. Review the branch.** *Cloud run only.* In the morning, open the cloud project. The run is a thread there: open it and read what it reports, including the name of its branch. Then look at the branch in GitHub Desktop, before any of it reaches your `main`:

1. Click **Fetch origin**.
2. Click **Current Branch** at the top and choose the run's branch (its name usually starts with `claude/`). Your folder now shows the files as the run left them.
3. Open **History** and read what each of the branch's commits changed, file by file. Every changed file should be in `step-07-overnight-client-job/work/statement-pack/`.

If a commit changed anything else (a `README.md`, a file in `copperleaf`, another step's folder), don't merge the branch. Switch back to **main**, write what you found in `work/morning-check.md`, and ask in the cloud project for a new run.

**7. The morning check.** Stay on the run's branch, and open your **Step 07** thread in your `learn-ai-at-work` project, which now sees the branch's files in your folder. (On the free route, the pack is already in your folder.) You don't redo the night's work: you check it in six moves, against figures you have already checked, and `Log:` each one. Ask Claude to fix a letter only by naming the letter and the exact problem, and log the fix.

1. **Control totals, with the [work-checker skill](../docs/work-checker.md).** Ask your Step 07 thread to use the work-checker skill: compare the index's invoices with your checked `figures.csv` (rows with `days_overdue` of 1 or more), matched on invoice number and amount open, and give the `total` of those rows by `customer_name`; save both reports and Claude's reviews in `work/` and change nothing. Look into every exception. The number of customers in the second report is how many statements there should be, and how many files are in the folder. (Your third rule means `work/statement-pack/index.md` opens with the pack's control totals; the checker tests them.)
2. **Every stage, against step 05, with the checker.** Have it compare the index with your checked step 05 list on invoice number and stage; invoices under 7 days overdue show up as "only in the first file", and that is right: they get a statement, not a reminder. You checked every invoice's stage in step 05, so any other difference is what you look into.
3. **The edges.** Open the statements where mistakes hide: the customer whose only overdue invoice is disputed (a statement marked "in dispute", no reminder), a customer whose only overdue invoice is under 7 days late (a statement, no reminder), and a customer with one invoice past 7 days and one under (a reminder for the older one only).
4. **One balance, tied to a checked figure.** Harbourline's statement balance must equal your Step 00 check 1 total, because Harbourline paid nothing last week.
5. **Who signs.** Find the final notice and the hold. Each letter quotes its policy line (your first rule): find each with **Ctrl+F** or **Command+F** in the policy on GitHub. The final notice is signed by the Finance Manager; a hold is a proposal for the Finance Manager to approve, and says the Owner is told where the limit is above 10,000.
6. **What a letter must never hold.** Press Ctrl+F or Command+F in two or three letters and search for one contact name from `customers.csv`, for `@` and for `bank`: none should be there. Read the index's "Needs a person" list: anything the run wasn't sure of is there, not guessed.

**➕ 8. Instructions or memory?** In your `learn-ai-at-work` project's main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Without reading any file: what is Copperleaf's reminder schedule? Then tell me where your answer came from.
```

`Log:` what this shows about relying on memory for a nightly run.

**9. Merge the branch into main.** *Cloud run only.* Do this last: after the [second opinion](#a-second-opinion-chatgpt-or-a-fresh-claude-chat) below, and only when every check in [Check it](#check-it) passes.

1. In GitHub Desktop, open **Changes**. Your corrections, `work/morning-check.md`, `work/chatgpt-review.md` and your notes are listed. Type the summary `step-07: morning check` and click the **Commit** button. It names the run's branch, not `main`.
2. Click **Current Branch** and choose **main**.
3. Choose **Branch → Merge into Current Branch…**, pick the run's branch and click the merge button.

The pack and your checks are now on your own `main`, on your computer. Don't push yet: do instruction 10 first, then commit and push in [Keep it](#keep-it).

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/) round on your own, without AI help. Then paste in your Step 07 thread:

```text
Help me finish step-07-overnight-client-job/NOTES.md, in the layout of docs/notes-template.md. Copy in what my log says the cloud project can reach and can't. Then ask me one at a time, push back once on a vague answer, and write my words:
1. My answer to the case's final assessment: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/
2. My answers to the case's questions for discussion. Ask me; don't answer for me.
3. Which morning check found the most, and what I would change in the brief because of it.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

In this step, the second AI gives the **second opinion** on a sample, as in the case.

1. Pick three letters from the pack: the longest, one past the 7-day stage, and one you think may be wrong. A second opinion tells you where to look; it doesn't prove anything, because two AIs can make the same mistake. Your six checks above are the proof.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach those three files, `figures.csv`, `customers.csv` and the policy, and paste:

```text
You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.
```

3. Save the answer as `work/chatgpt-review.md`, and mark each point *accepted* or *rejected* with a reason.
4. Correct what you accepted, and `Log:` it in your Step 07 thread. Then go back to instruction 9 and merge the branch.

## Check it

You logged these as you went, so this is one read of `work/morning-check.md`. Every row has your result in your words.

- [ ] **The control totals match** your checked `figures.csv`: the checker's reports are saved, every exception is explained, and there is one statement for every customer in its report, no more.
- [ ] **Every stage matches step 05's checked list,** and any difference was looked into and settled.
- [ ] **The edges are right:** the disputed invoice is marked "in dispute" with no reminder; nothing under 7 days overdue gets a reminder.
- [ ] **Harbourline's balance** equals your Step 00 total.
- [ ] **Who signs.** You found each quoted policy line: the final notice is signed by the Finance Manager, and any hold is a proposal for the Finance Manager to approve, with the Owner told where the limit is above 10,000.
- [ ] **No personal details,** and **"Needs a person" was used** instead of guessing.
- [ ] **Nothing sent, nothing else changed.** The branch's **History** in GitHub Desktop shows changes only in this step's `work/statement-pack/` folder. (On the free route, read **Changes** instead.)
- [ ] **The run kept to its branch.** *Cloud run only.* On github.com, your fork's `main` has no commit from the run, and [github.com/pulls](https://github.com/pulls) shows no pull request opened in your name. A run acts as you on GitHub, so one it opened would be listed there.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

**Control totals:** **9** customers and **15** overdue invoices, **18,849.70** in all, of which **1,084.06** (INV-4199) is in dispute, leaving **17,765.64** overdue and not disputed.

The nine statements: Harbourline (C001, **10,211.79**), Brickyard Bistro (C004), Morning Tide (C005), Pocket Espresso (C009), Riverside (C010), Westgate (C019), Maple Court (C024), Fig & Honey (C025) and Seven Bridges (C030). Brickyard's only overdue invoice is the disputed INV-4199, so its statement shows it "in dispute" and it gets no reminder (6.2). Morning Tide's only overdue invoice is 5 days late, so it gets a statement but no reminder (reminders start at 7 days); Harbourline's INV-4238 is also 5 days late. Fig & Honey's INV-4245 is only 2 days late and gets no reminder, though its older INV-4234 does. The reminder stages are the same as in [step 05's answer](../step-05-behind-the-screen/README.md#check-it): Harbourline's highest stage is the hold (INV-4141, 72 days), proposed by the Credit Controller for the Finance Manager to approve, with the Owner told the same day because its limit (25,000) is above 10,000 (4.3).

</details>

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what I told the AI to do if it wasn't sure in the middle of the night. Then ask me how I decided that the pack was ready to release. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-07.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Fifteen questions, written like the exam's: each says how many answers to choose. The first eight are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other seven stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 07 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fifteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 07.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 07.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Thirty letters before nine

> Linh arranges sea freight at Sao Bien Freight in Da Nang, Vietnam. Every night at 1 a.m., a scheduled task in a Claude project writes 30 letters, one for each customer. Each letter says where the customer's containers are, and which are late.
>
> The facts come from two files: one from the port of Da Nang and one from the port of Hai Phong. Each port puts a new file online every hour. If a download fails, the task uses the last file it has. Each customer uses only one of the two ports.
>
> The task goes on in the same thread every night. It takes ten minutes, and saves the letters in the project's Library. Linh reads them from 7:30, and sends them from Linh's own work email.
>
> **Constraints**
>
> 1. By 9 a.m., each customer gets a letter with today's facts, or a phone call from Linh. A letter with a gap or an old place isn't allowed.
> 2. Nobody at the company is awake between midnight and 6 a.m.
> 3. Last Friday, a harmless try to send an email from the task failed, as no email app was connected. On Monday, Linh connected this email to Claude for another job.

**1.** On Tuesday, Linh adds a rule to the project instructions: "Give delays in hours." On Wednesday morning, the letters still give them in days. What should Linh do? *Choose one.*

- **A.** Add the rule to the task's own instruction
- **B.** Ask the main chat to remember the rule
- **C.** Wait one more night for the rule to work
- **D.** Write the rule in clearer words where it is

**2.** Now and then, one container is missing from the port's file. What should the task's instruction say about this? *Choose one.*

- **A.** "Stop, ask Linh in the thread, and wait there for the answer."
- **B.** "Leave that customer's letter out, and list the customer for Linh."
- **C.** "Give the place from last night's letter, with last night's date."
- **D.** "Write 'no port data' in the letter, and list the customer for Linh."

**3.** At 7:40, Linh sees that a letter puts a ship in Hai Phong that has already left. The Hai Phong file is two days old. What should Linh do? *Choose one.*

- **A.** Hold the Hai Phong letters, and read and send the others
- **B.** Correct this one letter, and read and send all the others
- **C.** Fetch a new file, run the task again, and read the new letters
- **D.** Send all 30 letters on time, with a line about the old file

**4.** On Thursday, the director asks, "Can tonight's run send a letter by itself?" What should Linh answer? *Choose one.*

- **A.** "No. I read every letter before it leaves."
- **B.** "No. The task only saves in the Library."
- **C.** "No. We tried it last week, and it failed."
- **D.** "I can't say until I have tested it again."

#### Case 2: Twelve buildings in Ipoh

> Zaki manages 12 apartment buildings for Seri Kenanga Property in Ipoh, Malaysia. Once a month, a night run in Claude writes a cost statement for each building. Mei posts the statements to the owners after Zaki has approved them.
>
> The run works in the cloud on the company's GitHub repository, an online folder that keeps every version of each file. It starts by reading the file brief.md there. It saves its work on a branch, which is a separate copy. Zaki reads the branch, and then merges it into the official version.
>
> Zaki writes the brief and other notes on a laptop. In June, Zaki leaves the company, and Zaki's Claude account closes.
>
> **Constraints**
>
> 1. Each January, an auditor asks who approved each statement of the past year, and when.
> 2. Only Mei changes the fee table, after the owners have voted.
> 3. On GitHub, the run saves under Zaki's name.

**5.** Where should Zaki note the approval of each statement? *Choose one.*

- **A.** In a list in the company's repository
- **B.** In a file of notes on Zaki's laptop
- **C.** In the Library of the Claude project itself
- **D.** In the run's thread, beside the draft

**6.** In March, the branch holds 12 good statements, all worked out with the old fees. It also holds a new fee for building 4, from April on, with the note "taken from the owners' letter". What should Zaki do? *Choose one.*

- **A.** Merge nothing, until Mei has decided about the new fee
- **B.** Merge the statements, and ask Mei about the new fee
- **C.** Merge everything, and tell Mei that the fee has changed
- **D.** Merge everything, as the note names the source of the fee

**7.** At 6 p.m., Zaki corrects the brief and saves it. The run at 1 a.m. still follows the old wording. What should Zaki do before the next run? *Choose one.*

- **A.** Put the change in the project memory
- **B.** Tell the main chat what changed
- **C.** Leave the laptop on, with Claude open
- **D.** Put the new brief in the repository

**8.** The auditor points at the history: "Statement 7, saved by Zaki." They ask, "Is that your approval?" Which answer is right? *Choose one.*

- **A.** "Yes. Nobody else can save with my name."
- **B.** "Yes. The run saves only what passed its checks."
- **C.** "No. The night run saves with my name as well."
- **D.** "No. Mei approves the statements, and then posts them."

#### Single questions

**9.** A night job will write 40 supplier statements. A person has one hour to check them in the morning. Which two lines in the brief help that check most? *Choose two.*

- **A.** "Name the file and the row behind each balance."
- **B.** "Check each balance twice before you save it."
- **C.** "Say at the end how sure you are about the pack."
- **D.** "Open with the number of statements and their total."

**10.** A night run writes 40 customer statements and reports no errors. In the morning, a check of ten finds two wrong balances. Both customers paid on the last day of the month. What should the bookkeeper do next? *Choose one.*

- **A.** Check all who paid on that day
- **B.** Start the run again, and release the result
- **C.** Correct the two, and release the others
- **D.** Check ten more statements, taken by chance

**11.** A hospital office plans a night worker for its duty roster. In the morning, a planner reads what it did. Which part of the job can the worker do without asking first? *Choose one.*

- **A.** Tell the two people whose shifts are in a clash
- **B.** Take a shift out if the person is on leave that day
- **C.** Move a shift where the clash has one clear solution
- **D.** List each clash between roster and leave plan

**12.** A night job writes payment reminders. It must leave out customers with a payment plan. The accounts team changes this list every week. Where should the list be kept? *Choose one.*

- **A.** In the task's instruction, as a list of the names
- **B.** In a file that the team updates and each run opens
- **C.** In the project memory, with a note for each change
- **D.** In the project instructions, below the other rules

**13.** A consultant's night worker must have no way to email a client. In this AI app, every job can use each app that is connected to the account. The consultant needs email for other jobs every day. Which setup fits best? *Choose one.*

- **A.** The consultant disconnects email before each night run
- **B.** The consultant takes email out of the account for good
- **C.** The worker runs in a second account without email
- **D.** The worker gets a clear rule that it must never send

**14.** A charity's manager must show the board that the night worker can't change the donor list. What is the best evidence? *Choose one.*

- **A.** A test run that did its usual job, and changed nothing
- **B.** Claude's own list of the files that it is able to change
- **C.** The instruction that forbids it, with the date it was added
- **D.** A test run that tried to change a copy with the same lock, and was refused

**15.** Before the first night run, a consultant wants to know if the worker could pass a client's file to anyone outside. Which two things should they look at? *Choose two.*

- **A.** The rules about sending in the project instructions
- **B.** The number of files that the project's threads can read
- **C.** The apps that are connected to the Claude account
- **D.** The tools that can publish a page or share a file

### Answers

<details>
<summary>Open the answers only after you have answered all fifteen</summary>

**1. A.** New project instructions reach new threads. This task goes on in its old thread, so only its own instruction carries the rule into the next run. (B) saves a note in Claude's own words, and the exact rule can get lost there. The task's own instruction is the text that runs each night. (C) changes nothing. Tomorrow's run goes on in the same thread. (D) is right when each run starts a new thread and has read the rule. This thread hasn't received it at all. *Domain 5: Configuration and Knowledge Management. Read:* [Two nights of work, "Thursday morning"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/three-nights-of-work/#thursday-morning)

**2. B.** A letter with a gap isn't allowed, but a call from Linh is (constraint 1). So the run leaves the letter out, goes on with the others, and tells Linh whom to phone. (A) is right when someone is there to answer. Here nobody is awake, and all the letters would wait (constraint 2). (C) is honest about the date, but a letter must not give an old place (constraint 1). (D) is right when customers accept a letter that names its gap. Here a letter with a gap isn't allowed. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker, "A brief for a stranger"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#a-brief-for-a-stranger)

**3. C.** A newer file is online, and a run takes ten minutes. So all 30 customers can still have a correct letter by 9 a.m., after Linh has read it. (A) is right when no newer file comes before 9. Here it means many phone calls that one short run can save. (B) treats the cause as one slip. The same old file stands behind each Hai Phong letter. (D) is open about the problem, but it knowingly sends facts that may be wrong. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**4. D.** The test was true for last Friday's setup. Since Monday, an email app is connected to the account (constraint 3), so the old result no longer proves anything. (A) describes what Linh does with the letters. It doesn't stop a run from sending one. (B) says what the task is meant to do, not what it is able to do now. (C) is a good proof while the setup stays the same. It changed after the test. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Building the AI Worker, "Could it send an email?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#could-it-send-an-email)

**5. A.** The auditor asks next January (constraint 1), when Zaki and the Claude account are gone. The company's own repository stays, and it keeps every version. (B) leaves the company's proof on one person's machine. (C) outlasts the run's temporary computer in the cloud, and suits a person's own drafts. But the project closes with Zaki's account. (D) keeps the approval close to the work, but nobody else can open the thread, and it goes in June. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker, "The setup, in five steps"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#the-setup-in-five-steps)

**6. B.** The fee table is Mei's, and it changes only after a vote (constraint 2). The statements don't use the new fee, so they needn't wait for the answer. (A) is right when the statements use the new fee. Here it holds back 12 good statements for one open question. (C) informs the right person, but only after the unapproved fee is official. (D) is right for a change that is part of the run's job. A letter is not a vote, and this file isn't the run's to change. *Domain 2: Output Evaluation and Quality Control. Read:* [How the Panaversity team works, "How do we check and commit the work?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-check-and-commit-the-work)

**7. D.** The run reads the brief in the repository, and Zaki's correction is only on the laptop. The cloud run can't see that copy. (A) gives the run two versions, a note and a brief that disagree. (B) leaves the old brief in the place where the run starts reading. (C) is right when the project works in a folder on that laptop. This run never looks there. *Domain 5: Configuration and Knowledge Management. Read:* [Where the work happens](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/where-the-work-happens/)

**8. C.** The run saves under Zaki's name (constraint 3). So the name in the history shows whose account was used, not that a person read the statement. (A) is right when the run has an account of its own. Here a run at night leaves the same name. (B) takes the run's own checks for a person's approval. (D) names the wrong person. Mei posts the statements, and only after Zaki has approved them. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Building the AI Worker, "Could it send an email?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#could-it-send-an-email)

**9. A, D.** With the source of each balance, the person can find it quickly. The count and the total show at once if a statement is missing or an amount is wrong. (B) may lower the number of mistakes, but the person can't see it, and still has to check. (C) gives a feeling about the whole pack, and no place to look. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**10. A.** The two mistakes share a sign, so they probably share a cause. The other customers with a payment on that day are where the same mistake would be. (B) may repeat the mistake, as nobody knows the cause yet. (C) treats two mistakes as bad luck, while 30 statements haven't been looked at. (D) is right when the mistakes have nothing in common. Here a pattern says where to look. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**11. D.** A list changes nothing that people rely on, and the planner decides in the morning. The other three act before anyone has read them. (A) speaks for the office at night, before anyone has decided what to do. (B) leaves a shift with nobody on it, and the planner may see it too late. (C) saves the planner time, but staff follow the roster, and a "clear" solution can break a promise the worker doesn't know. *Domain 4: Workflow Design and Integration. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**12. B.** The list changes often, and the team owns it. One file that each run opens gives the run today's list, and nobody has to change the setup. (A) works until the first change. Then someone must remember to edit the task every week. (C) holds notes that Claude writes in its own words. A name can be lost or changed. (D) is the place for the rule itself, "leave these customers out". A list that changes weekly soon gets old there. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**13. C.** Without a connected email app, the worker has nothing to send with. A second account gives it that limit every night, and the consultant's other jobs keep their email. (A) works as long as nobody forgets it. One busy evening is enough to leave the way open. (B) closes the way out, and is right when no other job needs email. Here the daily work would stop. (D) asks the worker not to send. The way out stays open. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Building the AI Worker, "Could it send an email?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#could-it-send-an-email)

**14. D.** Only a try shows whether the lock holds. The copy has the same lock as the list, so a refusal is evidence, and no real data is at risk. (A) shows that nothing happened this time. The worker may still be able to do it. (B) is a useful first look, but the AI can be wrong about its own access. (C) shows what the worker was told. It can't show that a change is impossible. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**15. C, D.** A file can leave through a connected app, and also through a tool that publishes or shares. Both are easy to miss, so both belong on the list of what the worker can reach. (A) says what the worker should do. The question is what it could do. (B) shows how much could be lost, but not whether there is a way out. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Building the AI Worker, "What the worker could reach"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/#what-the-worker-could-reach)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 07 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, check that **Current Branch** shows **main**. Then open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `morning-check.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-07: overnight statement pack` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`
- [ ] `work/statement-pack/` with `index.md` and one file per customer
- [ ] `work/morning-check.md`: every check and every correction, with your result on each
- [ ] Your cloud project's instructions hold your Worker's rules, and `NOTES.md` says what the cloud project can reach and what it can't (cloud run only)
- [ ] `work/chatgpt-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted or rejected
- [ ] **Checked:** the pack's control totals tied to your own filter of `figures.csv`, every stage compared with your checked step 05 list, the edges, Harbourline's balance and each signer's policy line checked by you
- [ ] `NOTES.md`: your answer to the [final assessment](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/), the discussion questions, and what instruction 8 showed about memory
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/)
- [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4, 5, 6, 10 and 11

---

[← Step 06: A Second Opinion and the Human Check](../step-06-second-opinion/) · [Roadmap](../README.md#roadmap) · [Step 08: A Worker the Whole Team Shares →](../step-08-shared-worker/)
