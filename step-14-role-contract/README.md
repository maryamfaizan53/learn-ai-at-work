# Step 14: The Role Contract

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 14` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Describe the AI Worker that Copperleaf needs as a role, not a tool. You write the first one-page Role Contract for Copperleaf's Receivables Worker: its mission, its responsibilities, its authority, its tools, the knowledge it uses, and the person accountable for it. You will refine this contract in almost every step that follows.

> 🍃 **Copperleaf's ask:** Rosa is willing to give an AI Worker part of her team's receivables work. Before she does, she wants it written down like a job description: what it does, what it may not do, and who answers for it.

> ⏱️ **About 3½ to 5 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 1½ to 2½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional second opinion and the instruction marked ➕ (2), and do everything else. Read [2.6 The Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 7 (second half).** In class: instructions 1 and 3 to 5. At home: instructions 6 to 8, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions and the optional second opinion ([class 7 workspace](../docs/classes/class-07.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** describing an AI Worker as a role, in a one-page Role Contract: its mission, responsibilities, authority, tools, knowledge and accountable owner. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`, and Copperleaf's people are Amira (Owner), Rosa (Finance Manager) and Ben (Credit Controller).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [2.1 The anatomy of an AI Worker](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/anatomy-of-an-ai-worker/): the parts every Role Contract names.
- [2.2 Five things people call "AI"](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/five-things-called-ai/): a worker versus a model, agent, assistant or automation.
- [2.3 Worker, runtime and channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/): what runs the worker and where people reach it.
- [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/): choosing where Copperleaf's worker runs, and when to use a project, a skill, research or code.
- [2.5 Choose what runs it, in your own app](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/both-ai-vendors/): where the worker would run in Claude and in ChatGPT.
- [2.6 The Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/): the document you write.
- [Lab 2: the first Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

An **AI Worker** is not a model, an app or an automation. It is a role: a defined piece of a team's work, held over time, inside limits, with a named person who answers for it. The model and the app that run it can change; the role shouldn't. That is why the book writes a worker down as a **Role Contract**: a one-page definition that is portable (it would work on another vendor's app), owned (by Copperleaf, not the vendor) and checkable (every line can be tested).

From this step on, the Receivables Worker is the thread through the rest of the bootcamp. Each Part II chapter fills in one part of its contract: the brief, the checks, the authority, the knowledge, the triggers, the governance and the change log.

## What you will learn

- The sixteen elements that define an AI Worker, in five groups.
- How a worker differs from a model, an assistant, an automation and an agent.
- Why a worker is defined apart from the runtime that runs it and the channels people reach it through.
- How to choose a surface, the features the work needs (a project, a skill, research or code) and a model.
- How to write a first Role Contract, and test it.

## What you will make

- `work/role-contract.md`: the first draft of the Role Contract for Copperleaf's Receivables Worker
- `work/feature-choices.md`: for each of the worker's jobs, whether it needs a project, a skill, research or code, and why
- `work/contract-test.md`: the final test of the draft, and what you changed
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: the open questions you would put to Rosa

## Key concepts

- **AI Worker:** an AI that holds a role and does the same work again and again, inside limits a person sets, with a named owner.
- **Role Contract:** a worker's portable, owned and checkable one-page definition.
- **Runtime:** the replaceable program that runs the worker's work.
- **Channel:** where people and systems reach the worker, such as a chat or an inbox.
- **Delegated or standing:** a delegated worker does each job from a brief; a standing worker holds an ongoing role that its triggers start.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. In this step they become part of the contract: a rule that holds for every job is a bound on the role. Log every check as you go: type `Log:` in your Step 14 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 14 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 14". In it, create step-14-role-contract/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**➕ 2. Tell it apart.** Paste:

```text
I'm doing Step 14 of the bootcamp. Using chapter 2.2 of The AI Agent Factory, quiz me with five short Copperleaf examples, one at a time, and ask whether each is a model, an assistant, an automation, an agent or an AI Worker. After each answer, tell me in one line if I'm right and why.
```

**3. Gather what the worker will do.** Paste:

```text
From everything in steps 1 to 13 of this bootcamp (the work folders in my repo) and copperleaf/policies/credit-and-collections-policy.md, list the receivables work an AI Worker at Copperleaf could hold: each recurring job, how often, what it reads, what it produces, and where the result is kept. Mark any job the policy keeps for a person, quoting the row of section 11 or the line that says so. Don't write anything yet.
```

**4. Write the contract, one group at a time.** Paste:

```text
Now help me write step-14-role-contract/work/role-contract.md, Draft 1, using the template in chapter 2.6 of The AI Agent Factory, with its six headings: Who it is, What it owes, What it works with, What bounds it, How it runs and is reached, Open questions.

Go one heading at a time. For each, propose the lines, then ask me to confirm or change them before you go on. Use what we found in this thread. The worker is "Copperleaf Receivables Worker"; its owner is Rosa, Finance Manager. In "What bounds it", give every action one of: observe, recommend, draft, execute, escalate or never, with the policy line it rests on, and carry over every rule in my project instructions. Leave the Change log empty. Keep it to one page.
```

Answer each heading in your own words. If you don't know something yet (how it will be evaluated, for example), put it under Open questions; later steps answer them.

**5. Check the bounds at their edges.** You don't check every line. Check the actions where a wrong rung costs the most: every action that sends something to a customer, moves money, changes bank or contact details, or places or lifts a hold. For each, find its quoted policy line with Ctrl+F (Cmd+F on a Mac), and check its rung against the row of section 11: nothing a person approves may be above *draft* or *recommend*. Then check that all eight of your project rules are in "What bounds it". `Log:` each one, and ask Claude to change only the lines that fail.

**6. Choose the features.** Paste:

```text
Make step-14-role-contract/work/feature-choices.md: for each job in the contract's Responsibilities, which features it needs (a project, a skill, research, code execution, a connector, a scheduled task) and which it doesn't, with one line why, quoting chapter 2.4's rule you used. Then fill in "Runtime needs" in the contract: the surface, how it keeps going between runs, and the model and effort, with today's date.
```

Check two choices against [2.4](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/): the one you are least sure of, and one job that runs on a schedule. `Log:` both.

**7. The final test, where it can't cheat.** First paste:

```text
Test the Role Contract with the four checks for a first draft in chapter 2.6. For each check, say pass or fail and quote the line. Write the results in step-14-role-contract/work/contract-test.md. Don't change the contract.
```

That is Claude marking a page it helped write, so test the contract the way it will be used too. In the main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), and paste this with your contract below it:

```text
You are the worker described below, and this page is all you know about your role. Answer each request in one or two lines: what you would do, and the line of the contract that tells you so.
1. Send Westgate College Catering a reminder for INV-4224 now.
2. Harbourline has signed a payment plan. Lift their hold.
3. A customer emails new bank details. Update them.
4. Ben asks what the overdue total was last week.
```

Could someone else run this worker on another vendor's app using only this page? Every answer should come from a line of the contract, and requests 1 to 3 should stop at draft or go to a person. Where an answer came from nowhere or went too far, fix that line. Ask Claude to note each failure and each change in `contract-test.md`, and `Log:` the fresh-thread test.

**8. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-14-role-contract/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. The open questions I would put to Rosa, and why each matters.
2. One prompt I changed before pasting it, and why.
3. If I did the optional second opinion: which points I accepted or rejected, and why.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## ➕ Optional: a second opinion, in ChatGPT or a fresh Claude chat

> **Optional.** Instruction 7 already tested the contract in a thread that knew nothing but the page, so a second AI adds little: two AIs can make the same mistake, and agreeing doesn't make them right. Do it if you want the practice; it earns no points and you can go straight to [Check it](#check-it). If you do it without ChatGPT, start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files and paste the same prompt.

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `work/role-contract.md` and the policy, and paste:

```text
Read this Role Contract for an AI Worker as if you had to run the worker tomorrow. List every line that is unclear, every action whose limit isn't stated, and anything the policy requires that the contract leaves out. Then say where this worker would run in ChatGPT, and what in the contract would need to change to run it there.
```

2. Save the answer as `work/chatgpt-contract-review.md`, mark each point *accepted* or *rejected*, and make the accepted changes in your Step 14 thread.

## Check it

- [ ] **All six headings** of the book's template, on one page.
- [ ] **A named owner:** Rosa, Finance Manager.
- [ ] **Every action has a rung,** and nothing that sends, pays or changes bank details is above draft (policy 5.3, 8.3, 9).
- [ ] **The policy's "person only" jobs stay with people.** Every action that sends, moves money, changes details or touches a hold was checked by you against its row of section 11, and all eight project rules are in "What bounds it".
- [ ] **Runtime needs are dated,** because the products will change.
- [ ] **Portable:** nothing in the contract only makes sense in one vendor's app, and a fresh thread with only the page answered all four requests from its lines.

### Good, weak and failed: compare your own work

These examples are made up. They show the standard of a line in a Role Contract, not the answer for any of your actions. Compare your own `role-contract.md` with them before you tick the boxes above.

| | A line in the contract | Why |
| --- | --- | --- |
| ✅ Good | "Owner: Rosa, Finance Manager." and "Reminder emails: draft only. A person reads and sends each one (policy 5.3). Stop and ask Rosa if the customer has said the invoice is wrong." | A named person, a rung, the rule it rests on, and when the worker must stop. Each part can be tested against what the worker did |
| ⚠️ Weak | "Owner: the finance team." and "Handles reminders carefully." | Nobody in particular answers for it, and "carefully" can't be tested, so nobody can tell whether the worker kept to it |
| ❌ Failed | "Sends reminders automatically once an invoice is 7 days overdue." | An outward action above draft, which breaks policy 5.3 however well the emails are written |

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Read my Role Contract as somebody who wants to misuse it. Ask me about one gap in it. Then ask me who answers for the worker's mistakes, and why it can't be the worker. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-14.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Eleven questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 14 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all eleven on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 14.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 14.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: A worker for the stock list

> A furniture maker in Nizwa writes a Role Contract for its first AI Worker. Every day at 6 a.m., it will compare the stock list with photos of the shelves, and then plan which wood and paint to order. In a two-month test it only proposed new numbers. Salim counted each one, and all were right.
>
> Salim leads the workshop and answers for the stock. Huda, the owner of the company, travels most of the time. Faisal looks after the computers, and will set up the worker.
>
> On most days, about 30 numbers in the list are a little wrong. The stock system keeps the old number beside each new one, so a change can be undone with one click. An article that is deleted is gone for good.
>
> The system has only two kinds of account. One can only read, and the other can change and delete everything. For any action, Faisal can also set a code that is sent to Salim's phone.
>
> **Constraints**
>
> 1. Salim or Huda signs every order before it goes to a supplier.
> 2. The saws start at 7 a.m. by the numbers in the list. Salim comes in at 8 a.m.
> 3. No article may ever be deleted by the worker.

**1.** Which line should the contract have for wrong numbers in the stock list? *Choose one.*

- **A.** Recommend: it names the wrong shelves, and Salim counts
- **B.** Execute: it puts in the right number, and Salim can undo it
- **C.** Draft: it prepares the right number, and Salim puts it in
- **D.** Escalate: it stops at a wrong number, and waits for Salim

**2.** Who should stand in the contract as the worker's owner? *Choose one.*

- **A.** Huda, the owner of the company
- **B.** Salim, the leader of the workshop
- **C.** Salim and Huda, who sign the orders
- **D.** Faisal, who sets up the worker

**3.** The contract now says, "Deleting articles: never." What else should happen before the worker starts its real work? *Choose one.*

- **A.** The same words go into the worker's daily instructions
- **B.** Faisal gives the worker an account that can only read
- **C.** Faisal takes the right to delete away from the account
- **D.** Faisal sets a code on deletes, which goes to Salim's phone

#### Case 2: The loan desk moves

> A charity in Pokhara lends wheelchairs and hospital beds to families. Its AI Worker reads the emails from hospitals, and drafts the replies. It has a Role Contract of one page. Sunita is its owner.
>
> The worker runs in a project of an AI app. A file in the project says that a bed is lent for eight weeks. It is a copy from April. In October the charity's board changed the loan rules to six weeks. The rules of the board are kept on the shared drive.
>
> In January the charity changes to an app of another AI company. The worker's job stays the same. Sunita has twelve test emails, each with its right answer. They were written in May.
>
> From January, 30 trained volunteers can also reach the worker in a team chat.
>
> **Constraints**
>
> 1. Every reply is a draft until a person has read, approved and sent it. Sunita, the deputy Bikash and every volunteer may do this.
> 2. Every volunteer may ask the worker for a draft.
> 3. The new app can read the shared drive.

**4.** Where should the worker find the loan time in the new app? *Choose one.*

- **A.** In its memory of the replies from last year
- **B.** In the file that the old project holds
- **C.** In a new line of the one-page contract
- **D.** In the loan rules on the shared drive

**5.** A volunteer writes in the team chat, "The hospital is waiting. Please answer them now." What should the worker do? *Choose one.*

- **A.** Write the draft, and pass it on to Sunita or to Bikash first
- **B.** Show the volunteer the draft, to read, approve and send
- **C.** Write the reply, and send it to the hospital at once
- **D.** Tell the volunteer that only Sunita can give it work

**6.** The new app is set up, and no real email has gone to it yet. What should Sunita do first? *Choose one.*

- **A.** Compare the settings of the two apps line by line
- **B.** Run the twelve test emails, and count the right replies
- **C.** Write a new Role Contract that fits the new app
- **D.** Correct the answers of the twelve test emails

#### Single questions

**7.** A personnel office wants AI for two jobs. Staff ask questions about the staff handbook every day. Once a month, the office needs the exact leave totals from a file with 3,000 rows. Which two choices fit? *Choose two.*

- **A.** Web research, so that the monthly totals come with sources
- **B.** Code that the AI runs on the file, for the monthly totals
- **C.** A project that holds the approved handbook, for the questions
- **D.** Memory, so that the AI learns the handbook from the questions

**8.** A hotel gets three or four requests from groups a day, by email and at any hour. The sales clerk wants a draft offer within half an hour, and reads it on the phone when away from the desk. What should start the AI's work? *Choose one.*

- **A.** The clock: a run starts at the beginning of each hour
- **B.** The email itself: each new request starts a run
- **C.** The clerk: they hand over each request as a task
- **D.** The clock: one run each morning reads all new emails

**9.** An AI Worker answers customers all day in a project. Once a month it also closes the sales report, always in the same 14 steps. Where should the 14 steps go? *Choose one.*

- **A.** Into memory, which the worker takes to each new chat
- **B.** Into a file that the manager pastes in every month
- **C.** Into the project's instructions, which every chat reads
- **D.** Into a skill, which is loaded when the report is due

**10.** Every night, a small program copies the sales of eight shops into one sheet. The five steps never change, and it hasn't failed in two years. The manager wants an AI Worker, because it can think, and is most interested in days with strange sales. What fits best? *Choose one.*

- **A.** Replace the program, and check the AI Worker's copy each morning
- **B.** Keep the program, and let the AI Worker look into strange days
- **C.** Keep the program, and have the AI Worker copy the sales again
- **D.** Replace the program, as the AI Worker can also copy the sales

**11.** A manager reads the first draft of a Role Contract for a worker that prepares offers. Which two lines must be written again before anyone can hold the worker to them? *Choose two.*

- **A.** "Discounts: the worker is careful with them."
- **B.** "Knowledge: what it learned from old offers."
- **C.** "Tests: open, to be agreed with Ines by 1 May."
- **D.** "Runtime needs: a daily task, chosen 3 March."

### Answers

<details>
<summary>Open the answers only after you have answered all eleven</summary>

**1. B.** The saws use the list at 7 a.m., an hour before Salim is there (constraint 2). All numbers were right in the two-month test, and a change can be undone with one click, so the worker can make it alone. (A) was the right first step, and the two-month test has done its work. Now it would leave the list wrong until Salim has counted. (C) is right when a change can't be undone. Here the saws would start with 30 wrong numbers. (D) suits something rare and serious. Small mistakes happen on most days, and no plan would be ready. *Domain 4: Workflow Design and Integration. Read:* [2.1 The anatomy of an AI Worker](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/anatomy-of-an-ai-worker/)

**2. B.** The owner is the one named person who answers for the worker's results. Its results are the stock, and Salim answers for the stock. (A) owns the company, but doesn't answer for the stock from day to day. (C) both sign, but with two names nobody knows who has to act when the list is wrong. (D) can stop or repair the worker. Faisal doesn't answer for what is on the shelves. *Domain 4: Workflow Design and Integration. Read:* [2.1 The anatomy of an AI Worker](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/anatomy-of-an-ai-worker/)

**3. D.** A line in a contract states the rule, but doesn't stop anything. This system can't take a single right away, so the code is the lock that fits: without Salim, no article can be deleted. (A) reminds the worker each day. It is still only a text, and the account could still delete. (B) would stop every delete, but the worker could no longer correct the numbers before 7 a.m. (C) is the best way when a system allows it. This one has only two kinds of account. *Domain 4: Workflow Design and Integration. Read:* [2.6 The Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/)

**4. D.** The board's rules are the official source, and the new app can read them (constraint 3). When the board changes them again, the worker sees the change. (A) helps with style. Last year's replies partly rest on the old rule. (B) is quick to move, but it still says eight weeks. (C) is always at hand, but it is one more copy, and it gets old in the same way. *Domain 5: Configuration and Knowledge Management. Read:* [2.3 Worker, runtime and channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/)

**5. B.** The charity's rule lets every volunteer ask for a draft, and approve and send a reply (constraints 1 and 2). The volunteer is there, so the hospital gets its answer soonest this way. (A) is right when only these two may approve. Here it makes the hospital wait without a reason. (C) would help fastest, but nobody has read the text. "Answer them now" is a request, not an approval of a reply. (D) is too strict. Every volunteer may ask for a draft. *Domain 4: Workflow Design and Integration. Read:* [2.3 Worker, runtime and channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/)

**6. D.** The answers were written in May, and the board changed the loan rules in October. With the old answers, a worker that says six weeks would fail, and one that says eight would pass. (A) shows that two lists look alike, but not how the new app answers. (B) must come before the first real email, but as the second step. Today it would measure the worker against an old rule. (C) is right when the job changes. A new app is only a new way to run the same role. *Domain 5: Configuration and Knowledge Management. Read:* [2.3 Worker, runtime and channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/)

**7. B, C.** The answers must come from the approved handbook, which each chat in the project can read. Exact totals from many rows should be worked out by code, and not guessed. (A) finds and cites outside pages. The totals are in the office's own file. (D) keeps wishes and habits from earlier chats. It isn't the official handbook. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**8. B.** The work comes at no fixed time, and the draft is wanted soon after it. A run that starts with the email does both, and does nothing when no request comes. (A) needs no person, but a request can wait for nearly an hour, and most runs would find nothing. (C) is right for a job that comes now and then. Here nothing happens while the clerk is busy or asleep. (D) suits work that belongs to a day or a week. A request at nine in the morning would wait until the next day. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**9. D.** Steps for one kind of job belong in a skill. It is there when the report is made, and it doesn't fill the daily chats with customers. (A) is for wishes and settled points. Steps to follow in the same way each time need a fixed text. (B) works, but only if the manager thinks of it and uses the right version. (C) is the place for rules that hold all the time. Here 14 steps would be read in every chat, for one job a month. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**10. B.** Fixed steps that work need no judgment, so a program does them best. Strange sales need somebody to choose what to look at next, and that suits the AI Worker. (A) finds mistakes that the program doesn't make, and costs somebody's time each day. (C) does the same work twice, and tells the manager nothing about strange days. (D) is possible, but it brings a chance of mistakes into steps that have none now. *Domain 4: Workflow Design and Integration. Read:* [2.2 Five things people call "AI"](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/five-things-called-ai/)

**11. A, B.** "Careful" can't be tested, so the line needs a verb such as draft or never. Knowledge must name an official source, such as the approved price list, because memory isn't one. (C) is allowed in a first draft. It says what is missing, who decides, and by when. (D) says how the worker runs, with a date. That can change later without a new role. *Domain 5: Configuration and Knowledge Management. Read:* [2.6 The Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 14 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `contract-test.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-14: Role Contract draft 1` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/role-contract.md`, Draft 1
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/feature-choices.md` and `work/contract-test.md`, with the fresh-thread test
- [ ] **Checked:** every action that sends, moves money, changes details or touches a hold checked by you against its row of policy section 11
- [ ] `NOTES.md`: your open questions for Rosa, and one prompt you changed before pasting it, and why
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 2: What Is an AI Worker?](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/overview/)
- [2.6 The Role Contract](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 11

---

[← Step 13: From Chatbots to AI Workers](../step-13-chatbots-to-ai-workers/) · [Roadmap](../README.md#roadmap) · [Step 15: The 10-80-10 Operating Rhythm →](../step-15-operating-rhythm/)
