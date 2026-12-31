# Step 20: Context, Memory, Knowledge and State

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 20` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Give the Receivables Worker one authoritative source for Copperleaf's policies. You write five of Copperleaf's receivables policies (payment terms, credit limits and holds, the reminder schedule, disputes and credit notes, and write-off approval) as approved concepts, each with an owner, an approval status and dates, load them into a Claude project, and test where each answer comes from. You also give a project the concepts through a connector (for example, a Google Drive folder) instead of an upload, and you review, edit and delete what the app's memory holds about Copperleaf, and try an incognito chat to see what it knows without memory. This step ends milestone 4.

> 🍃 **Copperleaf's ask:** Copperleaf changed its payment terms from 45 to 30 days in March, but the AI still quotes the old ones. Rosa wants one place where policy is official, and a way to know every copy is current.

> ⏱️ **About 6 to 7½ hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 4 to 5½ hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [8.1 Five places an answer comes from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 10 (second half).** In class: instructions 1 to 6, and a defence rehearsal in pairs. At home: instructions 7 to 10, **defence 3**, capstone checkpoint 1 (about 20 minutes), the must-read lesson, the Check yourself round and the practice questions ([class 10 workspace](../docs/classes/class-10.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🆓 **On the free route:** you can't make a separate project or a connector. Put the five concepts in one zip, attach only that zip to a fresh ordinary chat with the project instructions pasted first, run the tests there, and mark the setup **simulated** in `project-setup.md`. Memory and incognito work on free plans.

> 🎯 **The AI skill in this step:** giving an AI Worker one approved source of knowledge, and testing where each of its answers comes from. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`, and Copperleaf's people are Amira (Owner), Rosa (Finance Manager) and Ben (Credit Controller).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [8.1 Five places an answer comes from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/): context, memory, knowledge, state and the model.
- [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/): when to restart, summarize or persist.
- [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/): the KSoR you build.
- [8.4 Set up the project in your own app](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/): loading it into both apps.
- [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/): approving the steps a skill adds.
- [Lab 8: where each answer comes from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Every answer the worker gives comes from one of five places: the **context** in front of it, its **memory**, the **knowledge** it was given, the **state** of the work, or the **model**'s training. For a question about a rule, only one of those may decide: the approved knowledge. When an old copy of a rule sits in memory, in a chat or in a forgotten file, the worker may quote it, sure-voiced, as Rosa found with the old 45-day terms.

The book's answer is a **KSoR**: each rule written once, as a **concept** with an owner and a status. A concept starts as a *draft*, becomes *stable* only when an authorized person approves it, and becomes *deprecated*, pointing to its successor, when replaced. Only stable concepts in force are served. When the record doesn't cover a question, the right answer is "the record does not say". Then you load that record into each app's project, remove what competes with it, and check what memory holds.

## What you will learn

- The five places an answer can come from, and which may decide a question about a rule.
- When to restart, summarise or persist a long conversation, and what memory may keep.
- How to write rules as KSoR concepts with an owner, a status and dates.
- How to load a project with only approved knowledge, by upload or through a connector.
- How to review, edit and delete memories, and what an incognito chat knows.
- How to approve a skill, and how one change reaches every copy.

## What you will make

- `work/ksor/`: five approved receivables concepts, each with owner, status, version and dates
- `work/project-setup.md`: what the project loads, its instructions, and the version of the concepts it holds
- `work/where-from-test.md`: the where-did-this-come-from test (in ChatGPT too, if you use it)
- `work/memory-and-sources.md`: which source you uploaded and which you connected, and why; what memory held, what you edited or deleted, and what the incognito chat knew (the book's [Lab 8, Task 3](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/lab/#task-3-what-memory-may-keep) and [Task 12](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/lab/#task-12-what-it-holds-and-reaches))
- `work/role-contract.md`: version 7, with the KSoR as its knowledge source
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how the apps compared (if you did the optional ChatGPT part)
- A recorded project defence, because this step ends milestone 4

## Key concepts

- **Five places:** context, memory, knowledge, state and the model's training; each kind of fact has one place that is final.
- **KSoR concept:** one rule, written once, in a short Markdown file whose header says its owner, status, source, approval and dates.
- **Draft, stable, deprecated:** a concept's status: being written; approved and served; replaced, with a pointer to its successor.
- **Abstention:** answering "the record does not say" when the knowledge doesn't cover a question.
- **Projection:** a copy of approved knowledge loaded somewhere else, such as a project. Every copy must say which version it holds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/five-places-dark.png">
  <img src="../assets/five-places-light.png" alt="Every answer a worker gives comes from one of five places: the context in front of it now (this chat and the files attached), its memory of earlier chats, the knowledge it was given (approved concepts with an owner, status and dates), the state of the work (records such as the case file), or the model&#x27;s training, which is general and dated. For a question about a rule, only approved knowledge decides. If the knowledge does not cover it, the worker abstains." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so the prompts don't repeat them. Log every check as you go: type `Log:` in your Step 20 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 20 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 20". In it, create step-20-knowledge-and-state/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-19-authority-envelope/work/role-contract.md, brief.md, review-contract.md and authority-envelope.md to step-20-knowledge-and-state/work/, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Four wrong answers: where did each come from?** In an ordinary chat, with no files, ask: `What are Copperleaf Supply's payment terms?`, `When does Copperleaf put an account on hold?`, `Who approves a credit note of 1,800 at Copperleaf?` and `What is The Lantern Room's credit limit?` Back in your Step 20 thread, paste the four answers and ask Claude to make `work/where-from-test.md`, a table of question, answer, where it came from and right or wrong, and to ask you for the last two columns. Decide for each which of the five places it came from ([8.1](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/)), and check right or wrong against the policy and `customers.csv` with Ctrl+F (Cmd+F on a Mac). You already know The Lantern Room's limit from step 09.

**3. Write the five concepts.** Paste:

```text
Using chapter 8.3 of The AI Agent Factory, split copperleaf/policies/credit-and-collections-policy.md (version 4.0) into five KSoR concepts, one topic each, saved in step-20-knowledge-and-state/work/ksor/:
payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md.

Each file starts with a header between --- lines, with: type (Policy), title, status (draft), version (1), source (the policy version and sections), owner (Rosa, Finance Manager), approval (empty for now), effective_from (the policy's effective date), stale_after (the policy's next review), audience (finance-team). Below the header, the rule in plain words, with every number and condition exactly as the policy says and each sentence citing its section. Nothing from Appendix A. Then, below the five files here in this thread, show me a check table for each concept: every number, limit, number of days and "only", "never" or "who approves" in it, with the policy line it comes from, quoted word for word.
```

You don't re-read every sentence against the policy. A concept goes wrong at its numbers and conditions, so check those: find each quoted line in the policy with Ctrl+F, and check that the concept says the same number and the same condition. Then check Appendix A, the edge: for each old value in Appendix A (such as 45 days), search each concept with Ctrl+F; none should appear as a rule in force (a line saying what the rule used to be is fine). Read each concept through once: does it cover its topic, and only its topic? `Log:` each concept's result.

**4. Approve them.** For each concept whose checks all passed, change `status: draft` to `status: stable` and fill in `approval` with `Rosa, Finance Manager, <today's date>` (ask Claude to do it, naming each file). A concept you haven't checked stays a draft.

**5. Set up the project with only approved knowledge.** Following [8.4](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/), create a new Claude project, `Copperleaf Receivables Worker`, so the worker's knowledge is separate from your bootcamp project. Add the five stable concepts to its knowledge, and nothing that competes with them (no old summaries, no archive). Give it instructions:

```text
You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version. If they don't cover a question, say "The record does not say" and name who to ask (Rosa). Never use rules from memory or general knowledge. Draft only; never send.
```

Add the step 9 month-end skill too, if it's approved, so the project has instructions, knowledge and a skill for a recurring task. Ask Claude, in your Step 20 thread, to write what the project loads, and the concepts' version, in `work/project-setup.md`, from what you tell it.

**6. Test where each answer comes from.** In the new project, ask the four questions from instruction 2 again, plus one the record doesn't cover (`What is Copperleaf's policy on cash discounts for early payment?`). Paste the answers into your Step 20 thread and ask Claude to add them to `where-from-test.md`. Each should cite a concept, or abstain. Check each cited rule against its concept with Ctrl+F, and The Lantern Room's limit against step 09's checked figure. `Log:` the results.

**7. Memory.** In Claude, open **Settings → Your Claude** and find **Memory** ([Finding things in the apps](../step-00-readiness-check/README.md#memory) has the path in each app). Look at what it holds about Copperleaf. Delete anything that states a Copperleaf rule (rules belong in the KSoR, not memory), and edit anything that is wrong. Then open an incognito chat and ask `What are Copperleaf's payment terms?` Tell Claude in your Step 20 thread what memory held, what you deleted or edited, and the incognito answer, and ask it to write your words in `work/memory-and-sources.md`.

**7a. Connect, don't upload.** The guide asks you to connect a workplace data source, so try it in Claude. Put the five stable concepts in a folder in your own Google Drive (or OneDrive), use the connector you added and narrowed in step 19 (or connect it now under **Settings → Plugins**, as [Finding things in the apps](../step-00-readiness-check/README.md#skills-and-connectors) shows), and in a second project, `Copperleaf Receivables Worker (connected)`, give it that folder instead of uploaded files. Ask the payment-terms question there. In `work/memory-and-sources.md`, say which project uploads and which connects, and when each is the better route: a connector stays current when the file changes, while an upload is a copy that can go stale (and a connector reaches only what you allow it to). On a plan without connectors, describe the setup, mark it **simulated**, and say what you could not test.

**8. One change, every copy.** Pretend Rosa changes the 7-day reminder to 10 days. Make the change as the book does: a new version of `reminder-schedule.md` (version 2, a new approval), the old one marked `deprecated` with a pointer to the new one. Then list every copy that must be refreshed: the project's knowledge, your step 2 summary, the skill from step 8, your project instructions. For each copy, ask Claude to quote the line that holds the reminder days, and find it with Ctrl+F yourself, so you know none is missed. Refresh the project's copy and test it with one question. Then **change it back** to version 1's rule as a version 3 (this is practice: the policy hasn't really changed), and ask Claude to note it all in `project-setup.md`. `Log:` the copies you found.

**9. Draft 7 of the contract.** Paste:

```text
In step-20-knowledge-and-state/work/role-contract.md, name the five KSoR concepts in work/ksor/ as the Knowledge sources, with their owner and approver, and add a Change log line with today's date, approved by Rosa (pending): "Draft 7: KSoR, from step 20". Change nothing else.
```

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-20-knowledge-and-state/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Which of the four wrong answers in instruction 2 would have done the most harm at Copperleaf, and what now stops it.
2. One prompt I changed before pasting it, and why.
3. If I repeated it in ChatGPT: how the two apps compared.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In ChatGPT, create a project `Copperleaf Receivables Worker`, give it the same instructions, and give it the five stable concepts (by connector, as in instruction 7a, if your plan has one) ([8.4](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/) shows how). If your plan has no connectors, upload them and say so.
2. Ask the same five questions, and add the answers to `where-from-test.md`.
3. Review ChatGPT's memory (in its settings), delete or edit as in instruction 7, and ask the payment-terms question in a Temporary Chat.
4. Add what you found to `work/memory-and-sources.md` under "ChatGPT".

## Check it

- [ ] **Five concepts, one topic each,** every number and condition's quoted line found by you in the policy, and no Appendix A value in any concept.
- [ ] **Only checked concepts are stable,** each with an approval and dates.
- [ ] **The project holds nothing that competes.** No archive file, no old summaries.
- [ ] **Every answer cites a concept, or abstains,** in every app you used.
- [ ] **The Lantern Room's limit** in the answer is the one in `customers.csv`, the figure you checked in step 09.
- [ ] **No rule lives in memory.** You looked, and deleted any.
- [ ] **The change reached every copy,** and was put back.

## Capstone checkpoint 1: choose your job

> ⏱️ **About 20 minutes (about 1 hour if you use your own role).** The capstone (step 24) is built a piece at a time, at the end of steps 20, 22 and 23, so its last week holds only the run, the review and the audit pack. Each checkpoint is short, is part of the core path and the semester edition, and its time is counted in step 24's hours. Its files go in `step-24-capstone/work/`.

Read step 24's [Choose your job](../step-24-capstone/README.md#choose-your-job) and choose. Then paste in your Step 20 thread:

```text
Create step-24-capstone/work/capstone-plan.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Which job I chose for the capstone (Copperleaf's weekly run for Monday 2 November 2026, or a task from my own role), and why.
2. The four documents the job will run on, and the step each comes from (brief, step 17; review contract, step 18; Authority Envelope, step 19; KSoR, step 20).
3. One thing I already know will need to change in them for this job.
```

**Using your own role?** Also describe the task in `capstone-plan.md`, and make up its data now, with Claude's help, in `step-24-capstone/work/data/`. Write it from scratch: real records with the names changed aren't safe, and your fork is public.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask the worker's hardest question yourself: one that Copperleaf's policies don't answer. Ask me what it should say, and why. Then ask me who may change a policy. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-20.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 20 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all twelve on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 20.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 20.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Rules for lending seeds

> Kornhuset is a seed bank in Aarhus, Denmark. It lends old kinds of grain to people who will grow them. Fourteen volunteers write the replies, and a new Claude project will help them with the lending rules. Malthe is setting it up.
>
> The rules are six Google Docs in one Drive folder. The folder holds approved rules only, as drafts are kept somewhere else. The rules name three kinds of borrower: private growers, museums and botanic gardens. In spring, the lending limits in them change every Monday.
>
> Freja is the head of the collection and owns the rules.
>
> **Constraints**
>
> 1. Volunteers may only use an approved rule. Freja approves the rules. When Freja is away, the deputy, Asger, may approve them.
> 2. Each rule shows who approved it, and when.
> 3. If no rule names a kind of borrower, the rule for private growers counts. The volunteer tells Freja afterwards.

**1.** Malthe can bring the six documents into the project in several ways. Which one fits best? *Choose one.*

- **A.** Add the Drive folder to the project's files
- **B.** Paste the limits into the project's instructions
- **C.** Upload a checked copy of each document
- **D.** Save the limits in the project's memory

**2.** A school asks for barley to grow with a class. A volunteer asks the project which limit applies. What should the project answer? *Choose one.*

- **A.** That the rules don't cover schools, and that Freja decides
- **B.** The lowest of the three limits, until Freja has chosen one
- **C.** The growers' limit, and that Freja should hear of it
- **D.** The limit for museums, since a school also teaches the public

**3.** Freja is on a field trip for three weeks. A new rule for rye is written, and growers ask about rye every day. What should Malthe do? *Choose one.*

- **A.** Get Asger's approval, and add the name and date to the rule
- **B.** Ask Freja to approve the rule in one go with the next limits
- **C.** Put the rule in the project now, clearly marked as a draft
- **D.** Keep the rule out of the project until Freja can approve it

#### Case 2: Five hospitals, one laundry

> Mulonga Linen in Ndola, Zambia, washes the linen of five hospitals. Four clerks use one Claude project to write a weekly report for each hospital on lost and damaged pieces. Bwalya, the manager, signs each report before it goes out.
>
> The clerks use a skill, a saved set of steps, called "linen report". Bwalya approved it in June, with five saved tests. Its steps hold no prices. They tell Claude to take each price from the approved price list in the project. In August a new list had one more column, and a report took its prices from the wrong one. The clerks then made the steps find the price by the column's name, and Bwalya approved that. No list with an added column has come since.
>
> The project's memory holds a line from July: "Hillview counts pillowcases in pairs." Bwalya agreed this with the hospital by phone, and nobody wrote it down.
>
> **Constraints**
>
> 1. Whatever changes a count or a price must stand in a file that Bwalya has approved.
> 2. A weekly report uses that week's count sheets and the approved files. Nothing from earlier weeks goes into it.

**4.** Bwalya approves a higher price for bed sheets, and the new list, again with an added column, replaces the old one in the project. What does the skill need before the next report? *Choose one.*

- **A.** Nothing, as the skill was approved and hasn't changed
- **B.** A line in its steps that names the new price as well
- **C.** A new run of its saved tests, with one for bed sheets
- **D.** A correction of its steps, and a new approval by Bwalya

**5.** A clerk reads through the project's memory and stops at the line from July. What should happen with it? *Choose one.*

- **A.** It goes into the brief for Hillview's next report
- **B.** It is deleted, because no approved file supports it
- **C.** Bwalya approves it in a file, then it is deleted
- **D.** It stays in the memory, because Bwalya agreed to it

**6.** Chanda, a clerk, has used one chat for all reports since May. It is very long, and old figures now turn up in the answers. Chanda has to write a new report today. What is the best way to start? *Choose one.*

- **A.** Ask for a summary, check it, and start a new chat from it
- **B.** Stay in the chat, and tell Claude which figures are old
- **C.** Choose a model that can read more text, and stay in the chat
- **D.** Open a new chat in the project, and leave this one

#### Single questions

**7.** A project holds two approved price lists. One is for contracts signed before July, the other for later ones, and both are in force. Claude's answers mix them up. What is the best repair? *Choose one.*

- **A.** State in each list, and in the instructions, which contracts it is for
- **B.** Take the older list out of the project, so that only the newer one can be used
- **C.** Ask Claude to show both prices each time, and let the reader choose
- **D.** Tell Claude in the instructions to use the newer list if in doubt

**8.** A prompt says: "Answer staff questions from the attached leave policy, and quote the sentence you used." When the policy is silent, Claude answers with what is usual in other companies. Which line should be added? *Choose one.*

- **A.** "If the policy has no answer, say so, and name the HR desk."
- **B.** "Give the page number of each sentence that you quote."
- **C.** "Mark each of your answers as certain, likely or not certain."
- **D.** "Read the whole policy twice before you write an answer."

**9.** A travel agency wants to use a refund skill that another company wrote. It passed three tests in a project that holds the agency's approved rules. Staff will also use it in ordinary chats. Which two things should happen before all staff get it? *Choose two.*

- **A.** The owner of the refund rules approves this version
- **B.** Someone runs the tests once more in the project
- **C.** Someone asks the author how many firms use it
- **D.** Someone runs the same tests in an ordinary chat

**10.** A supplier calls on Tuesday and says that a bill is unpaid. Claude says it is paid, and names a status list from last Friday. Which source should the clerk use for the reply? *Choose one.*

- **A.** The payment order that was signed on Friday
- **B.** The status list, as it is a company record
- **C.** The supplier's bank statement for the week
- **D.** The accounting system, as it stands now

**11.** A consultant keeps the files of two competing clients in one Claude project. A detail about the first client turns up in a draft for the second. The consultant removes it from the draft. What should they do next? *Choose one.*

- **A.** Tell the project to keep the clients apart
- **B.** Turn off the memory of the project
- **C.** Give each client a project of its own
- **D.** Check the memory after each new draft

**12.** A project prepares a firm's monthly report, which closes on the last working day. This month only, it closes two days earlier because of a holiday. Where should the team lead write this? *Choose one.*

- **A.** In the brief for this month's report
- **B.** In the instructions of the project
- **C.** In the approved rule on closing dates
- **D.** In the lead's own account instructions

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. A.** The limits change every week, and the folder holds nothing but approved rules. So a linked source can follow the changes without letting a draft in. (B) makes a second copy of the rule, and somebody must change it by hand each week. (C) is right for a text that rarely changes, or when drafts sit beside it. Here six copies could be out of date every Monday. (D) puts a rule where nobody approves it. Memory is for how people like to work. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**2. C.** The rules say what to do with a borrower they don't name (constraint 3). So the record does answer this question, and the volunteer can reply today. (A) is right when the record is silent. Here an approved rule covers every borrower that isn't named. (B) seems careful, but no rule says it. The project would be making a rule of its own. (D) sounds reasonable, but it is the project's own idea and not a rule of the seed bank. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**3. A.** Asger may approve rules while Freja is away (constraint 1). The rule must show that approval and its date (constraint 2), and then it can be used. (B) saves Freja some time, but Freja is away, and the growers are asking now. (C) lets volunteers use a rule that nobody has approved. A mark doesn't stop the project from quoting it. (D) is right if only Freja may approve. Here it leaves growers without an answer for three weeks, for no gain. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**4. C.** The steps only point to the price list, so they are still approved. But nobody has seen the corrected steps read a list with an added column, so the saved tests must show that the results are right. (A) trusts the steps because they are the same. But in August such a list spoiled a report, and nobody has seen the corrected steps work on one. (B) makes a second copy of the price, and at the next change the two can differ. (D) is right when a test shows a fault in the steps. So far, nothing shows one. *Domain 5: Configuration and Knowledge Management. Read:* [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/)

**5. C.** The line is true, and it changes a count, so it must stand in an approved file (constraint 1). Then the memory needs no copy of it. (A) helps once. The rule holds every week, and the next clerk may not know it. (B) is right for a line that nobody can confirm. This one is true, and without it Hillview's counts would be wrong. (D) is fine for a habit, such as the order of the tables. A rule that changes counts must not depend on memory. *Domain 5: Configuration and Knowledge Management. Read:* [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/)

**6. D.** A report needs nothing from earlier weeks (constraint 2), and the project already holds the approved files. A new chat has all that is needed, and none of the old figures. (A) is right when a task goes on from one week to the next. Here it costs time, and it can carry an old figure along. (B) may help for one answer, but the old figures stay in the chat and can come back. (C) gives more room, but the old figures are still in there with the new ones. *Domain 3: Capability, Model, and Context Selection. Read:* [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/)

**7. A.** Both lists are official, so both must stay. What is missing is the line that says which one decides for which contract. (B) is right when a new list replaces an old one. Here customers with older contracts would get wrong prices. (C) leaves the mistake to the reader, who may not know the date of the contract. (D) gives a wrong price whenever the contract is older and Claude isn't sure. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**8. A.** The prompt says what to do when the policy has an answer, but not when it has none. The new line gives Claude something to do in that case. (B) makes the good answers easier to check, but it says nothing about questions without a sentence to quote. (C) shows some doubt, but staff would still read a rule that isn't the company's. (D) would help if Claude overlooked things that are in the policy. Here the policy has no answer to find. *Domain 1: Task Definition and Prompting. Read:* [8.3 The workspace and the official record, "What do good project instructions say?"](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/#what-do-good-project-instructions-say)

**9. A, D.** In the project, the agency's rules can hide a wrong step, so the tests must also pass where those rules are missing. And the person who owns the procedure must approve the steps that staff will follow. (B) is useful after a change. Nothing has changed, and the open risk is the chat without the rules. (C) shows that the skill is popular. It may still carry the other company's limits. *Domain 5: Configuration and Knowledge Management. Read:* [8.5 Skills and plugins, "How do you test it?"](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/#how-do-you-test-it)

**10. D.** Whether a bill is paid can change from day to day. The system that keeps this fact, read now, is the one that settles it. (A) proves that somebody wanted to pay. It doesn't show that the payment went through. (B) shows how things stood on Friday. A payment can fail or be reversed after that. (C) is a good reason to look closer, but it is the other side's record and not the company's. *Domain 3: Capability, Model, and Context Selection. Read:* [8.1 Five places an answer comes from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/)

**11. C.** Everything in a project can become part of an answer. Two projects keep the files, the chats and the memory of the two clients apart. (A) is a request that Claude can miss, and one miss shows a client's secret to a competitor. (B) closes one way only. The files of both clients still sit together, and any answer can use them. (D) is a good habit in every project, but it finds the mix after it has happened. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [8.2 Context, memory and the case file, "How do you keep memory in its place?"](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/#how-do-you-keep-memory-in-its-place)

**12. A.** The earlier date is true for one task. A brief sets one task, and it leaves nothing behind that could be wrong next month. (B) is the place for what holds every month. Next month, the project would still use the early date. (C) would change the official rule for everyone, though the rule itself stays as it is. (D) loads the date into every chat of the lead, and into none of their colleagues' chats. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record, "Which instructions load, and at which level?"](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/#which-instructions-load-and-at-which-level)

</details>

## Record your defence

This step ends milestone 4, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show the project answering from the KSoR; trace one answer to its concept and the policy section; explain one decision about what stays out of the project or out of memory; and show one change you made to a concept the AI drafted.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 20 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder, and in `step-24-capstone/work/` from the capstone checkpoint, should have changed. Reading `my-checks.md`, `where-from-test.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-20: KSoR and project setup` and click **Commit to main**.
3. This step ends milestone 4, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-4-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 4. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 4, the tag `milestone-4-done`, one screenshot with its defence video link. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/ksor/` with five concepts (and the version history of `reminder-schedule.md`)
- [ ] `work/project-setup.md`, `work/where-from-test.md` and `work/memory-and-sources.md`, for Claude (ChatGPT optional)
- [ ] `work/role-contract.md` (Draft 7)
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** every number and condition in the concepts found by you in the policy, Appendix A searched for, and every test answer checked against its concept
- [ ] `NOTES.md`: one prompt you changed before pasting it, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Capstone checkpoint 1:** `step-24-capstone/work/capstone-plan.md` names your job, why, and its four documents (own role: the task and its made-up data in `step-24-capstone/work/data/`)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-4-done` and pushed

> 🏁 **Finish line 2: AI Worker Designer.** When steps 13 to 20 have passed, with their defences, you have reached the second finish line. You can define an AI Worker as a role, brief it, agree its checks before it runs, limit what it may do, and give it one approved source of knowledge, and you have tested each of those documents for Copperleaf's Receivables Worker. This is a good place to stop, or to pause. If you pause: push everything, write in this step's `NOTES.md` one line on what you would do next, and when you come back, sync your fork, re-read your living documents and start [Step 21](../step-21-recurring-work/). The last finish line, AI Worker Manager, is seven steps away ([Three finish lines](../README.md#milestones-and-pacing)).

## References

- [Chapter 8: Context, Memory, Knowledge and State](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/overview/)
- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) (OpenAI)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md) and [customer list](../copperleaf/customers.csv)

---

[← Step 19: The Authority Envelope](../step-19-authority-envelope/) · [Roadmap](../README.md#roadmap) · [Step 21: Work That Runs Without You →](../step-21-recurring-work/)
