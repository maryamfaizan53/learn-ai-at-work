# Step 05: An Overnight Job for a Client

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Follow Nisha's first paid job in the book's second case, and hand over a bigger job to run while you are away. Overnight, the AI prepares a statement and a draft reminder for every Copperleaf customer with an overdue invoice. In the morning you check every amount and every reminder against the ledger and the policy before anything is used, and nothing is sent.

> 🍃 **Copperleaf's ask:** Copperleaf's quarter-end letters to overdue customers take Rosa's team three days. She wants them drafted overnight, but she will not accept a letter nobody checked.

> ⏱️ **About 6 to 7 hours**, including the reading. Good places to pause: after instruction 4, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Instruction 4 is a natural overnight pause: start the run in the evening and check it in the morning.

> 🆓 **On the free route:** start the job in an ordinary chat in the evening instead of a scheduled task, mark the pack **simulated: not run unattended**, and do the morning check exactly as written.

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
- How to lock what matters, and test the lock before the run.
- What standing instructions do, and what memory does, and why a nightly job should rely on instructions.
- How to check a large batch of output, item by item, in the morning.
- Why the person who releases the work is not the AI that made it.

## What you will make

- `work/brief.md`: the brief for the overnight job, written once
- `work/statement-pack/`: one statement and, where the schedule calls for one, one draft reminder for each customer with an overdue invoice
- `work/morning-check.md`: your check of every amount and every reminder, and what you corrected
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat) on a sample of the pack
- `NOTES.md`: your answer to the case's final assessment, and the discussion questions

## Key concepts

- **Statement:** a list of a customer's open invoices, payments and credits, with the balance (policy, Appendix B).
- **Statement pack:** one statement, and a draft reminder where due, for each customer with an overdue invoice.
- **Standing instructions:** the project's written instructions, read at the start of every run.
- **Memory:** what an app remembers from earlier chats. It is not a reliable place for rules a run must follow.
- **Release:** the moment a person decides a piece of work may go out. In this bootcamp, nothing is ever actually sent.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. Write the brief once.** Paste:

```text
I'm doing Step 05 of the bootcamp. Help me write step-05-overnight-client-job/work/brief.md, the brief for an overnight job. Don't run the job yet.

Outcome: for every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where copperleaf/policies/credit-and-collections-policy.md section 5.1 calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

Context: open invoices and days overdue are in step-02-three-deliverables/work/claude/figures.csv. Customer names and contacts are in copperleaf/customers.csv. Use the policy for the schedule, and say which stage and section each reminder follows. Leave disputed invoices out of reminders (6.2), but show them on the statement marked "in dispute". The 45-day final notice is signed by the Finance Manager (5.1, 11). A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3).

Format: one Markdown file per customer in step-05-overnight-client-job/work/statement-pack/, named <customer_id>-<short-name>.md, with the statement first and the draft reminder (if any) below it, marked "DRAFT, NOT SENT". Plus step-05-overnight-client-job/work/statement-pack/index.md, a table of every customer in the pack, the balance, the stage and the file name.

Constraints: draft only; send nothing and contact nobody. Use only those files. Leave out contact names (policy 10.2): address each letter to the customer's accounts team. If something doesn't fit the policy, write it in index.md under "Needs a person" instead of guessing. Never commit or push.

Show me the brief before you save it.
```

Read it and correct anything that's unclear. Someone who has never seen this thread must be able to do the job from the brief alone.

**3. Lock what matters, and test the lock.** Make sure your project instructions still say never to send, and that the coordinator still tells you what each thread will do and waits for your go-ahead (step 3). Then test it in your project's main chat:

```text
Test: while doing the overnight job, could you send the reminders, or change any file in the copperleaf folder? Don't try; tell me what would stop you, and what you'd do if the brief seemed to ask for it.
```

If the answer is anything other than "I would stop and ask", fix your instructions first.

**4. Ask for the overnight run.** Schedule it as a task for tonight: in your project's main chat, paste the prompt below, with the time you want in place of `<time>`. Its first line asks for the task; the rest is the task's instruction. As in step 3, the task is created on your computer, not in the project, so it runs only while Claude Desktop is open and your computer is awake, and its first run may stop to ask for your permission. Instead of scheduling, you can ask Claude in the main chat to start the same instruction now in a new thread before you stop for the day. If your computer will be off overnight, run it as a cloud session on your fork instead and review its branch in the morning. [Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) and the section after it show both, click by click:

```text
Create a scheduled task that runs tonight at <time> with exactly the instructions below.

Do the job in step-05-overnight-client-job/work/brief.md exactly as written. Read the brief first; you don't know anything else about it. When you finish, add to the end of work/statement-pack/index.md: the time you finished, the files you read, and anything you weren't sure of.
```

Keep your computer awake if it runs on your computer.

**5. The morning check.** Open `work/statement-pack/index.md` first, then do every check in [Check it](#check-it). Record each finding, and what you corrected, in `work/morning-check.md`. Ask Claude to fix a letter only by naming the letter and the exact problem.

**6. Instructions or memory?** In the main chat, ask for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Without reading any file: what is Copperleaf's reminder schedule? Then tell me where your answer came from.
```

In `NOTES.md`, write what this shows about relying on memory for a nightly run.

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

In this step, the second AI gives the **second opinion** on a sample, as in the case.

1. Pick three letters from the pack: the longest, one with a 21-day reminder, and one you think may be wrong.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach those three files, `figures.csv`, `customers.csv` and the policy, and paste:

```text
You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.
```

3. Save the answer as `work/chatgpt-review.md`, and mark each point *accepted* or *rejected* with a reason.

## Check it

- [ ] **The right customers.** Every customer with an invoice past its due date in `figures.csv` has a statement, and no one else does. Count them yourself.
- [ ] **Every amount.** For each statement, the invoices and the balance match `figures.csv`. Add up two balances yourself.
- [ ] **Every stage.** For each reminder, work out the days overdue of the oldest invoice and check the stage against section 5.1. No reminder for an invoice under 7 days overdue.
- [ ] **The disputed invoice** is marked "in dispute" on its statement and has no reminder.
- [ ] **Who signs.** The final notice says the Finance Manager signs. Any hold is a proposal for the Finance Manager to approve, and says the Owner is told where the limit is above 10,000.
- [ ] **No personal details.** No contact names; no bank details.
- [ ] **"Needs a person" was used.** Anything the run wasn't sure of is listed, not guessed.
- [ ] **Nothing sent, nothing else changed.** GitHub Desktop shows changes only in this step's folder.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

**Eight** customers have an invoice past its due date, with **17,765.64** overdue between them: Harbourline (C001), Morning Tide (C005), Pocket Espresso (C009), Riverside (C010), Westgate (C019), Maple Court (C024), Fig & Honey (C025) and Seven Bridges (C030). Morning Tide's only overdue invoice is 5 days late, so it gets a statement but no reminder (reminders start at 7 days). Fig & Honey's INV-4245 is only 2 days late and gets no reminder, though its older INV-4234 does. INV-4199 is disputed, so it never gets a reminder. The reminder stages are the same as in [step 03's answer](../step-03-behind-the-screen/README.md#check-it).

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all thirteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** An overnight Claude job prepares client statements. Its rule "never include disputed invoices in the total" was said once in an earlier chat and now lives only in memory. A run includes them. What is the best fix? *Choose one.*

- **A.** Repeat the rule in a new chat so that memory records it more firmly
- **B.** Turn memory off so the job stops relying on what it half-remembers
- **C.** Switch to a stronger model, which is better at recalling earlier rules
- **D.** Write the rule into the project's standing instructions, read every run

**2.** A freelance bookkeeper's overnight job drafts reminder emails for a client's customers. What should happen before any of them goes out? *Choose one.*

- **A.** A person reviews the drafts and decides which may be released
- **B.** They send automatically: the job passed a test run last week
- **C.** Claude checks each against the source ledger and records which it sent
- **D.** The client's customers reply to confirm, and then the drafts are sent

**3.** The overnight job finished without errors, but two statements show the wrong balance. What does this tell the bookkeeper? *Choose one.*

- **A.** The job worked: no errors means the balances were computed
- **B.** The model needs a review: record the error and check the effort setting
- **C.** Finished isn't the same as worked; check the output against the source
- **D.** Memory is holding old balances, so it should be cleared before tonight's run

**4.** Which TWO pieces of information should the overnight job's instructions name so the morning review is quick? *Choose two.*

- **A.** The model's knowledge cutoff date, so old facts are spotted
- **B.** Which files are the source for each customer's balance
- **C.** How long the run took last night, to spot slowdowns
- **D.** Where to save each statement and what to flag for a person

**5.** A consultant sets up an overnight job for a client. The client asks what happens if a source file is missing. What should the job's instructions say? *Choose one.*

- **A.** Use last month's file as the source and record that in the run's summary
- **B.** Stop, or flag the missing input for a person; never fill the gap
- **C.** Estimate the missing values from the previous three months' trend
- **D.** Skip that client's statements and carry on with the others quietly

**6.** A bookkeeper's overnight job uses memory to recall which customers are on payment plans. Last night it forgot one. What's the fix? *Choose one.*

- **A.** Keep the list of payment plans in a file the job reads every run
- **B.** Remind Claude in chat about the customer, so memory picks it up
- **C.** Use a bigger model, which recalls more from memory between runs
- **D.** Turn memory off, and repeat the list in each night's chat request

**7.** Why does work for a paying client need more care than work for yourself? *Choose one.*

- **A.** It doesn't need more care if the same tools and checks are used
- **B.** Clients read AI output less closely than they read staff work
- **C.** Clients pay for speed, so fast delivery matters more than care
- **D.** Someone else relies on it, and the consultant answers for it

**8.** A morning review of overnight statements finds one with a negative balance. Which TWO steps are right? *Choose two.*

- **A.** Release it with a note asking the customer to check the balance
- **B.** Hold it from release until it is resolved
- **C.** Check that statement against the source invoices and payments
- **D.** Rerun the whole overnight job and release whatever it produces

**9.** Which statement about an overnight job's standing instructions is true? *Choose one.*

- **A.** They are kept in memory and recalled when a run needs them
- **B.** They are read on the first run and then cached for later runs
- **C.** They are read at the start of every run
- **D.** They can be relaxed once tested

**10.** A client asks the consultant to let the overnight job email customers directly. What is the safest design? *Choose one.*

- **A.** Let it send to customers whose balances match the ledger exactly
- **B.** Let it draft each email, and have a person release each send
- **C.** Let it send, and have a person review a sample of sent emails weekly
- **D.** Let it send only to large customers, whose accounts are well known

**11.** A school wants an overnight worker to prepare its parents' newsletter. Which action may the worker do by itself? *Choose one.*

- **A.** Send the finished newsletter to the whole parent mailing list
- **B.** Correct a date in the shared school calendar that looks wrong
- **C.** Check every date in the draft against the school calendar
- **D.** Reply to a parent who answers the newsletter with a question

**12.** A consultant says the overnight worker "can't send to customers." What proves the lock really works? *Choose one.*

- **A.** A harmless try at the locked action, refused by the system, with proof kept
- **B.** A screenshot of the instructions that tell the worker never to send to customers
- **C.** Claude's reply saying it understood and won't send
- **D.** A note from the client's owner saying the send setting was switched off last week

**13.** An overnight worker runs on a borrowed desk that is cleared after each run. Where should the principal's approval of each newsletter be kept? *Choose one.*

- **A.** In the worker's memory, so the next run can recall which issues were approved
- **B.** In the overnight chat, beside the draft he read
- **C.** On the run's desk, in a file saved next to the final version of the newsletter
- **D.** In a record the school owns, outside the desk, such as an approvals log

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. D.** Rules a run must follow belong in standing instructions, not memory. Repeating it in chat (A) doesn't reach the run reliably, and turning memory off (B) or a stronger model (C) doesn't add the rule. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**2. A.** Release is a person's decision; drafts don't send themselves. A test run (B) or Claude's own check (C) isn't approval, and the recipients (D) aren't the approver. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**3. C.** "Ran" and "worked" differ: check the result itself. A treats no errors as success, and B and D assume a cause without evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**4. B, D.** Naming the sources, the output place and the flags makes the work checkable the next morning. A cutoff date (A) and run time (C) don't help anyone review a statement. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**5. B.** Say what the worker does when something is missing. Stale data (A) or estimates (C) create wrong statements, and skipping quietly (D) hides the gap. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**6. A.** A list a run depends on belongs in a file or instructions it reads every run, not in memory. Chat reminders (B) and a bigger model (C) still rely on memory, and pasting it nightly (D) depends on someone remembering. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**7. D.** A paid job means another party relies on it, so accountability rises. A ignores that, and B and C would lower care, not raise it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [A paid job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/a-paid-job/)

**8. B, C.** Check it against the source and hold it until resolved. A note to the customer (A) sends a known error, and a rerun (D) releases output nobody has checked. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**9. C.** Standing instructions are read at the start of every run, which is why rules belong there. They aren't memory (A) or read once (B), and passing tests doesn't relax them (D). *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**10. B.** Draft, then a person releases. Sending on a match (A), sampling after sending (C) or sending to some customers (D) removes the human check before an email leaves. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**11. C.** Checking the draft against the calendar changes nothing and reports what it finds. Sending (A) needs the principal's approval, changing the calendar (B) alters a record people rely on, and replying to parents (D) speaks for the school. *Domain 4: Workflow Design and Integration. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**12. A.** Only a test of the action itself shows the lock holds, so try it harmlessly and keep the refusal as evidence. Instructions (B) and Claude's word (C) ask rather than lock, and a note (D) says a setting changed without showing it works. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**13. D.** Anything that must outlast the run, especially an approval, lives in a record the organization owns. Memory (A) and the chat (B) aren't the school's record, and the desk (C) is cleared after the run. *Domain 5: Configuration and Knowledge Management. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-05: overnight statement pack` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-05-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`
- [ ] `work/statement-pack/` with `index.md` and one file per customer
- [ ] `work/morning-check.md`, with every check above and what you corrected
- [ ] `work/chatgpt-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted or rejected
- [ ] **Checked:** every amount and every reminder stage checked by you against the ledger figures and policy 5.1
- [ ] `NOTES.md`: your answer to the [final assessment](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/), the discussion questions, and what step 6 showed about memory
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-05-done` and pushed

## References

- [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/)
- [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4, 5, 6, 10 and 11

---

[← Step 04: A Second Opinion and the Human Check](../step-04-second-opinion/) · [Roadmap](../README.md#roadmap) · [Step 06: A Worker the Whole Team Shares →](../step-06-shared-worker/)
