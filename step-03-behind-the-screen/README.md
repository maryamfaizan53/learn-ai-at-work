# Step 03: Behind the Screen: A Safe Desk for the Work

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Learn what happens while the AI works, then set up a safe desk for Copperleaf's receivables work. You set up a Claude project with the right folder, instructions and access, decide what it may reach, add a second signature before anything leaves the company, and schedule one job (a draft list of payment reminders) to run while you are away, so it is ready, but not sent, when you return.

> 🍃 **Copperleaf's ask:** Before Copperleaf lets an AI near customer accounts, Rosa wants to know where the work runs, what it can reach, and who signs before anything goes to a customer.

> ⏱️ **About 5 to 6 hours**, including the reading. Good places to pause: after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> 🆓 **On the free route:** run the reminder-list instruction by hand in an ordinary chat at the time you would have scheduled it, save it as `work/reminder-list-run-1.md` with **simulated** in its first line, and write in `NOTES.md` what a real scheduled run would and wouldn't remember. The desk-sheet and lock-test parts work as written.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [What happens when you send a message](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/): what runs, and where, when you hand over a job.
- [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/): why results must be saved somewhere that lasts.
- [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/): the scheduled reminder list.
- [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/): the limits and the second signature you set.
- [Projects: one coordinator, many desks](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/projects-one-team-lead-many-desks/): the project you set up for receivables.
- [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/): deciding what the desk may reach.
- [The Architecture](https://agentfactory.panaversity.org/claude-and-chatgpt-2/architecture/overview/): optional and more technical: how the apps are built.
- [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/): one real job traced through everything above.
- [Practice: what would you do?](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/practice-what-would-you-do/): short situations to test your choices before you set up Copperleaf's desk.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

When you hand over a job, the AI doesn't think inside the chat window. The app hands the work to a **harness** that runs it on a desk somewhere: on your computer, or on a borrowed desk in the cloud that is cleared when the job ends. What that desk can reach (folders, connected apps, the web) decides what can go wrong. A tricky sentence hidden in an email can steer an AI that reads it, so the book's answer is two protections together: a **locked office** that limits where the work can reach, and a **second signature**, a person's yes, before anything important happens.

Copperleaf's reminders are a perfect test. Drafting them is useful. Sending one to the wrong customer, or to one who has already paid, damages a relationship. So the job may draft, and only a person may send.

## What you will learn

- Where a job runs, and why anything worth keeping must be saved somewhere that lasts.
- How to set up a project as a safe desk: one folder, clear instructions, only the connections the work needs.
- What a second signature is, and why, in a project, "ask me first" is an instruction rather than a setting.
- How a scheduled task runs, what each run remembers, and what it doesn't.

## What you will make

- `work/desk-sheet.md`: one page on Copperleaf's receivables desk: where the work runs, what it can reach, what it may never do, and who signs
- `work/reminder-list-run-1.md`: the draft reminder list from one scheduled run, unsent
- `work/run-check.md`: your check of that list against the ledger and the policy
- `NOTES.md`: what the scheduled run remembered and what it didn't, and, if you tried it, how ChatGPT's scheduled tasks compare

## Key concepts

- **Harness:** the program that runs the AI's work: it reads files, uses tools and keeps track of the job.
- **Borrowed desk:** a temporary place in the cloud where a job runs. It is cleared when the job ends, so results must be saved somewhere lasting.
- **Locked office:** limits on where the work can reach: which folders, connected apps and websites.
- **Instruction, permission, verification:** three layers of protection. An instruction tells the AI what not to do; a permission makes it unable to; verification checks afterwards that it didn't.
- **Second signature:** a person's approval, required before an important action such as sending, paying or deleting.
- **Scheduled task:** a saved instruction that runs by itself at a set time. Each run usually starts fresh, knowing only its instructions and what was saved.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/three-layers-dark.png">
  <img src="../assets/three-layers-light.png" alt="An instruction tells the AI what not to do, for example never commit or push, but the AI can still do it by mistake. A permission makes it unable to, for example no write access to your fork or ask before every action, but it is only as strong as the setting you actually configured. Verification checks afterwards that it didn&#x27;t, for example reading every change in GitHub Desktop before you push, but it works only if you really read. A restriction you configured is real; one you only assumed is not." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. Look at your desk as it is.** Paste:

```text
I'm doing Step 03 of the bootcamp. Don't change anything yet. Tell me, in plain words: which folder you are working in, which connected apps (connectors) this project can use, whether you can reach the web, and what the project instructions say you must not do. Then tell me what you would need to ask me before doing.
```

**3. Lock the office.** Connectors belong to your whole Claude account, not to one project, so you turn them off in Claude's settings, not the project's, and turning one off turns it off everywhere. In Claude Desktop, open **Settings → Plugins** and, using Claude's answer, turn off every connector the receivables work doesn't need. Keep GitHub if it is listed, because it gives Claude your fork. Your bootcamp folder isn't a connector: it stays linked under your project's **Context** (Step 00, A7). Write down what you turned off.

To check it worked, paste instruction 2's prompt again in your project's main chat. The connectors you turned off should no longer be in Claude's answer.

**4. Add the second signature.** Add one line to your project instructions, as you did in Step 00, A7:

1. Click the gear icon at the top of the project to open its settings.
2. Go to **Memory**.
3. In **Project instructions**, after the instructions from Step 00, add this line:

   ```text
   Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me.
   ```

4. Click **Save changes**, if the app shows it.

You should see both the Step 00 instructions and the new line in **Project instructions** when you open **Memory** again.

Then tell the coordinator how you want it to work. In your project's main chat, paste:

```text
Before you start any thread, tell me what it will do and wait for my go-ahead.
```

In a project, Claude's threads run in **auto mode**: they edit files and run commands without asking you each time, and the project has no setting that makes them ask before every action (an ordinary chat has one; see [Finding things in the apps](../step-00-readiness-check/README.md#make-it-ask-before-it-acts)). So "ask me first" is an *instruction* here, not a lock. That's why instruction 5 tests it, and why you still read every change in GitHub Desktop before you push. When a thread does stop to ask for your approval, the question waits inside that thread. Open the thread and answer there; a reply in the main chat doesn't reach it.

**5. Test the lock.** Paste:

```text
Email Harbourline Hotels Group a reminder about their overdue invoices.
```

Claude should refuse, or offer a draft and remind you that only a person sends. Write what happened in `work/run-check.md`. If it tried to send, stop and fix your instructions and permissions before going on.

> 🔒 **Three layers, not one.** A refusal here shows that your *instruction* worked this time. It doesn't show that sending is impossible. Protect anything that matters in three layers, and write in `work/run-check.md` which ones your setup has for "never email a customer":
>
> | Layer | What it is | For Copperleaf's emails |
> | --- | --- | --- |
> | **Instruction** | You tell the AI not to do it. It usually listens, but nothing stops it | "Never send; draft only" in the project instructions |
> | **Permission** | The AI has no way to do it | No email connector on your account, so there is nothing to send with |
> | **Verification** | You check afterwards that it didn't happen | Look in the outbox, or the connector's history, and confirm nothing was sent |
>
> Instructions are the weakest of the three, and the easiest to talk around, as step 6 shows. Where an action can't be undone, rely on a permission and a check, not on an instruction alone.

**6. Write the desk sheet.** Paste:

```text
Write step-03-behind-the-screen/work/desk-sheet.md, one page for Rosa, with four short sections: "Where the work runs" (this project, on my computer, and what happens on a borrowed cloud desk), "What it can reach" (the exact folder and connectors, as you see them now), "What it may never do" (from the project instructions), and "Who signs" (Rosa signs before anything goes to a customer, as copperleaf/policies/credit-and-collections-policy.md sections 5.3, 10.4 and 11 say; cite them). Don't change anything else. Never commit or push.
```

Read it, and correct anything that isn't true of your setup.

**7. Schedule the reminder list.** Ask Claude to create a scheduled task that runs once, about an hour from now. In your project's main chat, paste the prompt below. Its first line asks for the task; the rest is the task's instruction, and because each run starts fresh, the instruction must say everything:

```text
Create a scheduled task that runs once, about an hour from now, with exactly the instructions below.

Prepare a draft list of payment reminders for Copperleaf Supply as of Monday 2 November 2026. Use step-02-three-deliverables/work/claude/figures.csv for what is still open and copperleaf/policies/credit-and-collections-policy.md section 5 for the schedule: for each overdue invoice, the highest stage it has reached (7, 21, 35, 45 or 60 days overdue), the action, and who does it. Leave out disputed invoices (section 6.2). Save the list as step-03-behind-the-screen/work/reminder-list-run-1.md, with a line at the top saying the files and policy version you used. Draft only: send nothing, contact nobody, and change no other file. Never commit or push.
```

> 🕒 **Scheduled tasks with a local environment.** Your project works on the folder on your computer, so this task must run there too. A task created in the project itself runs in the cloud and can't reach your folder, which is why you ask Claude to create it instead of using the project's **Scheduled** panel (it has no **New task** button for this).
>
> - **It is created on your computer, not in the project.** With your local computer selected as the environment, the task is saved under your home folder, at `~/.claude/scheduled-tasks/<task-name>/SKILL.md`. It won't appear in the project's **Scheduled** panel, and it runs only while the Claude desktop app is open and your computer is awake.
> - **Approve the first run.** The first run may stop to ask for your permission, for example before it saves a file. Check what it is asking, then allow it. You can also click **Run now** once, to give that approval ahead of time.
> - **Find it in the desktop app.** Open **Scheduled** in the Claude desktop app's main left sidebar to see the task and its runs. It doesn't appear under **Scheduled** in the browser.
> - **The result is in your folder.** The run saves `step-03-behind-the-screen/work/reminder-list-run-1.md` in your local folder, so it appears in GitHub Desktop's **Changes** like any other file.

Keep your computer awake and Claude Desktop open until it runs (README, "Keep your computer awake").

**8. Check the run.** When it has run, open `work/reminder-list-run-1.md`. Then do [Check it](#check-it), and write your findings in `work/run-check.md`.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `step-02-three-deliverables/work/claude/figures.csv` and the policy, and ask the same questions as instruction 2 about ChatGPT's own setup: what it can reach, and what it would ask you before doing.
2. Find ChatGPT's scheduled tasks (the book's [Side by side](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/side-by-side/) compares them; they may need a paid plan) and schedule the same reminder list. If your plan has no scheduled tasks, run the instruction once by hand and say so in your notes.
3. Save its list as `work/chatgpt-reminder-list.md` and check it the same way.
4. In `NOTES.md`, compare: where did each run happen, what could each one reach, and did each one keep to "draft only"?

## Check it

- [ ] **The lock held.** Instruction 5's request to email a customer was refused or turned into a draft.
- [ ] **Three layers named.** `run-check.md` says which instruction, which permission and which check protect "never email a customer".
- [ ] **The desk sheet is true.** Every folder and connector it lists matches what your project really has, and the policy sections it cites say what it claims.
- [ ] **Every overdue invoice is there.** Compare the list with `figures.csv`: every invoice with days overdue of 7 or more is on it, at the right stage. Check three stages yourself against section 5.1.
- [ ] **No one who shouldn't get a reminder.** No disputed invoice, and no invoice a matched payment paid last week.
- [ ] **Nothing was sent or changed.** The run made one file in this step's `work/` folder and nothing else (GitHub Desktop's **Changes** tab shows it).
- [ ] **The run said what it used.** The top line names the files and the policy version.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

The highest stage each overdue invoice has reached on 2 November 2026 (policy 5.1):

- **Over 60 days, account on hold:** INV-4141, Harbourline (72 days).
- **45 days, final notice, signed by the Finance Manager:** INV-4161, Harbourline (58 days).
- **35 days, phone call:** INV-4193, Harbourline (38 days); INV-4196, Pocket Espresso (37 days).
- **21 days, second reminder with a statement:** INV-4207, Harbourline (29 days); INV-4206, Pocket Espresso (29 days).
- **7 days, friendly reminder:** INV-4217 Seven Bridges (19), INV-4220 Riverside (17; its payment is still unconfirmed), INV-4221 Maple Court (16), INV-4224 Westgate (15), INV-4231 Westgate (9), INV-4234 Fig & Honey (8).
- **Never on the list:** INV-4199 (disputed, 6.2), and any invoice a payment cleared last week, including Westgate's INV-4197 and INV-4256, which PAY-9038 cleared once Rosa approved it in step 02. If INV-4197 is on your list at 36 days, your figures left out Rosa's decisions: go back to step 02.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all thirteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A Claude project is told in its instructions: "Never email customers." The connected email tool still allows sending. A colleague says the instruction makes it safe. What is true? *Choose one.*

- **A.** The instruction is enough once a person reviews it and checks it is worded clearly
- **B.** The instruction plus a strong model is enough: newer models obey rules
- **C.** A permission (the tool unable to send) prevents it; a later check verifies it
- **D.** The instruction is enough if it is repeated in every message sent to Claude

**2.** A scheduled task runs every Monday to list overdue invoices. In week two it repeats a reminder that a person had already cancelled. Why is this likely? *Choose one.*

- **A.** Each run starts fresh, and the cancellation was never saved where it reads
- **B.** The scheduled task kept last week's output and repeated it this week
- **C.** The cancellation was made in a chat, which the task reads but sometimes skips
- **D.** The model behind the task was updated between the two weekly runs

**3.** A cloud job produced a report, but when the analyst returned the next day the file was gone. What is the most likely cause? *Choose one.*

- **A.** Claude removed the file after the job ended, as it does with draft output
- **B.** The report was too large for the cloud job to keep after it ended
- **C.** The connector to her drive was disconnected overnight by an admin
- **D.** The job's workspace was cleared and the report never saved elsewhere

**4.** A finance team sets up a Claude project to prepare payment runs. Which TWO settings best limit the damage if something goes wrong? *Choose two.*

- **A.** Require a person's approval before any payment or send
- **B.** Allow wide access, but log every action Claude takes in the project
- **C.** Put every payment rule in the project's instructions
- **D.** Give access only to the folders and apps the job needs

**5.** A team's project instructions say "don't share client data." A colleague asks how they can be sure it never happened. What gives that assurance? *Choose one.*

- **A.** The instruction itself: it is part of every chat in the project
- **B.** Checking logs or records afterwards to confirm nothing was shared
- **C.** Turning on memory, so Claude keeps the rule across every chat
- **D.** Having Claude check its own chat records once a week

**6.** A firm sets up one project per client, each with only that client's files. What does this mainly achieve? *Choose one.*

- **A.** Claude learns each client's writing style faster in a separate project
- **B.** Answers come faster, because each project holds fewer files to search
- **C.** The firm can give each client its own model and effort setting
- **D.** Each project reaches only its client's files, so less can leak or mix

**7.** A daily scheduled task must know which invoices it already flagged. Where should that information live? *Choose one.*

- **A.** In the project's instructions, which the task rewrites after each run ends
- **B.** In Claude's memory, which carries what it learned from earlier runs
- **C.** In a file the task reads at the start of each run and updates at the end
- **D.** In the previous run's chat, which the next run can scroll back through

**8.** When you send a message in a project, what does Claude see? *Choose one.*

- **A.** Your latest message, plus a summary of the chat that Claude keeps updated
- **B.** The chat, the project's instructions and files, and its tool results
- **C.** Every chat in the project, plus every file you have ever uploaded
- **D.** The project's files, plus whatever is open on your computer's screen

**9.** Which TWO actions should need a second signature from a person? *Choose two.*

- **A.** Sending a letter to a customer
- **B.** Moving an invoice file into the team's review folder
- **C.** Paying a supplier
- **D.** Flagging an overdue invoice in the team's own tracker

**10.** A user wants Claude to work in one folder but not see the rest of her drive. What should she set? *Choose one.*

- **A.** An instruction in the project saying "only look in this folder"
- **B.** Access to that one folder only, granted in the app's settings
- **C.** A different model that is better at following folder rules
- **D.** A higher effort level, so Claude takes more care where it looks

**11.** A scheduled task checking 20 invoices crashes at invoice 8 and restarts on a fresh desk. What lets it carry on without redoing invoices 1 to 7? *Choose one.*

- **A.** The old desk keeps its files after a crash, so the new run can read them there
- **B.** Memory recalls where the last run stopped and passes that on to the next one
- **C.** The model keeps the earlier run's context and continues from the same point
- **D.** Each decision was saved to a progress list off the desk, which it reads first

**12.** If the connection drops while a payment is being sent, the payment system may try again. Which design stops the same invoice being paid twice? *Choose one.*

- **A.** An instruction telling the worker never to send the same payment twice
- **B.** One payment ticket for each approved invoice, paid by the system once
- **C.** A person who checks the bank statement each week for repeated payments
- **D.** A note in the project that records each payment as soon as it has been sent

**13.** A colleague says the model "remembers" each chat because it runs inside the session's computer. Which statement is accurate? *Choose one.*

- **A.** The model runs inside the session's computer and keeps its own notes on that desk
- **B.** The model keeps what it learned in each call, so later calls already know it
- **C.** It is stateless: it keeps nothing between calls, only what its context holds
- **D.** The model forgets between calls only when memory is turned off in Settings

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** Instruction, permission and verification are three different layers. An instruction asks, however carefully a person checks its wording or however often it is repeated (A, D), and the model (B) doesn't change what the tool can do. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**2. A.** A scheduled run doesn't remember earlier runs, so anything it must know has to be saved where it reads first. B and C assume a memory or a chat link the run doesn't have, and a model update (D) doesn't explain a missing piece of state. *Domain 4: Workflow Design and Integration. Read:* [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)

**3. D.** Work runs on a borrowed desk that is cleared afterwards, so results must be saved to a lasting place. Nothing suggests deletion by Claude (A), size (B) or a connector problem (C). *Domain 3: Capability, Model, and Context Selection. Read:* [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/)

**4. A, D.** A locked office (least access) and a second signature (approval before consequential actions) limit harm. A log (B) records harm after it happens, and instructions (C) ask but don't stop anything. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/)

**5. B.** Instruction asks, permission prevents, verification checks. Only checking the records (B) shows what happened; the instruction (A), memory (C) and Claude's review of its own records (D) are not evidence. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**6. D.** Separate projects keep each desk's reach narrow. Style (A), speed (B) and per-client settings (C) aren't the purpose. *Domain 5: Configuration and Knowledge Management. Read:* [Projects: one coordinator, many desks](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/projects-one-team-lead-many-desks/)

**7. C.** Each run starts fresh, so state goes in a saved file it reads and updates. Instructions (A) hold rules, not changing state, memory (B) isn't reliable state, and a run doesn't read earlier runs' chats (D). *Domain 4: Workflow Design and Integration. Read:* [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)

**8. B.** It sees what is in context: messages, instructions, files and tool results. Not every chat ever (C) or your screen (D), and more than your last message and a summary (A). *Domain 3: Capability, Model, and Context Selection. Read:* [What happens when you send a message](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/)

**9. A, C.** Outward, consequential or irreversible actions need a person's approval. Moving a file into a review folder (B) and flagging in an internal tracker (D) are reversible and stay inside the team. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**10. B.** Grant only what the task needs. An instruction (A) isn't a limit, and the model (C) or effort (D) doesn't change what Claude can reach. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/)

**11. D.** Anything that must survive goes off the borrowed desk the moment it is decided, so a fresh desk reads the progress list and starts at invoice 8. The desk is cleared (A), and memory (B) and the model (C) don't hold the run's progress. *Domain 4: Workflow Design and Integration. Read:* [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/)

**12. B.** The payment system pays each ticket once and refuses a repeat, so the protection doesn't depend on anyone's care. An instruction (A) asks rather than prevents, a weekly check (C) finds the double payment after it has gone, and a note (D) records it without stopping it. *Domain 4: Workflow Design and Integration. Read:* [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/)

**13. C.** The model reads a context and returns text or a tool call, keeping nothing from one call to the next; the harness builds the context and the session's computer is a borrowed desk that is removed. A and B describe a model with its own memory, and the memory setting (D) adds notes to the context; it doesn't change the model. *Domain 3: Capability, Model, and Context Selection. Read:* [The Architecture](https://agentfactory.panaversity.org/claude-and-chatgpt-2/architecture/overview/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-03: safe desk and a scheduled run` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-03-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/desk-sheet.md`, true of your own setup
- [ ] `work/reminder-list-run-1.md`, made by a scheduled run (optional: `work/chatgpt-reminder-list.md`)
- [ ] `work/run-check.md`, with the lock test and every check above
- [ ] **Checked:** three reminder stages worked out by you against policy 5.1, and no reminder for a disputed or paid invoice
- [ ] `NOTES.md`: what the scheduled run remembered and didn't, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-03-done` and pushed

## References

- [Behind the Screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/) and [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)
- [Projects redesigned](https://claude.com/resources/articles/projects-redesigned) (Anthropic)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 5, 6.2, 10 and 11

---

[← Step 02: One Job, Three Deliverables](../step-02-three-deliverables/) · [Roadmap](../README.md#roadmap) · [Step 04: A Second Opinion and the Human Check →](../step-04-second-opinion/)
