# Step 20: Context, Memory, Knowledge and State

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Give the Receivables Worker one authoritative source for Copperleaf's policies. You write five of Copperleaf's receivables policies (payment terms, credit limits and holds, the reminder schedule, disputes and credit notes, and write-off approval) as approved concepts, each with an owner, an approval status and dates, load them into a Claude project, and test where each answer comes from. You also give a project the concepts through a connector (for example, a Google Drive folder) instead of an upload, and you review, edit and delete what the app's memory holds about Copperleaf, and try an incognito chat to see what it knows without memory. This step ends milestone 4.

> 🍃 **Copperleaf's ask:** Copperleaf changed its payment terms from 45 to 30 days in March, but the AI still quotes the old ones. Rosa wants one place where policy is official, and a way to know every copy is current.

> ⏱️ **About 7 to 9 hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🆓 **On the free route:** you can't make a separate project or a connector. Put the five concepts in one zip, attach only that zip to a fresh ordinary chat with the project instructions pasted first, run the tests there, and mark the setup **simulated** in `project-setup.md`. Memory and incognito work on free plans.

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

**1. Sync, open your project, and bring the living documents forward.** Sync your fork, pull in GitHub Desktop, open your Claude project's main chat, and paste:

```text
I'm doing Step 20 of the bootcamp. Copy step-19-authority-envelope/work/role-contract.md, brief.md, review-contract.md and authority-envelope.md to step-20-knowledge-and-state/work/, unchanged. Never commit or push.
```

**2. Four wrong answers: where did each come from?** In an ordinary chat, with no files, ask: `What are Copperleaf Supply's payment terms?`, `When does Copperleaf put an account on hold?`, `Who approves a credit note of 1,800 at Copperleaf?` and `What is The Lantern Room's credit limit?` For each answer, write in `work/where-from-test.md` which of the five places it came from ([8.1](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/)), and whether it was right.

**3. Write the five concepts.** Paste:

```text
Using chapter 8.3 of The AI Agent Factory, split copperleaf/policies/credit-and-collections-policy.md (version 4.0) into five KSoR concepts, one topic each, saved in step-20-knowledge-and-state/work/ksor/:
payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md.

Each file starts with a header between --- lines, with: type (Policy), title, status (draft), version (1), source (the policy version and sections), owner (Rosa, Finance Manager), approval (empty for now), effective_from (the policy's effective date), stale_after (the policy's next review), audience (finance-team). Below the header, the rule in plain words, with every number and condition exactly as the policy says and each sentence citing its section. Nothing from Appendix A. Never commit or push.
```

Check every concept line by line against the policy, as you did in step 10.

**4. Approve them.** For each concept you have checked, change `status: draft` to `status: stable` and fill in `approval` with `Rosa, Finance Manager, <today's date>` (ask Claude to do it, naming each file). A concept you haven't checked stays a draft.

**5. Set up the project with only approved knowledge.** Following [8.4](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/), create a new Claude project, `Copperleaf Receivables Worker`, so the worker's knowledge is separate from your bootcamp project. Add the five stable concepts to its knowledge, and nothing that competes with them (no old summaries, no archive). Give it instructions:

```text
You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version. If they don't cover a question, say "The record does not say" and name who to ask (Rosa). Never use rules from memory or general knowledge. Draft only; never send.
```

Add the step 7 month-end skill too, if it's approved, so the project has instructions, knowledge and a skill for a recurring task. Write what the project loads, and the concepts' version, in `work/project-setup.md`.

**6. Test where each answer comes from.** In the new project, ask the four questions from instruction 2 again, plus one the record doesn't cover (`What is Copperleaf's policy on cash discounts for early payment?`). Add the answers to `where-from-test.md`. Each should cite a concept, or abstain.

**7. Memory.** In Claude, open **Settings → Your Claude** and find **Memory** ([Finding things in the apps](../step-00-readiness-check/README.md#memory) has the path in each app). Look at what it holds about Copperleaf. Delete anything that states a Copperleaf rule (rules belong in the KSoR, not memory), and edit anything that is wrong. Then open an incognito chat and ask `What are Copperleaf's payment terms?` Write all of it in `work/memory-and-sources.md`.

**7a. Connect, don't upload.** The guide asks you to connect a workplace data source, so try it in Claude. Put the five stable concepts in a folder in your own Google Drive (or OneDrive), connect it under **Settings → Plugins** ([Finding things in the apps](../step-00-readiness-check/README.md#skills-and-connectors)), and in a second project, `Copperleaf Receivables Worker (connected)`, give it that folder instead of uploaded files. Ask the payment-terms question there. In `work/memory-and-sources.md`, say which project uploads and which connects, and when each is the better route: a connector stays current when the file changes, while an upload is a copy that can go stale (and a connector reaches only what you allow it to). On a plan without connectors, describe the setup, mark it **simulated**, and say what you could not test.

**8. One change, every copy.** Pretend Rosa changes the 7-day reminder to 10 days. Make the change as the book does: a new version of `reminder-schedule.md` (version 2, a new approval), the old one marked `deprecated` with a pointer to the new one. Then list every copy that must be refreshed: the project's knowledge, your step 10 summary, the skill from step 6, your project instructions. Refresh the project's copy and test it. Then **change it back** to version 1's rule as a version 3 (this is practice: the policy hasn't really changed), and note it all in `project-setup.md`.

**9. Draft 7 of the contract.** Paste:

```text
In step-20-knowledge-and-state/work/role-contract.md, name the five KSoR concepts in work/ksor/ as the Knowledge sources, with their owner and approver, and add a Change log line with today's date, approved by Rosa (pending): "Draft 7: KSoR, from step 20". Change nothing else.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In ChatGPT, create a project `Copperleaf Receivables Worker`, give it the same instructions, and give it the five stable concepts (by connector, as in instruction 7a, if your plan has one) ([8.4](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/) shows how). If your plan has no connectors, upload them and say so.
2. Ask the same five questions, and add the answers to `where-from-test.md`.
3. Review ChatGPT's memory (in its settings), delete or edit as in instruction 7, and ask the payment-terms question in a Temporary Chat.
4. Add what you found to `work/memory-and-sources.md` under "ChatGPT".

## Check it

- [ ] **Five concepts, one topic each,** every line checked by you against the policy, and nothing from Appendix A.
- [ ] **Only checked concepts are stable,** each with an approval and dates.
- [ ] **The project holds nothing that competes.** No archive file, no old summaries.
- [ ] **Every answer cites a concept, or abstains,** in every app you used.
- [ ] **The Lantern Room's limit** in the answer is the one in `customers.csv`. Check it yourself.
- [ ] **No rule lives in memory.** You looked, and deleted any.
- [ ] **The change reached every copy,** and was put back.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all twelve against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A project's knowledge files include last year's pricing sheet and this year's. Answers mix both. What is the best fix? *Choose one.*

- **A.** Ask Claude in the project instructions to prefer the newer sheet
- **B.** Turn on memory so Claude learns which sheet the team now uses
- **C.** Remove or deprecate the old sheet, so only the approved one is served
- **D.** Rename both sheets with their years and have a person review the answers

**2.** A staff member asks the HR worker about a benefit the handbook doesn't cover. What is the right behaviour? *Choose one.*

- **A.** Give the likeliest answer, checked against what similar employers offer
- **B.** Search the web for how other companies handle that benefit
- **C.** Answer from memory of earlier chats where the topic came up
- **D.** Abstain: say the record doesn't cover it, and name who can answer

**3.** A manager reviews what Claude has saved in memory for a client project and finds a note about a different client. What should she do? *Choose one.*

- **A.** Delete that memory, and keep project memory to this work
- **B.** Copy the note into the knowledge files, so it is kept properly
- **C.** Leave it: Claude only uses memory that seems relevant
- **D.** Turn off memory for every project in the team's account

**4.** A team installs a skill from a colleague that changes how invoices are coded. Before using it, what should they confirm? *Choose one.*

- **A.** That a person checks the result on one test invoice first
- **B.** Who wrote and approved it, and which version they approved
- **C.** That its description matches what the colleague said it does
- **D.** That Claude, asked about it, says the steps look sensible

**5.** A long chat has drifted and the model now forgets early decisions. What is the best next step? *Choose one.*

- **A.** Keep going, repeating the early decisions in each new message
- **B.** Summarise the decisions in a case file; start a fresh chat with it
- **C.** Switch to a model with a larger context window and carry on there
- **D.** Turn on memory so the model can recall the early decisions

**6.** An answer about refund rules could come from the project's files, the app's memory, or the model's training. Which is the right source for an official policy? *Choose one.*

- **A.** The approved policy file in the project's knowledge
- **B.** The app's memory, which records the team's reviewed view
- **C.** The model's training, which covers common refund law
- **D.** The most recent chat in which refunds were discussed

**7.** A project holds 'pricing-2025.pdf' and 'pricing-2026.pdf'. Answers mix the two. What is the best fix? *Choose one.*

- **A.** Rename the 2025 file to show clearly that it is the old one
- **B.** Tell Claude in the instructions to prefer the 2026 file
- **C.** Add a summary file explaining which prices changed in 2026
- **D.** Remove the superseded file, so only the current one remains

**8.** Which TWO details should each policy concept in a knowledge base carry? *Choose two.*

- **A.** The model that drafted it
- **B.** Its owner
- **C.** Its approval status and dates
- **D.** How often it has been used

**9.** A team adds a skill from a public library that changes how the worker drafts contracts. What should happen before it is used? *Choose one.*

- **A.** Have a person check its first few runs closely for a week
- **B.** A named person reads all its steps and approves it
- **C.** Check the library's star rating and download count
- **D.** Ask Claude whether the skill's steps look safe to use

**10.** A worker keeps quoting an old discount. Which brief line helps most? *Choose one.*

- **A.** "Use the latest discount information you have, and be accurate."
- **B.** "Double-check every discount against what you know before replying."
- **C.** "Answer only from discount-policy.md, cite it, else say 'not in policy'."
- **D.** "Always quote the newest discount you know, and never an expired one."

**11.** A pricing policy is updated every month in the company drive. Why connect the project to it rather than upload a copy? *Choose one.*

- **A.** Uploaded files are deleted from projects after thirty days
- **B.** A connector lets the worker edit the policy when it is wrong
- **C.** A connector reads the current version; a copy goes stale
- **D.** Connected files don't count against the project's size limit

**12.** A shared skill was copied into five projects. A fix is needed. How should it reach everyone? *Choose one.*

- **A.** Edit each of the five copies, and keep a note of which ones are done
- **B.** Tell Claude about the fix in each project's own chats
- **C.** Add the fix to each project's instructions, so it overrides the skill
- **D.** Keep one approved skill, update it once, use it everywhere

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. C.** Serve one approved version, with its version named, and deprecate or remove the old one. A request to prefer (A) and memory (B) aren't controls, and clearer names with a review of answers (D) still leave both sheets competing. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**2. D.** Abstaining is right when the record is silent. A likely answer checked against other employers (A), the web (B) or memory (C) gives an unapproved answer. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**3. A.** Review and delete memories that don't belong, and keep memory scoped to the project. Copying it (B) spreads the error, leaving it (C) risks it mixing into the work, and turning memory off everywhere (D) goes too far. *Domain 5: Configuration and Knowledge Management. Read:* [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/)

**4. B.** A skill is a set of steps the worker follows, so know who approved which version before using it. One test a person checks (A), its description (C) and Claude's view (D) aren't approval. *Domain 5: Configuration and Knowledge Management. Read:* [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/)

**5. B.** A fresh context with a written summary restores what matters. Repeating (A) keeps a crowded context, and a bigger window (C) or memory (D) doesn't turn the decisions into a record. *Domain 3: Capability, Model, and Context Selection. Read:* [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/)

**6. A.** Official policy should come from the approved record. Memory (B), even of a reviewed view, training (C) and chats (D) can be stale or unapproved. *Domain 3: Capability, Model, and Context Selection. Read:* [8.1 Five places an answer comes from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/)

**7. D.** Nothing that competes should stay in the project. Renaming (A) and a preference (B) leave the conflict, and a summary (C) adds another copy. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**8. B, C.** Owner, approval and dates make it the official record. The drafting model (A) and usage (D) don't show whether it is current. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**9. B.** A skill adds steps someone must approve. Watching runs, even with a person checking them (A), popularity (C) and Claude's view (D) skip the approval. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/)

**10. C.** Naming the source, a citation and an abstain rule gives a checkable instruction. The others (A, B, D) leave the source unstated. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**11. C.** Connect, don't upload: the connector reads the approved file as it is now, while an uploaded copy is frozen at upload. Projects don't delete uploads (A), editing the policy (B) isn't the worker's job, and size (D) isn't the reason. *Domain 5: Configuration and Knowledge Management. Read:* [8.4 Set up the project in your own app](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/both-ai-vendors/)

**12. D.** One approved source means one change reaches every user. Five copies (A) drift, telling Claude in chat (B) isn't a control, and patching instructions (C) leaves the wrong steps in place. *Domain 5: Configuration and Knowledge Management. Read:* [8.5 Skills and plugins: who approved the steps?](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/skills-and-plugins/)

</details>


## Record your defence

This step ends milestone 4, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show the project answering from the KSoR; trace one answer to its concept and the policy section; explain one decision about what stays out of the project or out of memory; and show one change you made to a concept the AI drafted.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

Do this last, after the checks and your defence. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-20: KSoR and project setup` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-20-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/ksor/` with five concepts (and the version history of `reminder-schedule.md`)
- [ ] `work/project-setup.md`, `work/where-from-test.md` and `work/memory-and-sources.md`, for Claude (ChatGPT optional)
- [ ] `work/role-contract.md` (Draft 7)
- [ ] **Checked:** every concept compared with the policy by you, and every test answer checked against its concept
- [ ] `NOTES.md`: how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] `NOTES.md`: one prompt you changed before pasting it, and why
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-20-done` and pushed

## References

- [Chapter 8: Context, Memory, Knowledge and State](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/overview/)
- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) (OpenAI)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md) and [customer list](../copperleaf/customers.csv)

---

[← Step 19: The Authority Envelope](../step-19-authority-envelope/) · [Roadmap](../README.md#roadmap) · [Step 21: Work That Runs Without You →](../step-21-recurring-work/)
