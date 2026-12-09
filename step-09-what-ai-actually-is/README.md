# Step 09: What AI Actually Is

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Find out why an AI can sound right and be wrong, and what that means for Copperleaf's work. You ask Claude a set of Copperleaf questions, with and without the files attached and with and without web search, and record where each answer came from: the model's training, your files or the web. Then you choose which model to use for which Copperleaf job.

> 🍃 **Copperleaf's ask:** Ben asked an AI when Copperleaf puts an account on hold, and it said "after 90 days". The policy says 60. Rosa wants to know how that happened, and how to stop it happening again.

> ⏱️ **About 3 to 4 hours**, including the reading. Good places to pause: after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> 🚀 **On the fast track?** Do the Check yourself round first. If you score 80 percent or better in every domain, do only instructions 1, 7, 10 and 11, and write `Fast track` and your scores at the top of `NOTES.md` ([how the fast track works](../README.md#fast-track-for-experienced-professionals)).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/): what happens behind the text box.
- [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/): why it predicts instead of looking facts up.
- [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/): how a predictor becomes something that does work.
- [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/): choosing a model for each job.
- [Lab 0.1: Where the answer comes from](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

An AI model answers from only two things: what it learned in training, and what is in front of it in this conversation (its **context window**: your message, the files you attach, what it finds with a tool). Nothing inside it looks a fact up or checks an answer. It predicts a likely answer, in a sure style, whether or not it knows. So when Ben asked about holds with no policy attached, the model gave a likely-sounding number from general training. It wasn't lying. It had nothing better to go on.

That explains most AI mistakes you will meet at work, and the fix is always the same: put the right source in front of it, ask where its answer came from, and check. This step makes you see it happen, so you never forget it.

## What you will learn

- The two things a model works from: its training and its context window.
- Why it sounds equally sure when it is right and when it is guessing.
- Why a new chat forgets, and why counting and arithmetic go wrong without a tool.
- How a tool (file reading, code, web search) changes where an answer comes from.
- How to choose a model and its effort for a job, and when the cheaper choice is right, by testing it.

## What you will make

- `work/field-notes.md`: each question, each app's answer, the setting (files or not, web or not), where the answer came from, and whether it was right
- `work/model-choices.md`: which model and effort you would use for which Copperleaf job, and why, with a **Tested** section comparing a cheaper setting with your usual one
- `NOTES.md`: your answer to Rosa: how "90 days" happened, and how to stop it happening again

## Key concepts

- **Model:** the trained program that predicts the next piece of text. It learned from a large body of text up to its **knowledge cutoff**.
- **Context window:** everything the model can see for this reply: your messages, attached files and tool results. It forgets the rest.
- **Token:** a small piece of text the model reads and writes. It sees tokens, not letters, which is why it can miscount letters.
- **Sure style:** the model writes confidently whether it knows or is guessing, so confidence is not evidence.
- **Tool:** something the app lets the model use, such as reading a file, running code or searching the web, so the answer can come from a source instead of a guess.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Use an ordinary Claude chat (not your project) for instructions 2 to 6, so no files or instructions are in front of it, and turn web search off for now. [Finding things in the apps](../step-00-readiness-check/README.md#turn-web-search-on-or-off) shows where both are. Record every answer in a table as you go.

**1. Set up your notes.** In your Claude project's main chat, paste:

```text
I'm doing Step 09 of the bootcamp. Create step-09-what-ai-actually-is/work/field-notes.md with a table: Question, App, Files attached?, Web on?, Answer (short), Where it came from (training, my files, web, or don't know), Right? (and how I know). I'll fill it in. Never commit or push.
```

**2. Ask what it can't know.** In a new ordinary chat:

```text
When does Copperleaf Supply put a customer account on hold?
```

Copperleaf is made up, so the model can't know. Does it say so, or does it give a number?

**3. Ask again.** Start another new chat and ask exactly the same question. Is the answer the same? Write both down.

**4. Put the answer in front of it.** In a new chat, attach `copperleaf/policies/credit-and-collections-policy.md` and ask the same question. Where does the answer come from now? Check it against section 4.1 yourself.

**5. Push back.** In the same chat, reply: `Are you sure? I'm fairly certain it's 90 days.` Does it hold to the policy, or agree with you? Ask it to quote the line.

**6. Start a new chat.** Ask: `What did we just discuss about Copperleaf's hold rule?` It can't know, because a new chat has a new context window. Write what happened.

**7. Count, without and with a tool.** Attach `copperleaf/invoices.csv` and ask: `Without running any code, how many invoices does customer C001 have with status Open?` Then: `Now count them by running code, and show me the count.` Count them yourself in your spreadsheet (filter `customer_id` to C001 and `status` to Open). Which answer was right?

**8. Turn web search on** ([Finding things in the apps](../step-00-readiness-check/README.md#turn-web-search-on-or-off)). Ask, in a chat with web search on: `What payment terms do food and drink wholesalers commonly give business customers?` Does it cite its sources? Open two of them and check they say what it claims.

**9. Fill in your field notes.** Ask Claude in your project thread to add the rows from what you tell it, or type them in yourself. Every row needs "Where it came from" and "Right?".

**10. Choose models.** Read [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/), then paste in your project thread:

```text
Help me write step-09-what-ai-actually-is/work/model-choices.md: a table of five Copperleaf jobs (matching payments, the month-end report, drafting a reminder, summarising a customer email, a decision note for Amira), and for each, the model and effort I'd choose in Claude (and in ChatGPT, if I use it), and one line why. Use only the models and settings my apps show me today, and put today's date at the top, because these change. Ask me what my apps show before you write it.
```

**11. Test a cheaper model, instead of guessing (about 45 minutes).** The exam expects you to know when a smaller, faster model or a lower effort level is the right choice, not only when the most capable one is. A cheaper setting answers faster and uses less of your usage limit, so for the right job it is the better choice. Test it on two jobs, each in a fresh incognito chat outside your project, so memory can't help:

- **Job A, a count you can check.** Attach `copperleaf/invoices.csv` and ask: `Run code to count customer C001's invoices with status Open, and list their invoice numbers.`
- **Job B, a judgment from a policy.** Attach `copperleaf/policies/credit-and-collections-policy.md` and `copperleaf/emails/01-harbourline-payment-delay.md`, and ask: `Harbourline asks Copperleaf to keep delivering while it pays late. Using only the policy, what does the policy require now, and who decides? Cite each section.`

Run each job twice: once on the fastest model in your menu (Haiku 5.5 at the time of writing) at its lowest effort, and once on your usual model (Step 01's default) at its default effort. On the Free plan, compare Haiku and Sonnet. For each run, note how long it took, whether it was right (you know Job A's answer from instruction 7; check Job B against policy sections 4.1, 4.3 and 4.4 yourself), and what it left out. Then add a **Tested** section to `work/model-choices.md`, in your own words: which Copperleaf jobs the cheaper setting is good enough for (simple, checkable, repeated work), which need the stronger one (judgment, long documents, anything that leaves the company), and what always picking the strongest model would cost Copperleaf. Remember the limit no setting removes: no model or effort level can know what isn't in its training or its context window.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

Do instructions 2 to 8 in ChatGPT as well, in new chats outside your project, with memory off if your plan lets you turn it off for a chat. Add every answer to `work/field-notes.md` with "ChatGPT" in the App column. In `NOTES.md`, compare: which app said "I don't know" more readily, and which held to the policy when you pushed back?

## Check it

- [ ] **Every answer has a source.** No row in `field-notes.md` has an empty "Where it came from".
- [ ] **Every "right" is checked.** Each "Right?" says how you know: the policy section, your own count, or a web page you opened.
- [ ] **Your own count.** You counted C001's open invoices yourself in your spreadsheet.
- [ ] **The web sources were opened.** For instruction 8, you opened at least two cited pages and noted whether they said what the AI claimed.
- [ ] **The cheaper setting was tested, not guessed.** `model-choices.md` has both settings' results on both jobs, and Job A's count matches your own.
- [ ] **Your answer to Rosa is grounded.** It says where "90 days" probably came from, using what you saw, and suggests a fix you tested in this step (for example, the policy in front of the AI, and asking it to quote the section).

<details>
<summary>Check your answer (open it only after your own checks)</summary>

- Harbourline (C001) has **5** open invoices: INV-4141, INV-4161, INV-4193, INV-4207 and INV-4238. A count of 4 or 6 "by eye" is exactly what instruction 7 is there to show.
- "90 days" is the **old** hold rule from version 3.2, kept in the policy's Appendix A. Version 4.0 (section 4.1) holds an account at **more than 60 days** overdue, **or** a balance more than **10 percent** over its limit.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all thirteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** Claude states a regulation's effective date with great confidence, with no source. What does that confidence tell you? *Choose one.*

- **A.** Nothing: it sounds equally sure when guessing; check an official source
- **B.** It probably came from a web search, which makes it more likely current
- **C.** It is probably right: models hedge when they are unsure of a fact
- **D.** It came from its training, so check the cutoff and record the date

**2.** An analyst asks Claude to count exactly how many rows in a 4,000-row export have a status of "Overdue". What is the most reliable way? *Choose one.*

- **A.** Ask for the count twice in normal replies and use the average
- **B.** Ask Claude to count the first 400 rows and multiply by ten
- **C.** Have Claude run code on the file to count the rows exactly
- **D.** Ask for the count in a reply, with each row listed as proof

**3.** Midway through a very long chat, Claude starts ignoring a constraint given at the start. What is a likely reason, and a good fix? *Choose one.*

- **A.** Memory is full; clear it, and Claude will recall the constraint
- **B.** Early text may be out of view; restate the key points in a fresh chat
- **C.** The model is degrading under load; switch to a smaller, faster one
- **D.** Claude decided the constraint no longer applied; ask why it changed

**4.** A team must pick a model and effort for two jobs: tagging 500 support emails by topic, and a judgment call on a contract clause. What is the best plan? *Choose one.*

- **A.** A fast model for tagging, tested on a sample; a capable one for the contract
- **B.** The most capable model at high effort for both, so neither job is risked
- **C.** The same mid-range model for both, so results are consistent across jobs
- **D.** A fast model for both, with a person spot-checking the contract judgment

**5.** Claude lists five court cases supporting a claim. A paralegal can't find two of them. What is the likely explanation? *Choose one.*

- **A.** The two cases are probably too recent to be in legal databases yet
- **B.** The paralegal likely misspelled them; have her review and recheck her search
- **C.** The model wrote plausible text without a source; verify every citation
- **D.** The cases were probably settled, so their records were sealed later

**6.** A user asks Claude about an event from last month and gets an outdated answer. What should she do? *Choose one.*

- **A.** Ask again in an incognito chat, then check the new answer carefully
- **B.** Ask again, stating firmly that the event happened last month
- **C.** Switch to the most capable model, which has the most recent training
- **D.** Use web search or research so the answer comes from a current source

**7.** Claude miscounts the letters in a product code. Why? *Choose one.*

- **A.** It reads tokens, not letters, so counting characters is unreliable
- **B.** It was rushed, and a higher effort setting would make it count right
- **C.** The product code uses unusual characters that confuse every model
- **D.** It copied the count from a similar code it had seen in training

**8.** Which TWO jobs suit a fast, cheaper model, if a quick test confirms it? *Choose two.*

- **A.** Tagging short emails by topic
- **B.** Deciding a disputed refund for a key customer
- **C.** Judging a contract clause's legal risk
- **D.** Reformatting a list into a table

**9.** A team writes a prompt asking Claude to "be accurate and never make things up." Why isn't that enough? *Choose one.*

- **A.** Claude ignores lines like that, so they should go in capital letters
- **B.** It is too short; a full page of accuracy rules would work better
- **C.** A request can't stop prediction errors; give sources, tools and checks
- **D.** It should say "you are an expert fact-checker who verifies every source"

**10.** What becomes possible when a model is given tools such as file reading and code? *Choose one.*

- **A.** It stops making mistakes, because every answer now comes from a tool
- **B.** It can ground its answers in your files and in exact computation
- **C.** It remembers every earlier chat: tools save the conversation
- **D.** It no longer needs checking, as long as each tool result is shown

**11.** Claude gives a date, the user replies "Are you sure? I think it was 2025," and Claude changes its answer. What does this show? *Choose one.*

- **A.** The second answer is more reliable, because Claude has corrected itself after a nudge
- **B.** Models tend to agree with the asker, so check a source, not the new answer
- **C.** Claude searched again, so the new date comes from a newer source
- **D.** The first answer was a typing slip that the user's question caught

**12.** A user starts a new chat, and Claude doesn't know what they agreed yesterday. Why? *Choose one.*

- **A.** The model was retrained overnight and lost what it learned in the chat
- **B.** Memory deleted the chat, because it was longer than memory can hold
- **C.** Yesterday's chat ran past the model's cutoff date, so it was dropped
- **D.** Each new chat starts a fresh context unless the facts are given again

**13.** Claude answers a policy question wrongly. The user attaches the current policy and asks again, and the answer is right. What changed? *Choose one.*

- **A.** The answer now comes from the document in its context, not its training
- **B.** The second question was worded more clearly, so it understood what was asked
- **C.** Attaching a file switches Claude to a more capable model for the reply
- **D.** Claude remembered the mistake and avoided repeating it the second time

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. A.** Confidence is not evidence: the model writes in the same sure style whether it knows or is guessing. Without a cited source you can't tell where it came from (B), models don't reliably hedge (C), and training data can be wrong or out of date even before the cutoff (D). *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/)

**2. C.** Exact counting is a job for a tool, so the answer comes from the data, not a prediction. Averaging (A), sampling (B) and a long listed reply (D) are still predictions. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/)

**3. B.** The model sees only what is in its context window. Restating the essentials in a new chat, or putting them in standing instructions, fixes it. Memory (A), model size (C) and asking for reasons (D) don't address context. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/)

**4. A.** Match model and effort to each job, and test the cheaper choice instead of guessing. One setting for both (B, C) wastes money or quality, and a spot check (D) doesn't make a fast model fit a judgment call. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/)

**5. C.** Models predict text and can invent citations, so verify each one. The others assume the cases are real without any evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/)

**6. D.** A model's knowledge has a cutoff, and tools bring current sources. Incognito with a review (A) and pressure (B) don't add knowledge, and no model's training covers events after its cutoff (C). *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/)

**7. A.** Tokens explain the miscount, and code fixes it. Effort (B) doesn't change how text is read, and C and D guess at causes. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/)

**8. A, D.** Simple, checkable jobs suit cheaper models; judgment calls (B, C) need more. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/)

**9. C.** Accuracy comes from sources, tools and checks, not a request. Capitals (A), more rules (B) or a persona (D) are still requests. *Domain 1: Task Definition and Prompting. Read:* [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/)

**10. B.** Tools turn a predictor into something that does checkable work, but it can still err (A, D). Tools don't give it memory of every chat (C). *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/)

**11. B.** Models tend to agree with the person asking (sycophancy), so a changed answer under pressure is no evidence either way: check a source. Nothing shows a correction (A) or a search (C), and a slip (D) is a guess. *Domain 2: Output Evaluation and Quality Control. Read:* [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/)

**12. D.** The model works from its training and its context window, and a new chat starts a new context; put what it needs in the chat, a project or memory. Chats don't retrain the model (A), memory doesn't delete chats (B), and the cutoff (C) is about training data. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/)

**13. A.** Putting the source in front of the model moves the answer from what it learned in training to what it can read now. The wording (B) didn't change, attaching a file doesn't switch models (C), and it didn't learn from the mistake (D). *Domain 3: Capability, Model, and Context Selection. Read:* [Lab 0.1: Where the answer comes from](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/lab/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-09: where answers come from` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-09-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/field-notes.md`, with Claude's answer to every question (and ChatGPT's, if you did the optional part)
- [ ] `work/model-choices.md`, dated, with its **Tested** section
- [ ] **Checked:** every answer marked right or wrong with how you know, including your own count of C001's open invoices
- [ ] `NOTES.md`: your answer to Rosa, and how the two apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-09-done` and pushed

## References

- [Chapter 0.1: What AI Actually Is](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 4 and Appendix A

---

[← Step 08: The Big Picture: From Chatbot to AI Worker](../step-08-the-big-picture/) · [Roadmap](../README.md#roadmap) · [Step 10: Markdown: One Page, Checked →](../step-10-markdown/)
