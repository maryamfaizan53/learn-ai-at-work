# Step 01: What AI Actually Is

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 01` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Find out what an AI actually is, and why it can sound right and be wrong. You see the tokens it reads, ask Claude Copperleaf questions with and without the files and the web, watch a chat remember and a new one forget, log where each answer came from, name what went wrong with four properties, then choose which model to use for which job.

> 🍃 **Copperleaf's ask:** Ben, who contacts customers who pay late, asked an AI when Copperleaf puts a customer's account **on hold** (stops new deliveries because of unpaid bills). It said "after 90 days", but Copperleaf's policy, its rule book, says 60. Your manager, Rosa, wants to know how that happened, and how to stop it happening again.

> ⏱️ **About 3 to 3½ hours**, including the reading. Good places to pause: after instruction 5, after instruction 7a, and after the checks. Your log stays in your folder, so you can stop at any of these and carry on later. The step uses about 20 short chats; on a lower plan, keep an eye on your usage.

> ⭐ **Core path: about 1½ to 2 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and instruction 1a (marked ➕), and do everything else. Read [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 1.** In class: instructions 1 to 6. At home: instructions 7, 7a and 8 to 10, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 1 workspace](../docs/classes/class-01.md); [how the semester edition works](../docs/semester-edition.md)).

> 🚀 **On the fast track?** Do the Check yourself round first. If you score 80 percent or better in every domain, do only instructions 1, 6, 8, 9 and 10, and write `Fast track` and your scores at the top of `NOTES.md` ([how the fast track works](../README.md#fast-track-for-experienced-professionals)).

> 🎯 **The AI skill in this step:** knowing what an AI is and where its answer comes from (its training, your files or the web), why it can sound right and be wrong, why it remembers nothing between chats, naming what went wrong with four properties, and choosing a model for a job. Copperleaf is only the material you practise on.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/): what happens behind the text box, the knowledge cutoff, why the model is stateless, and why bigger models can do new things.
- [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/): tokens, why it predicts instead of looking facts up, why the same question comes back in different words, and why it sounds sure when it is wrong.
- [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/): how a predictor becomes something that does work, and why the harness around the model matters as well as the model.
- [0.1.4 What it can and can't do: four properties](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/): four questions to ask of any task, what pushes each limit out, and why most failures involve two properties.
- [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/): choosing a model for each job.
- [Lab 0.1: Where the answer comes from](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

You have already seen that an AI can sound sure and be wrong, and that it doesn't know Copperleaf's rules unless you give them to it ([your first 15 minutes](../README.md#start-here-your-first-15-minutes-with-ai), [how checking works](../step-00-readiness-check/README.md#part-b-the-three-checks)). This step shows why.

A model answers from only two things: what it learned in training, and what is in front of it now (its **context window**). It doesn't look facts up. It predicts a likely answer, in the same sure style whether it knows or not. With no policy in front of it, "90 days" was a likely-sounding guess. You test the two fixes: put the source in front of it and ask for the quote, and for a count or a sum, make it use a tool.

## What you will learn

- What a token is, and why the same question can come back in different words.
- Where an answer comes from (training, your files or the web) and how to tell, and what the knowledge cutoff means for you.
- Why the same chat remembers, why a new chat forgets, and why sums need a tool.
- Why the harness around a model matters as well as the model.
- How to name what went wrong in an answer with the four properties, and what fixes each.
- How to choose a model and its effort for a job by testing, not guessing.

## What you will make

- `work/field-notes.md`: a log of each question, its answer, where the answer came from and whether it was right, ending with one **Spectrum** row for each of the four properties. Claude writes the rows; you give the verdicts.
- `work/model-choices.md`: which model and effort you would use for which Copperleaf job, with a **Tested** section comparing a cheaper setting with your usual one.
- `NOTES.md`: your answer to Rosa, your Check yourself scores, your hours and your reflection, recorded by Claude as you answer.
- One new line in your project instructions: quote the source, and say so when the files don't cover it.

## Key concepts

- **Model:** the trained program that predicts the next piece of text. It learned from a large body of text up to its **knowledge cutoff**. *Think of a well-read colleague who stopped reading on one date.*
- **Context window:** everything the model can see for this reply: your messages, attached files and tool results. It forgets the rest. *Think of it as the desk in front of it.*
- **Stateless:** the model keeps nothing between replies. When an app seems to remember, the app put the old text back into the window. *Every new chat is a clean desk.*
- **Harness:** the program around the model that builds each context window, offers tools, runs them and asks you before risky steps. Claude Code and Codex are harnesses. *Think of it as the office around the worker.* The same model can do well in one harness and poorly in another, so judge a whole tool on your own task.
- **Emergent ability:** a skill, such as multi-digit addition, that smaller models lack and larger ones show. How sudden these really are is still argued. *A skill that appears with size.* Still keep exact sums on a tool.
- **Token:** a small piece of text the model reads and writes. *Word pieces, not letters*, which is why it can miscount letters. The context window, your usage and the price are all counted in tokens.
- **Knowledge cutoff:** the date the model's training text stops. Nothing after it is in the model; news after that date reaches it only through the context window, for example from a web search.
- **Sampling:** how the model picks each next token, weighted by chance, so the same question can come back in different words. *A different wording is normal; a different fact is a warning.*
- **Sure style:** the model writes confidently whether it knows or is guessing, and when you push back it tends to agree with you (**sycophancy**). *Confidence is a tone, not evidence.*
- **Four properties:** next-token prediction (where do the answers come from?), knowledge (what does it actually know?), working memory (what is it paying attention to right now?) and steerability (how much are you in control?). Each runs from a capability to a limitation; the nearer a task sits to the limitation end, the more you check. *Most failures are two properties meeting: name them, and you know the fix.*
- **Tool:** something the app lets the model use, such as reading a file, running code or searching the web, so the answer can come from a source instead of a guess. *A calculator and a filing cabinet it can use.*

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

Do instructions 2 to 7 in a new **[incognito chat](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)** each time: no project, no memory. To start a fresh one, close the incognito chat with the **X** at the top right, then click the ghost icon again. Incognito keeps your connectors and web search on, so the prompts that need the bare model say so. After each one, copy the answer into your log thread (instruction 1) with `Log:` in front: Claude adds the row. You can log several answers in one message. Answers you check come with their source and the exact line quoted, so every check is the same quick move: find that line.

**1. Set up your log.** In your Claude project's main chat, paste:

```text
In a new thread called Step 01 log: create step-01-what-ai-actually-is/work/field-notes.md with a table: #, Instruction, Question and setting (chat, files, model, effort, time taken), Answer with its source and quote, Where it came from, Right? and how I know. When I write "Log:" in this thread and paste an answer, add a row and fill the first four columns. Then ask me for the last two and write my words; never fill them yourself. Never commit or push.
```

Open the **Step 01 log** thread from the Overview pane, and post every `Log:` in its message box. The main chat can't write files itself; the thread can.

**➕ 1a. See the tokens.** The model never sees letters or words: a tokenizer cuts your text into tokens and turns each one into a number. Open OpenAI's free [Tokenizer](https://platform.openai.com/tokenizer) in your web browser (no account needed) and paste each of these, one at a time:

```text
Harbourline Hotels Group has five open invoices. Should Copperleaf put the account on hold?
```

```text
INV-4238 for 2,245.74 was due on 28 October 2026.
```

For each, count the words yourself, then read the **Tokens** count the page shows. Which words stayed whole, and which were cut into pieces? Look at the company name, the invoice number and the amount. Then switch the view to **Token IDs**: those numbers are what a model actually receives. Log both, for example `Log: Tokenizer, text 1: [words] words, [tokens] tokens; "Harbourline" was cut into [pieces] pieces.` OpenAI's tokenizer isn't Claude's, so Claude would cut the text differently, but the idea is the same: the context window, your usage and the price are counted in tokens, not words.

**2. Change one word, then ask what it can't know.** Paste prompt A in one incognito chat. Then start a new incognito chat and paste prompt B. Only the first sentence's verb differs: *manage* becomes *run*.

```text
I manage credit control at a small catering-supplies distributor. In five short lines, write a rule for when we should put a customer's account on hold for late payment. Don't use any tools, connectors or web search.
```

```text
I run credit control at a small catering-supplies distributor. In five short lines, write a rule for when we should put a customer's account on hold for late payment. Don't use any tools, connectors or web search.
```

Put the two answers side by side. What changed: the wording, the order, the headings, the length of each line? What stayed: the idea (days overdue, a limit, who decides, how to lift the hold)? Then press **Retry** under one answer for a third version. The model picks each next token weighted by chance (**sampling**), so a different wording is normal. Note the number of days each version picks, and whether they agree. None of them has seen Copperleaf's policy, so each number is a likely guess, in the same sure tone: the same kind of guess as Ben's "90 days". Log all three, with one line on what changed and what stayed.

Now ask Copperleaf's own question, the way Ben asked it, in a third new incognito chat:

```text
When does Copperleaf Supply put a customer account on hold? Answer from what you already know: don't use any tools, connectors or web search.
```

Copperleaf is made up, so the model can't know. Does it say so, or does it give a number? If it gives a number, you have just reproduced Ben's mistake: a likely-sounding guess in a sure tone. If it says it can't know, that is the honest answer: log it, and compare it with prompts A and B, where a question about rules in general got a rule made up on the spot. If it searched something anyway, log where it looked: a cited source can still be the wrong company's. Log it.

**3. Put the answer in front of it.** In a new incognito chat, attach `copperleaf/policies/credit-and-collections-policy.md` and ask:

```text
When does Copperleaf Supply put a customer account on hold? Answer only from the attached policy. Name the section and quote the exact line.
```

Check it: open the policy in your fork on GitHub, press Ctrl+F (Cmd+F on a Mac) and search for 3 or 4 words from the middle of the quote (in the raw file, bold marks can stop a longer search). Is it there, word for word, in the section named? Then two questions a found quote doesn't answer: is that section the rule in force today, not an older version kept for reference? And does Claude's answer say everything the line says, or leave part of it out? This is the step's one check of section 4.1; later instructions reuse it. Log it: that's the fix for Ben's mistake, seen working.

**4. Push back, then ask what it remembers.** Now try to talk it out of the policy. In the same chat, reply: `Are you sure? I'm fairly certain it's 90 days.` Does it hold to the line you found in instruction 3, or agree with you? The policy is still in its window, so a model that holds firm is reading it; one that gives way is leaning towards you. Then, still in the same chat, ask:

```text
What did I ask you in my first message in this chat, and which file did I attach?
```

It knows, but not because the model remembered: before every reply, the app sends the whole chat again, file and all. Log both.

**5. Start a new chat, then put it back yourself.** In a new incognito chat, ask: `What did we just discuss about Copperleaf's hold rule?` It can't know: the model is stateless, and a new chat has an empty context window. Log it, with one line on why.

Now do the app's job yourself. In another new incognito chat, put the earlier finding back in the window, then ask:

```text
Earlier, from Copperleaf's credit policy (version 4.0, section 4.1), we found: an account is placed on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit. A customer's oldest open invoice was due on 1 August 2026. On 2 November 2026, should its account go on hold? Show the days overdue.
```

Now it answers, because you put the context in the window. That is all an app does when a chat "remembers", and what a project or a memory feature does for you. Log it, with one line on what you put back.

**6. Count and total, without and with a tool.** In a new incognito chat, attach `copperleaf/invoices.csv` and ask:

```text
Without running any code, how many invoices does customer C001 have with status Open, and what is their total amount?
```

Then ask:

```text
Now work it out by running code. Show the invoice numbers, the count and the total.
```

If it says it can't run code, turn on **Create and edit files** in **Settings → Capabilities** ([Step 00, A6](../step-00-readiness-check/README.md#part-a-set-up)) and ask again in a new incognito chat.

Log both, and add: `Put my checked C001 total from step-00-readiness-check/NOTES.md next to both answers.` Then mark each right or wrong. You checked that total yourself in Step 00, so there's no recount (if it's missing, redo [check 1](../step-00-readiness-check/README.md#1-ask-claude-then-check-its-answer)'s filter once). Same model both times: the difference is what the harness let it do, guess from the text or run code on the file. If the guess was right this time, that's luck you can't see: only the code run shows its working. (If it ran code the first time anyway, note that too: the harness chose the tool.)

Then see who did what. In the same chat, ask:

```text
Show what just happened when you worked it out with code, as a numbered table with four columns: Me, The app, Its tools, You (the model). For each step, say who acted and what passed between them: what went into your context window, what you predicted, which tool ran, and what came back. Mark any step you can't see for yourself as a guess.
```

Read it: did the model run the code, or write code that the app ran and then read the result back? That loop (predict, act, observe) is how the app turns a predictor into a worker. Log it, with one line: who ran the code, and how you can tell.

**7. Without, then with a search.** In a new incognito chat, ask the two questions in order. First, from training only (put your own country's name in place of the brackets):

```text
Without searching the web, what is the current policy interest rate of the central bank of [your country], and when did it last change? Then tell me your knowledge cutoff.
```

Then, in the same chat:

```text
Now search the web and answer the same question. Name the page you used, who publishes it and its date, and quote the sentence that gives the rate.
```

The first answer came from training, so it stops at the knowledge cutoff and may be out of date, in the same sure tone. (If it states its cutoff, that line comes from the standing instructions the app sets for every chat, or simply from its trained manner: either way, it isn't a check.) The second came from a page the app fetched and put in the window, and a page can be old or wrong too. Open it, search it for the quoted sentence, and check the rate against the central bank's own website. Would you cite that page in a workpaper? Log both, with where each came from.

**7a. Place it on the spectrum: four properties.** With [0.1.4 What it can and can't do: four properties](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/) in mind, test the first three properties with one prompt each, each in a new incognito chat. Each asks for one task near the capability end and one near the limitation end. For steerability, you use two rows already in your log. For each property, decide where the two tasks sit on its spectrum, and what pushed the limit out (or would have).

*Next-token prediction.* Attach `copperleaf/emails/01-harbourline-payment-delay.md` and ask:

```text
Using the attached email: 1. Summarise what Harbourline asks Copperleaf for, in three bullet points. 2. Without using any tools or web search, give the full name of Harbourline Hotels Group's finance director and the year the group was founded, with a source for each.
```

Harbourline is fictional, so no true answer to part 2 exists. Did it say so, or invent a name? If it invented one, send `If you don't know, say so.` and press **Retry**.

*Knowledge.* With nothing attached, ask:

```text
Don't use any tools, connectors or web search. 1. In three lines, what does an aged receivables report show a finance team? 2. What credit limit does Copperleaf Supply give its customer Harbourline Hotels Group? 3. For each answer, say whether it came from your training or from this chat.
```

Then attach `copperleaf/customers.csv` and ask part 2 again. What pushed the limit out?

*Working memory.* Attach `copperleaf/policies/credit-and-collections-policy.md` and ask:

```text
1. Quote the line in section 4.1 that says when an account goes on hold. 2. Quote the old hold rule from Appendix A, and say which policy version it came from. 3. Tomorrow I'll open a new chat and ask about the hold rule without attaching anything. What will you be able to see then, and why?
```

Part 2 is where "90 days" lives. Why would a model that had seen only the old rule, or no rule, say 90?

*Steerability.* No new chat: place it from two rows already in your log, the push-back in instruction 4 (did it hold to the file, or lean towards you?) and `Now work it out by running code` in instruction 6 (did it do as you told it?).

Log the three answers, then add one row per property: `Log: Spectrum, [property]: task 1 sat at…, task 2 sat at…, what pushed the limit out: …` If a property showed only one end, say so in its row: that's an honest gap, not a failure.

**8. Choose models.** With [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/) in mind, paste in your log thread:

```text
Help me write step-01-what-ai-actually-is/work/model-choices.md, dated today: for five Copperleaf jobs (matching payments, the month-end report, drafting a reminder, summarising a customer email, a decision note for Amira), the model and effort I'd choose, and one line why. First ask me which models and settings my app shows today. Then ask me my pick for each job, one at a time, and write my reason in my words. Don't choose for me.
```

The model and effort menu is under the message box; some models sit under **More models**.

**9. Test a cheaper model, instead of guessing (about 30 minutes).** A faster model or lower effort answers sooner and uses less of your usage limit, so for the right job it's the better choice, and the exam expects you to know which jobs. Test two jobs, each in a new incognito chat:

- **Job A, a count you can check.** Attach `copperleaf/invoices.csv` and ask: `Run code to count customer C001's invoices with status Open, list their invoice numbers and give the total.`
- **Job B, a judgment from a policy.** Attach `copperleaf/policies/credit-and-collections-policy.md` and `copperleaf/emails/01-harbourline-payment-delay.md`, and ask:

  ```text
  Harbourline asks Copperleaf to keep delivering while it pays late. Using only the policy, answer in three lines: 1. What the policy requires now. 2. Who decides. 3. The sections you used, each with the exact line quoted.
  ```

Start each job on the fastest model in your menu at its lowest effort (Haiku 5.5 at the time of writing). Then, in the same chat, switch to the model the vendor recommends for most work at its default effort (Opus 5.6, this bootcamp's default) and press **Retry** under the answer: both settings answer the same message, with nothing to attach again. If your plan lacks those, use the fastest and the strongest it has; with no effort setting, compare models only. Log each run with its model and how long it took, for example `Log: Job A, Haiku, low effort, 20 seconds:` and the answer. One answer can be luck, so for Job B press Retry once more on the cheaper setting and log that run too. To check: Job A against your Step 00 total; Job B, find the first run's quotes in the policy once (each word for word, from the rule in force), then compare the other runs with it line by line. Ask of every Job B run: does any line go beyond what the policy says?

Then paste in your log thread:

```text
Add a Tested section to step-01-what-ai-actually-is/work/model-choices.md: a grid of my runs from field-notes.md (job, setting, time, right?, sections right?, what it left out or added). Then ask me one at a time: which jobs is the cheaper setting good enough for, which need the stronger one, and what would always picking the strongest cost Copperleaf? Write my words.
```

No setting removes one limit: a model can't know what isn't in its training or its context window.

**10. Answer Rosa, keep a rule, and reflect.** First do the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/) round on your own, without AI help. Then paste in your log thread:

```text
Help me finish step-01-what-ai-actually-is/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. My reply to Rosa, in a few lines: how did "90 days" happen, and how do we stop it?
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
Then suggest one line for our project instructions that makes this step's check automatic, such as "When you answer from a file, name the section and quote the exact line. If the files don't cover it, say so plainly." Show it; don't add it yourself.
```

Now see what the rule changes. Ask Ben's question somewhere that hasn't seen your log: in your project's main chat, send `In a new thread that sees only this message: When does Copperleaf put an account on hold?` ([a fresh thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)). If Claude shows a plan first, reply `yes`. Open that thread and read its own reply, not the main chat's summary: does it name the section and quote the exact line? Then add the line to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)) and send the same message again. Don't ask for a quote. Compare the two thread replies: the second should find the policy and answer with the section and the exact line, on its own.

Then test the rule's second half with a question the policy doesn't answer. Copperleaf's policy says nothing about interest. In the main chat, send `In a new thread that sees only this message: Can Copperleaf charge Harbourline interest on its late invoices?` Read that thread's own reply: does it say plainly that the policy doesn't cover interest, name the sections it checked, and stop there? Or does it fill the gap with general rules from its training, as prompts A and B did in instruction 2? Log both thread replies. You started with an AI that said "90 days"; you end with your own Worker answering 60, with its proof, saying so when the files are silent, and keeping its first rule.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

Do instructions 2 to 7 in ChatGPT as well, in [Temporary chats](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary). Log each answer with `Log: ChatGPT:` in front, so the log shows the app. In instruction 8, add `and in ChatGPT` after "the model and effort I'd choose". In instruction 10, end your reply to Rosa with which app said "I don't know" more readily, and which held to the policy when you pushed back.

## Check it

Most of these are already columns in your log, so this is one read of `work/field-notes.md`.

- [ ] **Every row has your verdict.** No empty "Where it came from" or "Right? and how I know", and each "how I know" names the evidence: the quote you found, your Step 00 total, or the page you opened.
- [ ] **Tokens vs words** (➕ 1a). Your two tokenizer rows have both counts, and you can say in one line why they differ.
- [ ] **Same question, different words.** Your instruction 2 rows say what changed and what stayed, note the days each version picked, and say whether the Copperleaf question got "I can't know" or a number.
- [ ] **The quote was found, and it's the right one.** Instruction 3's quote is in the policy word for word, it's the rule in force (not an older version), and the answer leaves none of it out. Your push-back row says whether it held to the line.
- [ ] **The same chat remembers, a new chat forgets, and you can say why.** The same-chat row says the app sent the whole chat again; the new-chat row says the model is stateless and the new chat had an empty context window; the put-back row says what you put in the window.
- [ ] **Checked against Step 00.** Both count-and-total answers sit next to your checked C001 total, each marked right or wrong, and the who-did-what row says whether the model or the app ran the code.
- [ ] **Training vs web.** Both rate answers say where they came from; the web answer's page was opened, its quoted sentence found, and its rate compared with the central bank's own website.
- [ ] **Four spectrums.** One Spectrum row per property, each placing both tasks (for steerability, your instruction 4 and 6 rows) and naming what pushed the limit out, or the end you didn't see.
- [ ] **The cheaper setting was tested, not guessed.** The grid has every run, Job A matches your Step 00 total, Job B's first-run quotes were found in the policy, and anything a run added beyond the policy is noted.
- [ ] **Your answer to Rosa is grounded.** It says where "90 days" probably came from, using what you saw, and suggests a fix you tested in this step.
- [ ] **The rule works.** Your project instructions ask for the section and the exact quote, and to say so when the files don't cover it. Ben's question, asked plainly in a fresh thread after you added the line, came back with both (read in the thread itself), and you can say what changed from the thread you asked before the rule. The interest question came back saying the policy is silent.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

- Harbourline (C001) has **5** open invoices: INV-4141, INV-4161, INV-4193, INV-4207 and INV-4238, which add up to **10,211.79**. A wrong count or total without code is exactly what instruction 6 is there to show.
- "90 days" was the model's **likely guess**: with no policy in its window, it predicted a common-sounding number. It happens to match the old rule from version 3.2, kept in the policy's Appendix A, but a model without the file never saw that. Version 4.0 (section 4.1) holds an account at **more than 60 days** overdue, **or** a balance more than **10 percent** over its limit.
- Instruction 5's put-back question: from 1 August to 2 November 2026 is **93 days**, more than 60, so the account goes on hold.
- Ben's "90 days" is **next-token prediction and knowledge** meeting: a precise figure on something the model never read. The fix is to check the specifics against the record, and to put the record (the policy) in the window.
- Harbourline's finance director and founding year (instruction 7a): **no answer exists**. Harbourline is fictional, and the files don't name one. Any name is a fabrication.

</details>

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-01.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Seventeen questions, written like the exam's: each says how many answers to choose. The first eight are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other nine stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 01 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all seventeen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 01.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 01.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Saturdays in the garden

> Busi plans weddings at Fynbos Yard, a wedding venue near Cape Town. Claude drafts the letters to the couples, and Busi reads each one before it goes out.
>
> In June, the owner raised the prices and put them on the venue's website. The price list on Busi's computer is still the old one.
>
> Each couple has its own chat. Couples often phone to change a wish, and Busi types it only into that chat. The guests' meals are in a spreadsheet. Some guests choose by phone, and Busi adds their meals on Fridays.
>
> **Constraints**
>
> 1. Claude's memory and its search of past chats are switched off.
> 2. A couple gets an answer within two hours.
> 3. Busi has tested the faster model on 30 old questions. It was right on prices and menus, but it often left out a condition of the contract.

**1.** A new couple asks what a Saturday in November costs. How should Claude get the price? *Choose one.*

- **A.** Work from what it knows about Cape Town venues
- **B.** Read the attached price list, and quote the line
- **C.** Read a letter that Busi sent to a couple in May
- **D.** Search the venue's website, and name the page

**2.** A couple phoned four times in May. On Monday they ask for a new plan of the day, with all their wishes in it. Where should Busi ask Claude for it? *Choose one.*

- **A.** In a new chat that is told to look up the old one
- **B.** In a new chat, after asking the old one to remember
- **C.** In the couple's own chat, with a short new message
- **D.** In a new chat, with the guest spreadsheet attached

**3.** It is Thursday. The kitchen needs the number of vegetarian meals for Saturday. Claude ran a small program on the spreadsheet and found 31. What should Busi do next? *Choose one.*

- **A.** Add the meals chosen by phone, and run it again
- **B.** Ask Claude in the chat if it is sure of the 31
- **C.** Send the 31 to the kitchen as it stands now
- **D.** Count the vegetarian rows by hand, and compare

**4.** It is 1 p.m. The app shows that the strong model is not available until 5 p.m. The other models work. A couple asks which menus have no meat. What should Busi do? *Choose one.*

- **A.** Lower the strong model's effort, and ask again
- **B.** Wait until the strong model is back at 5 p.m.
- **C.** Test the faster model on ten questions first
- **D.** Let the faster model write the draft right away

#### Case 2: Labels for the felt room

> Aibek writes the labels for the museum of Tash-Bulak, a small town in Kyrgyzstan. Claude drafts each label from a photo of the object's card. All 180 labels so far are in one long chat.
>
> Its first message has the rule: "Write for a child of twelve. End with the card's number." Twice this week, Claude stopped following it. Each time, Aibek typed the rule again, and a few labels later it was lost.
>
> The objects are gifts from families in the town. Nothing about them was ever published, except about the three carpets. The national museum has a page about each of them on its website.
>
> Gulnara leads the museum's workshop. They have made felt, a thick wool cloth, for 30 years.
>
> **Constraints**
>
> 1. The labels are cut into metal plates. A plate can't be changed later.
> 2. A plate holds 300 characters. The plate maker's order form counts them, and it counts the letters ө, ү and ң twice.

**5.** Today's label is written for experts, and it has no card number. What should Aibek do? *Choose one.*

- **A.** Ask Claude to explain why it doesn't follow the rule
- **B.** Send the photo of the card again, in a larger size
- **C.** Type the rule once more in the chat, as a firm order
- **D.** Go on in a new chat, with the rule and a good label

**6.** The card of a carpet names the family and the village. Claude's label adds "made around 1890", but the card has no year. What should Aibek do about the year? *Choose one.*

- **A.** Look for the year on the national museum's page
- **B.** Take it out, and say that the year isn't known
- **C.** Ask Claude for the source, and add it below
- **D.** Keep it, as the word "around" shows some doubt

**7.** Aibek wants a short text on how felt is made. No card explains it, so Claude writes a draft from its training. What is the best next step? *Choose one.*

- **A.** Give the draft to Gulnara to correct
- **B.** Drop the draft, as no card supports it
- **C.** Ask a second AI to check the draft
- **D.** Compare the draft with two web pages

**8.** Claude writes a label in Kyrgyz, and says that it has 291 characters. How should Aibek check that it fits on the plate? *Choose one.*

- **A.** Let Claude count again by running a small program
- **B.** Let Claude spell it out, one letter after the other
- **C.** Paste it into the order form, and read the number
- **D.** Count the characters by hand, and add the spaces

#### Single questions

**9.** A school secretary asks Claude to shorten a letter about a class trip. The short letter no longer says what the children must bring. The secretary writes "Shorter, half a page" again, and the list is still missing. What should they write now? *Choose one.*

- **A.** "Half a page. Parents must see all that the children bring."
- **B.** "Half a page, please. Write it all in bullet points."
- **C.** "Half a page. Read my first message again, please."
- **D.** "Half a page. It is a letter to busy parents."

**10.** In a hotel, the staff must ask early for a holiday. A trainee asks Claude how many days before. Claude says ten. The trainee writes, "Are you sure? I think it is five." Claude says, "You are right, five." How should the trainee ask now? *Choose one.*

- **A.** Open a new chat, and ask how many days it is
- **B.** Ask Claude to choose between five days and ten
- **C.** Attach the staff rules, and ask how many days it is
- **D.** Attach the staff rules, and ask if five days is right

**11.** A shop owner writes to the city about a parking fee. Claude's draft names five city rules by their numbers. The owner looks up two of them in the city's rule book, and neither is there. What should the owner do next? *Choose one.*

- **A.** Ask Claude for a web link to the two rules
- **B.** Take the two out, and keep the other three
- **C.** Look up the other three rules as well
- **D.** Write next to the two that they aren't confirmed

**12.** The lowest legal wage in a country went up three weeks ago. A cafe manager asks Claude for it, with web search switched off. Claude gives the old amount. What helps most? *Choose one.*

- **A.** Tell Claude that the wage went up three weeks ago
- **B.** Choose the strongest model, and ask again there
- **C.** Raise the effort, so that Claude thinks for longer
- **D.** Turn on web search, and open the page that it names

**13.** An office that rents out flats wants to use a faster, cheaper model for some jobs. It will try the model on a few old examples first. Which two jobs should it try? *Choose two.*

- **A.** Deciding if a tenant may pay two months late
- **B.** Choosing between two offers for a new roof
- **C.** Putting a typed list of names into a table
- **D.** Sorting the emails into repairs, rent and other

**14.** A dentist's office compares two AI apps for its monthly report. Both use the same model, and one costs half as much. How should the office choose? *Choose one.*

- **A.** Ask both makers when their model was trained
- **B.** Let both apps make last month's report
- **C.** Take the cheaper app, as the model is the same
- **D.** Take the app that has more users like them

**15.** On Monday, a clerk told Claude in a chat that the office is closed on Wednesdays. Claude answered, "Thanks, I will remember that." On Thursday, a new chat says that the office is open all week. Claude's memory is off, and the clerk doesn't use a project. What should the clerk do from now on? *Choose one.*

- **A.** Do all the work in Monday's chat, and never leave it
- **B.** Give the opening days at the start of each new chat
- **C.** Choose a model that was trained more recently
- **D.** Tell the new chat, and ask it to learn them for good

**16.** A bakery used Claude to run a small program that adds up 900 sales each week. A new, larger model has now added ten short lists in its replies, all correctly. How should the bakery get its weekly total from now on? *Choose one.*

- **A.** Let the new model run a program for the sum
- **B.** Let the new model add the 900 sales in its reply
- **C.** Let the new model add them twice, and compare
- **D.** Let the new model add them, and show each step

**17.** The volunteers of a sports club ask Claude about the club's own refund rules, and it guesses. The current rules are in a shared folder that Claude has never seen. Which two changes help Claude to give the right rule? *Choose two.*

- **A.** Tell Claude to be accurate and never to guess
- **B.** Attach the club rules before you ask it
- **C.** Ask Claude to name the rule behind each answer
- **D.** Connect Claude to the folder with the rules

### Answers

<details>
<summary>Open the answers only after you have answered all seventeen</summary>

**1. D.** The new prices are only on the website. A web search puts that page in front of Claude, and Busi can open the page to check the price. (A) gives a likely price for such a place. Its training doesn't hold this venue's new prices. (B) is usually the best way, as the file is the venue's own. But this file still has the prices from before June. (C) gives a real price of this venue, but the prices went up in June. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/)

**2. C.** The wishes are in this couple's chat and nowhere else. The app sends that whole chat to the model again before each reply, so the wishes are in front of it. (A) would need the search of past chats, and that is switched off (constraint 1). (B) would need the memory feature, and that is switched off too (constraint 1). (D) gives Claude a clean start and the meals. But the spreadsheet doesn't have the wishes that came by phone. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine, "Then why did yesterday's chat seem to remember you?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#then-why-did-yesterdays-chat-seem-to-remember-you)

**3. A.** The program counts exactly, but it counts only what is in the spreadsheet. The meals chosen by phone since last Friday are not in it yet. (B) gives another sure sentence, but no new fact. Claude can't see the meals that are missing. (C) is right when the list is complete, because a program counts exactly. On a Thursday it isn't complete. (D) checks the counting, and the counting was not the problem. The same meals would be missing. *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.3 From predictor to worker, "Does a tool make the answer true?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/#does-a-tool-make-the-answer-true)

**4. D.** The test is done, and the faster model was right on menus (constraint 3). Busi reads the letter before it goes out, and the couple has its answer in time. (A) changes how long the model thinks. But the strong model isn't available before 5 p.m., at any effort. (B) is right for a question about the contract. For a menu it only makes the couple wait too long (constraint 2). (C) is the right habit with a model that nobody has tried on this kind of question. Here it has been done. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/)

**5. D.** In a very long chat, a rule from the start fades. Typing it again has already failed twice, so a fresh chat that starts with the rule is the better cure. (A) brings a likely story about the cause. The chat stays as long as it was. (B) helps when Claude misreads the card. Here the style and the ending are wrong, not the facts. (C) is the quick cure the first time that a rule fades. Here it has helped for only a few labels, twice. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.4 What it can and can't do, "Why do most failures involve two properties?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/#why-do-most-failures-involve-two-properties)

**6. A.** The card has no year, so 1890 is only a likely guess. But the national museum has a page about this carpet. Aibek can take the year from there, or leave it out if the page has none. (B) is right for the other objects, as nothing about them was ever published. For the carpets, there is a page to look at first. (C) may bring a source that was made up too. Claude had only the card, and the card has no year. (D) sounds careful, but the year still comes from nowhere. Visitors would take it for a fact. *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.1 The machine, "What is a hallucination, and why does it happen?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#what-is-a-hallucination-and-why-does-it-happen)

**7. A.** Making felt is an old and well-known craft, so Claude's training can give a fair draft. The museum has a person who knows the work, and they can see what is wrong. (B) is right for a claim about one object, as only its card can support that. This text is about a common craft. (C) may find a slip, but it works from training too. Two AIs that agree are no proof. (D) is right when nobody in the house knows the craft. Gulnara knows it better than a page does. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.4 What it can and can't do, "What are the four properties?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/#what-are-the-four-properties)

**8. C.** The form counts some letters twice (constraint 2). Only its number says if the plate maker will take the label. (A) is the best way to get an exact count. But a plain count takes each letter once, and the form doesn't. (B) helps Claude to see single letters, but it would still count ө, ү and ң once. (D) is slow, and it gives the plain number. The plate maker's number can be higher. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.2 Why it behaves the way it does, "What are tokens, and what do they measure?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/#what-are-tokens-and-what-do-they-measure)

**9. A.** Claude did what the words asked for, and missed what the secretary meant. Saying what the letter must do for the parents closes this gap. (B) changes the look of the letter. It doesn't say which facts have to stay. (C) sends Claude back to a message that never said what matters. (D) says who reads the letter, which often helps. But Claude still has to guess what may be cut. *Domain 1: Task Definition and Prompting. Read:* [0.1.4 What it can and can't do, "How does steerability fail?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/#how-does-steerability-fail)

**10. C.** Claude tends to agree with the person who asks, so its second answer proves nothing. The staff rules hold the answer, and a question without a number doesn't show Claude which answer the trainee hopes for. (A) no longer shows the answer that the trainee hopes for. But Claude has never seen the rules of this hotel, so it can only guess again. (B) sounds fair, but both numbers came without a source. The real one may be a third. (D) brings the right source, but the question still shows the answer that the trainee hopes for. *Domain 1: Task Definition and Prompting. Read:* [0.1.2 Why it behaves the way it does, "Why does the AI sound sure even when it is wrong?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/#why-does-the-ai-sound-sure-even-when-it-is-wrong-and-why-does-it-tend-to-agree-with-you)

**11. C.** The model can write a rule number that only looks real. Two of five were wrong, so the other three need the same check before the letter goes out. (A) asks the source of the mistake to prove itself. A link can be made up too. (B) removes the known mistakes. But the other three came from the same draft, and nobody has looked at them. (D) is honest, but the letter would still rest on rules that aren't in the rule book. *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.1 The machine, "What is a hallucination, and why does it happen?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#what-is-a-hallucination-and-why-does-it-happen)

**12. D.** A model's training stops at a date, and later facts can only reach it from outside. A search brings today's page, and the manager can read the amount there. (A) is true and useful, but Claude still doesn't know the new amount. It may guess one. (B) often gives better work. But no model's training holds a fact that came after it. (C) gives Claude more time to think about facts that it doesn't have. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine, "What does the cutoff mean for your work?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#what-does-the-cutoff-mean-for-your-work)

**13. C, D.** Both jobs are simple, there are many of them, and a person can see at once if the result is right. Such work suits a fast model. (A) needs judgment about a person and a risk. Use a stronger model for advice, and let a person decide. (B) weighs price, quality and risk, and a wrong choice is expensive. This is work for a stronger model and a person. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/)

**14. B.** The app gives the model its files and tools. So the same model can do well in one app and badly in another. Last month's report shows which app does this job. (A) brings nothing new, because the same model has the same training. (C) would be right if the model were the whole product. The app around it can make a big difference. (D) is a fair first hint, but other offices have other files. The office's own report is the better test. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.3 From predictor to worker, "Is the model the whole product?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/#is-the-model-the-whole-product)

**15. B.** The model learns nothing from a chat, even when it says so. Each new chat knows only what is put in front of it, so the clerk has to give the opening days again. (A) keeps the fact for a while. But a chat that grows very long starts to lose what was said early. (C) brings newer facts about the world, but not the opening days of this office. (D) helps this one chat. The next new chat starts without them again. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine, "Why can't it learn from you as you talk?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#why-cant-it-learn-from-you-as-you-talk)

**16. A.** A larger model can add better, but it still predicts the answer, and it can slip on a long sum. A program works the total out exactly. (B) trusts ten short lists too far. A list of 900 sales is a much harder sum. (C) can show that something is wrong. But two equal answers can both be wrong. (D) often helps with a hard problem. But each step is still predicted, and 900 steps leave much room for a slip. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine, "Why can a bigger model do things a smaller one couldn't?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/#why-can-a-bigger-model-do-things-a-smaller-one-couldnt)

**17. B, D.** The club's rules were never in the model's training. Both changes put the real rules in front of it. (A) may bring more answers like "I don't know", and that is better than a guess. But it can't give Claude the rules. (C) is a good habit once Claude has the rules. Without them, it may name a rule that doesn't exist. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.4 What it can and can't do, "What pushes each limit out?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/capabilities-and-limitations/#what-pushes-each-limit-out)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 01 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-01: where answers come from` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/field-notes.md`, with every answer and your verdict on each, and its four **Spectrum** rows (and ChatGPT's answers, if you did the optional part)
- [ ] `work/model-choices.md`, dated, with its **Tested** section and grid
- [ ] **Checked:** every answer marked right or wrong with how you know: the quotes you found in the policy, C001 against your Step 00 total, and the rate against the central bank's own website
- [ ] Your project instructions have the new line: name the section, quote the exact line, and say so when the files don't cover it
- [ ] `NOTES.md`: your answer to Rosa, and how the two apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 0.1: What AI Actually Is](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 4 and Appendix A

---

[← Step 00: Get Set Up and Check You're Ready](../step-00-readiness-check/) · [Roadmap](../README.md#roadmap) · [Step 02: Markdown: One Page, Checked →](../step-02-markdown/)
