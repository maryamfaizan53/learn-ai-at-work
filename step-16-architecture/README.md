# Step 16: The Architecture in One Picture

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 16` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Name the parts of a governed AI Worker and decide which ones Copperleaf must own. You draw the Receivables Worker's layers (what knows, what remembers, what tracks where the work stands, what acts, what executes and what connects), mark which layers Copperleaf rents from Anthropic or OpenAI and which knowledge, policies, state and records it owns, and name them in the Role Contract. This step ends milestone 3.

> 🍃 **Copperleaf's ask:** Copperleaf's accountant asked a sharp question: if the AI company changes its product, what does Copperleaf lose? Amira wants a one-page answer.

> ⏱️ **About 4 to 5½ hours**, including the reading. Good places to pause: after instruction 4, after instruction 7, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 2½ to 3½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the question marked ➕ in instruction 9 (your answer for Amira), and do everything else. Read [4.1 Six layers, six verbs](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/five-layers/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 8 (second half).** In class: instructions 1 to 8, and a defence rehearsal in pairs. At home: instruction 9, **defence 2**, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ question in instruction 9 ([class 8 workspace](../docs/classes/class-08.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** naming the layers of a governed AI Worker, and deciding which ones a company rents and which it must own. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`, and Copperleaf's people are Amira (Owner), Rosa (Finance Manager) and Ben (Credit Controller).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [4.1 Six layers, six verbs](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/five-layers/): the layers you draw.
- [4.2 KSoR knows](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ksor-knows/): the governed knowledge Copperleaf owns.
- [4.3 Memory remembers](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/memory-remembers/): what the worker should remember, and which source wins when memory and the record disagree.
- [4.4 SSoR tracks where the work stands](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ssor-tracks/): where the state of each job is kept.
- [4.5 DSoR acts](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/): where the worker's power to act is checked.
- [4.6 Rented above, owned below](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/rented-and-owned/): the answer to the accountant's question.
- [4.7 The governance rule](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/governance-rule/): the rule that keeps the worker trustworthy.
- [4.8 Find each layer in your own app](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/both-ai-vendors/): where each layer lives in Claude and in ChatGPT.
- [4.9 Isn't the missing permanent machine a gap?](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/worker-is-the-records/) and [4.10 What changes when others use the worker?](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/when-others-use-it/): two questions the accountant may ask next.
- [Lab 4: what the worker is made of](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

The book draws every AI Worker with **six layers**, each with one verb. **Channels** connect (where people reach it). The **runtime** executes (the replaceable program that does the work). **Memory** remembers (preferences and experience). The **KSoR** knows (the approved rules). The **SSoR** tracks (one case file for each piece of work, with where it stands). The **DSoR** acts (the governed door to real systems, which checks before acting and keeps the evidence).

The top layers, channels and runtime, are rented from a vendor, and they will change. The records below them must be **owned** by the company: its knowledge, its case files and its evidence. That is the accountant's answer. If Copperleaf owns its records, a product change costs it some setup work. If its rules live only in a vendor's chat history, a product change costs it its memory.

## What you will learn

- The six layers and their verbs, and where the worker itself sits.
- Which layers a company rents and which it must own, and a test that shows where each part really lives.
- Which source wins when memory and the record disagree.
- How the three owned records split governing a worker between them.
- What changes when other people, or another company, use the worker.

## What you will make

- `work/architecture.md`: the one-page map of the Receivables Worker's six layers, what each holds at Copperleaf today, and whether it is rented or owned
- `work/move-test.md`: what Copperleaf would keep and lose if it moved the worker to the other vendor tomorrow
- `work/role-contract.md`: version 3, with its knowledge sources, memory and state named
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: your one-page answer for Amira, in your own words (full route)
- A recorded project defence, because this step ends milestone 3

## Key concepts

- **Channels (connect):** where people and systems reach the worker: a chat, team messaging, email.
- **Runtime (executes):** the replaceable program, called the harness, that reasons and acts.
- **Memory (remembers):** continuity, such as preferences, experience and where to look. Never the final word on a rule.
- **KSoR (knows):** the Knowledge System of Record: the governed, approved knowledge, such as policies, thresholds and definitions.
- **SSoR (tracks):** the State System of Record: one case file for each piece of work, with where it stands, what was tried and who approved what.
- **DSoR (acts):** the governed door to real systems: it checks, acts, and keeps the evidence.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. Log every check as you go: type `Log:` in your Step 16 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 16 thread, its log, and bring the contract forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 16". In it, create step-16-architecture/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-15-operating-rhythm/work/role-contract.md to step-16-architecture/work/role-contract.md, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Channels and runtime.** Paste:

```text
Using chapter 4.1 of The AI Agent Factory, start step-16-architecture/work/architecture.md with a table of the six layers (channels, runtime, memory, KSoR, SSoR, DSoR), their verbs, and for Copperleaf's Receivables Worker as it is today in this bootcamp: what each layer is, where it lives (which app, which folder, which file, with its path), and whether Copperleaf rents it or owns it. Fill in channels and runtime now, and leave the other rows for us to do one at a time.
```

**3. KSoR: what it knows.** Paste:

```text
Fill in the KSoR row. Where are Copperleaf's approved rules today? Is there one approved copy, with an owner and a date, or several copies? Name every copy you can find in my repo and my project instructions, each with its path. Then pick one rule that appears in more than one copy, such as when a final notice goes out, and quote it from each copy.
```

You don't open every copy. Check the one rule Claude quoted: find each quote in its file with Ctrl+F (Cmd+F on a Mac). Do the copies say the same thing? If any copy is missing from Claude's list (the policy, your step 2 summary, your project instructions, the skill files from steps 8 and 9), add it. Then decide which copy should win, and `Log:` your answer.

**4. Memory: what it remembers.** Paste:

```text
Fill in the memory row. What does each app remember about Copperleaf now, and what should the worker be allowed to remember? If memory and the policy disagree, which wins? Use chapter 4.3.
```

Then, in Claude's settings, look at what memory holds (if it is on) and compare. `Log:` what you found.

**5. SSoR: where the work stands.** Paste:

```text
Fill in the SSoR row. Where would the worker look to know where each piece of work stands, for example that PAY-9037 was confirmed by phone, or that INV-4199 is in dispute? Is there one case file per matter today? Use chapter 4.4, and give the path of every file that holds part of a matter's state.
```

(Step 9's `corrections.csv` is a start of one.) Open it and find PAY-9037 with Ctrl+F: is its state really there? `Log:` it.

**6. DSoR: the door it acts through.** Paste:

```text
Fill in the DSoR row. Through what does the worker act on real systems today, and what checks happen before an action? Use chapter 4.5, and say honestly how much of this exists in our setup.
```

**7. The move test.** Paste:

```text
Write step-16-architecture/work/move-test.md: if Copperleaf moved the Receivables Worker from this app to the other vendor's tomorrow, what would it keep (because it owns it), what would it lose, and what would it have to set up again? Use chapter 4.6's test. Give the path of every "keep". Then answer: what changes when Ben and Rosa, not only I, use the worker (chapter 4.10)?
```

Check the edges of the "keep" list: open the path of any "keep" you aren't sure is a file in your repo, and ask of your project instructions and skills, which live in the app: are they kept, or set up again? `Log:` what you found.

**8. Draft 3 of the contract.** Paste:

```text
Update step-16-architecture/work/role-contract.md to Draft 3: under "What it works with", name the KSoR (the governed source of Copperleaf's rules, and its owner), what Memory may and may not keep, and the case files (SSoR) it reads and writes. Add a Change log line: today's date, approved by Rosa (pending), "Draft 3: knowledge, memory and state named, from step 16". Change nothing else.
```

**9. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-16-architecture/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. ➕ If I'm doing the full route: my answer to the accountant's question in Copperleaf's ask, in under 300 words, from my map and move test. Ask me; don't answer for me.
2. One prompt I changed before pasting it, and why.
3. If I repeated it in ChatGPT: which layers look the same on both vendors, and which differ.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Read [4.8](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/both-ai-vendors/), then in your ChatGPT project attach `work/architecture.md` and ask:

   ```text
   Where would each of these six layers live if this worker ran in ChatGPT? Say which settings, features or files hold each one, and which are not available.
   ```
2. Add a "ChatGPT" column to `architecture.md` with the answers you have checked in the app.
3. Say which layers look the same on both vendors, and which differ; instruction 9 records it in `NOTES.md`.

## Check it

- [ ] **Six layers, six verbs,** each with what it is at Copperleaf today and rented or owned.
- [ ] **Every copy of the rules is found,** one rule's quotes found by you in each copy, and one copy named as the one that wins.
- [ ] **Memory never wins** over the approved record.
- [ ] **Honest about gaps.** Where a layer doesn't really exist yet (for example, a DSoR), the map says so.
- [ ] **The move test is checked.** Every "keep" has a path in your repo, and you checked the ones you weren't sure of, including your project instructions and skills.
- [ ] **Draft 3 is logged** in the contract's change log.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Name one piece of Copperleaf's information at a time and ask me which layer it belongs to. Then ask me what the company would lose if it changed its AI provider tomorrow. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-16.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Fourteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other seven stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 16 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fourteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 16.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 16.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Offers for clean offices

> Sapu Biru cleans offices in Surabaya, Indonesia. An AI Worker drafts its offers, and Dewi in sales reads and sends each one. The rules for writing an offer are in the project's instructions in the AI app, and nowhere else.
>
> The approved price list is in the company's folder. Rizal in finance keeps it. Version 6 asked 8,500 rupiah per square metre a month. Version 7 asks 9,000, and has been in force since 1 October.
>
> After each visit to a client, the sales team enters the floor area in the customer system. Each offer also has a case file in the company's folder, with a dated line for each step. The app's memory holds notes from old chats.
>
> **Constraints**
>
> 1. An offer keeps its price for 60 days after it is sent.
> 2. The worker may read the customer system. Only the sales team may change it.

**1.** Dewi sent an offer to a law firm on 5 September. The firm says yes on 10 October, and asks for the contract. Which price should the worker put in the draft? *Choose one.*

- **A.** No price yet, but a question to Rizal about the two versions
- **B.** The price from the last contract that memory has a note of
- **C.** 8,500 rupiah, with version 6 named as the source
- **D.** 9,000 rupiah, with version 7 named as the source

**2.** The worker drafts a new offer for a bank. It finds three notes on the size of the office. Memory: 400 square metres. The case file, in March: "Client says 400." The customer system, in September: 460. What should it use? *Choose one.*

- **A.** No size, until the bank has measured the office again
- **B.** 460, and a line about the difference in the case file
- **C.** 400, because two of the three places agree on it
- **D.** 400, because the case file shows where it came from

**3.** A client writes that all letters must go to its new address in Malang. What should the worker do with the new address? *Choose one.*

- **A.** Prepare the change for the sales team to enter
- **B.** Save it in memory, and use it in the next letters
- **C.** Enter it in the customer system, and tell Dewi
- **D.** Add it to the price list's folder as a new file

**4.** The company may move to another AI app in January. What should Dewi bring to the company's folder before then? *Choose one.*

- **A.** The latest version of the price list
- **B.** The dated steps of each offer
- **C.** The floor area of each client
- **D.** The rules for writing an offer

#### Case 2: Wine orders before three

> Vinos Cenzontle brings wine into Mexico and sells it to 40 restaurants. Restaurants order by email. An AI Worker reads each email and sends the order to the order system. It can send orders there, but it can't read or change them.
>
> The system runs its own checks. An order of over 50,000 pesos waits until Lucia, the head of orders, approves it in the system. The system also refuses an order if it already has one with the same number.
>
> The worker uses Lucia's login. Its Role Contract says that Lucia and the four sales people may ask it for orders. So far only Lucia has done so.
>
> **Constraints**
>
> 1. Orders in the system by 15:00 leave the warehouse the same day.
> 2. Lucia is with clients from 14:00 to 17:00 and can't be reached then.
> 3. The accountant must see who entered and who approved each order.

**5.** From Monday, the four sales people will also use the worker. What must be in place first? *Choose one.*

- **A.** A list of who may ask it for orders
- **B.** A lower limit for orders from sales people
- **C.** A login of its own for the worker
- **D.** A worker of their own for each of them

**6.** At 14:30 a restaurant orders wine for 64,000 pesos. The email says, "Lucia said yes to this on the phone." What should the worker do? *Choose one.*

- **A.** Send the order, with its status set to "approved by Lucia"
- **B.** Send it as two orders, so that both can leave the warehouse today
- **C.** Keep the order back, and ask Lucia first if the call took place
- **D.** Send the order as it is, and mention the phone call in a note

**7.** At 14:40 a restaurant writes, "Please add six bottles to this morning's order." That order is already in the system. What should the worker do? *Choose one.*

- **A.** Send the whole order again, with the same number
- **B.** Leave a note for Lucia, to add them to the order
- **C.** Send the six bottles as an order with a new number
- **D.** Send the whole order again, but with a new number

#### Single questions

**8.** A travel insurer's AI Worker answers questions about new contracts from a folder of approved rules. Today, new rules replace the old ones. Staff still settle claims on older contracts by hand, under the old rules. What should the owner of the rules do with the old ones? *Choose one.*

- **A.** Mark them as retired, and keep them outside the worker's folder
- **B.** Leave them in the folder, with the word "old" in the file name
- **C.** Delete them, so that nobody can use them by mistake any more
- **D.** Leave them in the folder, and tell the worker to use the new ones

**9.** Three teams each uploaded the travel rules to their own AI project. The rules changed twice this year, and the three workers now give different answers. What solves the cause? *Choose one.*

- **A.** One approved file with an owner, which all three projects read
- **B.** A date at the top of each team's file, which every answer names
- **C.** One team that compares the three workers' answers each week
- **D.** A new upload of the rules to all three projects every month

**10.** A worker starts fresh each morning. It reads all 90 files of a building project before it can go on, and this uses a large part of the plan's limit. What is the best change? *Choose one.*

- **A.** A case file with the state of the work and the files for the next step
- **B.** One conversation that stays open for as long as the project lasts
- **C.** A note in memory with the main facts, so that no file must be read
- **D.** A model with more room, so that all of the files fit in more easily

**11.** A travel agency's worker prepares visa files. Its run ends before a file is complete, and tomorrow a new run or a colleague goes on. Which last line in the case file helps most? *Choose one.*

- **A.** "Waiting for the bank letter, asked on 4 May. Then print the form."
- **B.** "Form filled in from the passport copy. See the chat for the rest."
- **C.** "Team leader agrees with the file, as the client's email of 4 May says."
- **D.** "Nearly complete. All the steps of today went well, without errors."

**12.** A housing association wants to let a building firm ask its AI Worker about the firm's own repair jobs. Which two things does the association need before it opens this access? *Choose two.*

- **A.** A copy of the worker and its records for the firm
- **B.** A test in which the worker must refuse to show another firm's jobs
- **C.** A shared login for the firm and the association's repair team
- **D.** A view for the firm that holds only its own jobs

**13.** A finance program has no special access for AI. A worker could mark refunds as "paid" by clicking on its screen, as a person does. How should the company use the worker here? *Choose one.*

- **A.** It sets the status, and saves a picture of the screen each time
- **B.** It sets the status, and a person reads a sample every week
- **C.** It prepares the list of refunds, and a person sets the status
- **D.** It sets the status of small refunds, and a person does the others

**14.** A firm keeps its work procedures on a paid online service. A colleague says, "Then we don't own them." What should the firm check to settle this? *Choose one.*

- **A.** If the contract with the service runs for several more years
- **B.** If the service stores its data in the firm's own country
- **C.** If it controls the versions, the access and a full export
- **D.** If all of the procedures were written by the firm's own staff

### Answers

<details>
<summary>Open the answers only after you have answered all fourteen</summary>

**1. C.** The offer was sent under version 6, and only 35 days have passed. It still keeps its price (constraint 1). (A) is right when the rules don't settle a case. Here they do, and Rizal would only repeat them. (B) takes a figure from a place that nobody approves or keeps up to date. (D) is right for an offer that goes out in October. The newest version doesn't change an offer that is still open. *Domain 5: Configuration and Knowledge Management. Read:* [4.2 KSoR knows, "What makes it one official record?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ksor-knows/#what-makes-it-one-official-record)

**2. B.** The sales team enters the area in the customer system after each visit, so this is where the present size is kept. The case file tells how the work went, and it can note the difference. (A) is careful, but it asks for a visit that the sales team has already made. (C) counts places, but memory and the March line can both come from the same old remark. (D) is right for a question about what was done and when. The March line only records what the client said. The September figure is newer, and stands where the sales team keeps the area. *Domain 5: Configuration and Knowledge Management. Read:* [4.3 Memory remembers, "Who wins when memory disagrees with the record?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/memory-remembers/#who-wins-when-memory-disagrees-with-the-record)

**3. A.** An address is a fact about today, so its place is the customer system. There the worker may only read (constraint 2), so a person makes the change. (B) helps this worker for a while. Everyone who reads the customer system still finds the old address. (C) puts it in the right place, but the worker isn't allowed to change that place. (D) makes a second home for the address. The next person looks in the customer system. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [4.5 DSoR acts](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/)

**4. D.** The writing rules have their only home in the AI app. They say how the company works, so they must not stay behind when the app goes. (A) matters most in general, but Rizal already keeps it in the company's folder. (B) would be lost if it stood in the chats. The case files are already in the company's folder. (C) has its home in the customer system. A second copy would soon be old. *Domain 5: Configuration and Knowledge Management. Read:* [4.6 Rented above, owned below, "How do you test where things are really kept?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/rented-and-owned/#how-do-you-test-where-things-are-really-kept)

**5. C.** Under Lucia's login, the system shows Lucia as the one who entered an order and as the one who approved it. The accountant can't see that the worker entered it (constraint 3). (A) is needed when others start to use a worker. Here the Role Contract already has it. (B) is a decision about risk. The present check already stops the large orders. (D) makes five workers to keep up to date, and says nothing about who entered an order. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [4.10 What changes when others use the worker?, "What changes when others use it?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/when-others-use-it/#what-changes-when-others-use-it)

**6. D.** The system holds an order of this size until Lucia approves it there. So nothing leaves too early, and the email's claim doesn't have to be believed. (A) turns a sentence in an email into an approval. Only Lucia's own approval in the system is one. (B) goes round a check that the company has made on purpose. (C) is right when nothing else stops the order. Here the system does, and Lucia finds the order waiting at 17:00. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [4.5 DSoR acts, "What does the door check before every action?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/#what-does-the-door-check-before-every-action)

**7. C.** The worker can't change an order that is in the system. As an order of their own, the six bottles can still arrive by 15:00 and leave today (constraint 1). (A) is right when a new version replaces the old one. This system refuses a number that it already has, so the six bottles would be missing. (B) is right when only a person can solve it. Lucia is away until 17:00 (constraint 2), and the bottles would miss today's delivery. (D) gets past the check for doubles, and the restaurant receives this morning's wine twice. *Domain 4: Workflow Design and Integration. Read:* [4.5 DSoR acts, "What does the door check before every action?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/#what-does-the-door-check-before-every-action)

**8. A.** Staff still need the old rules for older contracts, so they must be kept. The worker only answers questions about new contracts, so it should find only the new rules. (B) helps a person who looks at the names. The worker can still read the old file and answer from it. (C) keeps the worker right, but staff lose the rules that decide the older claims. (D) helps most of the time. But the worker never needs the old rules, and one missed line gives a customer a wrong answer. *Domain 5: Configuration and Knowledge Management. Read:* [4.2 KSoR knows, "What makes it one official record?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ksor-knows/#what-makes-it-one-official-record)

**9. A.** The answers differ because there are three homes for one set of rules. With one approved file, a change reaches all three at once. (B) shows that a file is old, and is good in any case. The three files still differ. (C) finds the differences after somebody has used a wrong answer. (D) shortens the time in which a file is old. A change in the second week is still missed until the next upload. *Domain 5: Configuration and Knowledge Management. Read:* [4.2 KSoR knows, "What makes it one official record?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ksor-knows/#what-makes-it-one-official-record)

**10. A.** A fresh run needs what the next step uses, and not everything. A short record of the work tells it where to look. (B) keeps the history in one long conversation, which nobody governs and which gets longer every day. (C) is fast, but the facts in memory grow old, and nobody checks them against the files. (D) makes room for the 90 files, but still reads all of them each morning. *Domain 3: Capability, Model, and Context Selection. Read:* [4.9 Isn't the missing permanent machine a gap?, "What does it cost?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/worker-is-the-records/#what-does-it-cost)

**11. A.** The next person needs to know what the work waits for, since when, and what comes next. This line gives all three. (B) says what was done, but sends the reader to a chat that belongs to the app and that a colleague may not see. (C) records an approval that the team leader didn't make. Nobody records a step for someone else. (D) sounds good, but doesn't say what is missing. *Domain 4: Workflow Design and Integration. Read:* [4.4 SSoR tracks where the work stands](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ssor-tracks/)

**12. B, D.** The firm must see its own jobs and nothing else. A separate view makes this so, and the test shows that it works. (A) gives the firm all of the records, and the two copies grow apart. (C) is simple to set up, but it opens the team's data, and nobody can tell who asked. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [4.10 What changes when others use the worker?, "What does another company need?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/when-others-use-it/#what-does-another-company-need)

**13. C.** On the screen, the program sees only a user who clicks. It can't check the worker's limits or keep proof of who acted, so an action with money stays with a person. (A) shows what the worker clicked. It doesn't check if the worker was allowed to do it. (B) finds mistakes days later, when the money may be gone. (D) makes the loss smaller, but the same check is missing for each small refund. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [4.5 DSoR acts, "What about actions taken through an app's screen?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/#what-about-actions-taken-through-an-apps-screen)

**14. C.** To own a record means to control it, and not to run the computer. With versions, access and export in its hands, the firm can move the procedures whole. (A) makes the service last longer, but the firm still can't leave with its records. (B) matters for some data rules. It doesn't say if the firm can take its procedures out. (D) shows who the author is. The service could still lock the only copy. *Domain 5: Configuration and Knowledge Management. Read:* [4.6 Rented above, owned below, "Does owned mean you host it yourself?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/rented-and-owned/#does-owned-mean-you-host-it-yourself)

</details>

## Record your defence

This step ends milestone 3, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show your map; trace one row to the file it names; explain one thing Copperleaf must own and how your setup keeps it owned; and show one change you made to what the AI drafted.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 16 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-16: architecture and contract draft 3` and click **Commit to main**.
3. This step ends milestone 3, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-3-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 3. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 3, the tag `milestone-3-done`, one screenshot with its defence video link. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/architecture.md`, with a Claude column (a ChatGPT column is optional)
- [ ] `work/move-test.md` and `work/role-contract.md` (Draft 3)
- [ ] **Checked:** one rule's quotes found in every copy, PAY-9037's state found in its case file, and every "keep" you weren't sure of opened by you
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `NOTES.md`: your answer to the accountant's question (full route), and one prompt you changed before pasting it, and why
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-3-done` and pushed

## References

- [Chapter 4: The Architecture in One Picture](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/overview/)

---

[← Step 15: The 10-80-10 Operating Rhythm](../step-15-operating-rhythm/) · [Roadmap](../README.md#roadmap) · [Step 17: The Four-Part Brief →](../step-17-four-part-brief/)
