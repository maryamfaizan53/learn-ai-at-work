# Step 08: The Big Picture: From Chatbot to AI Worker

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Step back and see where the work you did in steps 1 to 7 fits in the bigger change the book describes. You redo one piece of Copperleaf's Monday work three ways, the way the Preface shows Maria's invoices: as a chatbot question, as a delegated task, and as a standing responsibility with rules. Then you write Amira a one-page briefing: where Copperleaf stands on the ladder of interaction and the five horizons, what the next rung would ask of it, and which claims about AI products are dated, as the Preface insists. You finish by choosing your own route through the book, the four exams and the ways to earn.

> 🍃 **Copperleaf's ask:** Amira keeps hearing that AI will change how companies like Copperleaf work. Before she spends more money on it, she wants a plain one-page answer: what is changing, where Copperleaf is today, and what comes next.

> ⏱️ **About 3 to 4 hours**, including the reading. Good places to pause: after instruction 2, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [The Five Horizons: From Agent to Autonomous Economy](https://agentfactory.panaversity.org/five-horizons/): the five steps in the change, and where you stand now.
- [Preface, "The same box, a different machine behind it"](https://agentfactory.panaversity.org/preface/#the-same-box-a-different-machine-behind-it): Maria's invoices done three ways: the pattern you repeat for Copperleaf.
- [Preface, "The ladder of interaction"](https://agentfactory.panaversity.org/preface/#the-ladder-of-interaction): query, message, task, role: the rungs you place Copperleaf on.
- [Preface, "The thesis and five lines"](https://agentfactory.panaversity.org/preface/#the-thesis-and-five-lines): the book's one argument, which your briefing answers for Copperleaf.
- [Preface, "Why certification, governance and earning belong on one path"](https://agentfactory.panaversity.org/preface/#why-certification-governance-and-earning-belong-on-one-path): why this bootcamp joins all three.
- [How to Use This Book](https://agentfactory.panaversity.org/how-to-use-this-book/): choosing your route, and how the labs and Zia Tutor AI help.
- [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/): where PCAO-F sits, and what you build toward.
- [The FDE 2027 Master Plan, "The four-stage FDE certification pathway"](https://agentfactory.panaversity.org/fde-2027-master-plan/#the-four-stage-fde-certification-pathway): Panaversity's four exams in order: this bootcamp prepares you for the first two, PCAO-F Basic and PCAO-F Full.
- [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/): the four ways to earn from these skills, and what each route needs first.

## Why this step matters

You have just done seven steps of real work. This step asks what it adds up to. The book's argument, in its Preface, is that the same text box now leads to very different machines: one that answers a question, one that does a task you hand it, and one that holds a role with rules, week after week. Each rung up does more of the work, and each needs more control. Knowing which rung a job is on tells you how much briefing, limiting and checking it needs.

Owners like Amira hear big promises about AI. Your job is to give a plain, honest answer: what is really changing, where Copperleaf is today, what the next rung would ask of it, and which claims will be out of date by next year. The book dates every claim about a product, because products change monthly; your briefing does the same.

## What you will learn

- The ladder of interaction, and how to place a piece of work on it.
- The five horizons, and where this bootcamp, and Copperleaf, stand on them.
- How to tell a lasting idea from a dated product claim, and how to date a claim.
- The book's routes, the four exams and the four ways to earn, so you can choose your own path.

## What you will make

- `work/three-ways.md`: one piece of Copperleaf's Monday work done as a chatbot question, a delegated task and a standing responsibility, with what your job becomes each time
- `work/briefing-for-amira.md`: a one-page briefing on the ladder and the five horizons for Copperleaf, with every claim about an AI product dated and sourced
- `work/chatgpt-briefing-review.md`: the second opinion on the briefing (from ChatGPT or a fresh Claude chat)
- `NOTES.md`: your chosen route through the book, the four exams and one way to earn from these skills

## Key concepts

- **Ladder of interaction:** the rungs from a single answer (query), through a message and a task, to a role held over time; each rung up needs more control.
- **The five horizons:** the book's five stages of change, from a single agent to an autonomous economy.
- **Standing responsibility:** work held as a role, started by its triggers, not by someone asking each time.
- **Dated claim:** a statement about a product's features, prices or limits, written with the date it was true and its source.
- **Route:** the path you choose through the book and the certifications, matched to the work you want to do.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. One job, three ways.** Choose one piece of Copperleaf's Monday work you already know, such as "find the payments that need a person". Do it three ways, saving what each gives you:

- **As a chatbot question,** in an ordinary chat (outside your project, see [Finding things in the apps](../step-00-readiness-check/README.md#an-ordinary-chat-outside-the-project)) with no files attached: `What should a finance team do with a customer payment that has no invoice reference?`
- **As a delegated task,** in your project thread:

  ```text
  Using copperleaf/payments-week-44.csv, copperleaf/invoices.csv and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me.
  ```
- **As a standing responsibility,** describe (don't set up) how it would work as a role: paste

```text
Describe, in under 200 words, how "find the payments that need a person" would work as a standing responsibility of an AI worker at Copperleaf: what would start it each week, what it would read, what it may and may not do, who checks it and who it answers to. Don't set anything up.
```

**3. Write the three ways down.** Paste:

```text
Write step-08-the-big-picture/work/three-ways.md: a table with three rows (chatbot question, delegated task, standing responsibility) and the columns: what I typed, what came back, which rung of the ladder of interaction it is (from the book's Preface), and what my job became (asking, checking, or setting limits and reviewing). Base it on what we did in this thread. Never commit or push.
```

Correct anything that isn't what happened.

**4. Draft the briefing for Amira.** Paste:

```text
Draft step-08-the-big-picture/work/briefing-for-amira.md, one page for Copperleaf's owner, in plain words. Sections: "What is changing" (the ladder of interaction and the five horizons, as the book's Preface and Five Horizons pages describe them; quote no more than one short line); "Where Copperleaf is today" (based on what we did in steps 1 to 7 of this bootcamp: which rungs the work is on now); "What the next rung would ask of Copperleaf" (the briefing, limits, checking and an accountable person it would need); and "Claims with a date" (every statement about a specific product's features, price or availability, each with the date and source, or removed). Keep it to one page. Never commit or push.
```

**5. Date every product claim.** Read the draft. For each claim about a product, open the source it gives and check the claim is there and the date is right. Where it has no source, either find one in the book (for example, [Which plan has what](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/set-up-the-apps/#which-plan-has-what)) or remove the claim. Ask Claude to make only those changes.

**6. Choose your route.** Read How to Use This Book, the Certification and Portfolio Roadmaps, the FDE 2027 Master Plan and From Skills to Income. Then paste:

```text
Ask me five short questions, one at a time, to help me choose my route through The AI Agent Factory: my job, the time I have, whether I want to build or manage, which exam I'm aiming for, and how I'd like to earn. Then suggest a route using only the book's own routes and the four ways to earn, and say which pages you based it on.
```

Write your chosen route in `NOTES.md`, in your own words: the book route, the exams you plan to take and when, and one way to earn you want to try.

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

1. Optional, in ChatGPT only: ask instruction 2's chatbot question there too, and add its answer to `three-ways.md`.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `work/briefing-for-amira.md` and paste:

```text
Review this one-page briefing for a company owner. Mark every claim about an AI product that has no date or source, every sentence a non-technical owner wouldn't understand, and anything that promises more than the evidence shows. Don't rewrite it.
```

3. Save the answer as `work/chatgpt-briefing-review.md`, mark each point *accepted* or *rejected*, and make the accepted changes in Claude.

## Check it

- [ ] **The rungs are the book's.** Each rung in `three-ways.md` matches the Preface's ladder of interaction; check each one against the page.
- [ ] **"Where Copperleaf is today" is true.** Everything it says Copperleaf does now is something you did in steps 1 to 7.
- [ ] **Every product claim is dated and sourced,** and you opened each source.
- [ ] **One page, plain words.** Amira could read it in five minutes without asking what a word means.
- [ ] **Your route is yours.** `NOTES.md` explains it in your own words, not the AI's.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all twelve against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A manager says, "Our AI answers questions when asked, but we want it to own the weekly overdue-accounts review without anyone asking." Where is that on the ladder of interaction? *Choose one.*

- **A.** A role, held over time and started by its triggers
- **B.** A task: the review is one job with a clear end
- **C.** A query, asked each week by whoever needs the list
- **D.** A message, sent by a person to start each review

**2.** A colleague's slide says, "Claude's Team plan costs X per seat and includes feature Y." What should the slide also show? *Choose one.*

- **A.** The vendor's name and logo, so readers know which product is meant
- **B.** A note that the figures were verified by asking Claude to check them
- **C.** The date the claim was true and its source, since prices change
- **D.** A footnote saying the price is typical across AI vendors' plans

**3.** A small accounting firm wants to start with AI. Which first move best fits the book's advice to begin where control is easiest? *Choose one.*

- **A.** Wait until AI makes no mistakes, then hand it whole standing roles
- **B.** Give a worker authority to pay small supplier bills from day one
- **C.** A night-time standing role, with a person checking its work each week
- **D.** Start with whole jobs a person checks, before roles with authority

**4.** An operations lead explains why certification, governance and earning are taught together. Which statement fits the book's argument? *Choose one.*

- **A.** Clients pay for work they trust; governance earns it, certification shows skill
- **B.** Earning should come first, and governance can be added once clients pay
- **C.** Certification alone shows you can be trusted with real client work
- **D.** Governance slows earning, so it is taught last, after certification

**5.** An operations lead wants to use AI for tasks today and for a standing role next year. What should she add as she moves up? *Choose one.*

- **A.** Fewer checks: the role will have proven itself on tasks
- **B.** The same checks and approvals, reviewed by the same named owner
- **C.** More control: clearer limits, more checks and named approvals
- **D.** A more capable model, which can be trusted with more alone

**6.** A colleague says, "This AI feature costs nothing and has no limits." What should a careful writer do before repeating it? *Choose one.*

- **A.** Repeat it once a colleague has checked it against their own use
- **B.** Check the vendor's current page; write it with its date and source
- **C.** Ask Claude whether the feature is free, and quote its answer
- **D.** Drop "no limits" but keep "costs nothing", the likelier half

**7.** A manager uses the same request three ways: a chat answer, a task, and a role. What changes as the same request moves up the ladder? *Choose one.*

- **A.** Who starts it, how long it runs and how much control it needs
- **B.** Only the model used: the words of the request stay the same
- **C.** Only the price: longer-running work costs more to run
- **D.** Nothing that matters: the same text box is used each time

**8.** A learner wants to choose a route through the book and certifications. What should guide the choice? *Choose one.*

- **A.** The shortest route, so they can start earning as soon as possible
- **B.** The route most of their friends and classmates have chosen
- **C.** The work they want to do, matched to the right certification
- **D.** The cheapest exam first, then whichever comes next in the list

**9.** Which TWO are ways the book says these skills can become income? *Choose two.*

- **A.** Waiting for AI prices to fall before taking paid work
- **B.** Doing AI-enabled work for clients
- **C.** Building and selling AI Worker services
- **D.** Collecting certificates and listing them, without client work

**10.** Where does PCAO-F sit relative to CCAO-F in Panaversity's path? *Choose one.*

- **A.** PCAO-F replaces CCAO-F, so learners need to take only one of them
- **B.** PCAO-F is Panaversity's certification on the same foundations
- **C.** They test unrelated skills, so learners prepare for each separately
- **D.** CCAO-F must come first, and PCAO-F is an advanced follow-on to it

**11.** The book's ladder says chatbots are prompted and agents are delegated tasks. How does it describe AI Workers and AI Workforces? *Choose one.*

- **A.** AI Workers are trained, and AI Workforces are deployed
- **B.** AI Workers are prompted, and AI Workforces are scheduled
- **C.** AI Workers are managed, and AI Workforces are composed
- **D.** AI Workers are supervised, and AI Workforces are automated

**12.** Why does the book start with one AI Worker rather than a whole AI workforce? *Choose one.*

- **A.** Managing one worker well is the foundation for coordinating a workforce
- **B.** No product can run more than one AI Worker at a time for a company
- **C.** One worker is always cheaper to run than several working on the same job
- **D.** The vendors sell AI Workers only one at a time, under a single licence

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. A.** Owning ongoing work that its triggers start is a role, the top rung, and it needs the most control. A query, a message and a task are each started by a person. *Domain 4: Workflow Design and Integration. Read:* [Preface, "The ladder of interaction"](https://agentfactory.panaversity.org/preface/#the-ladder-of-interaction)

**2. C.** Product features and prices change, so a claim needs a date and a source. A logo (A), the AI checking itself (B) or a general footnote (D) doesn't make the claim checkable. *Domain 2: Output Evaluation and Quality Control. Read:* [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/)

**3. D.** Move up the ladder as control grows: checked jobs before standing roles with authority. Waiting (A) gives up value, and payments (B) or a standing role first (C) skip the rungs where control is easiest. *Domain 4: Workflow Design and Integration. Read:* [Preface, "The ladder of interaction"](https://agentfactory.panaversity.org/preface/#the-ladder-of-interaction)

**4. A.** The book joins them because trusted, governed work is what clients pay for, and certification is evidence of the skill. B and D put governance after earning, and C treats a certificate as enough. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Preface, "Why certification, governance and earning belong on one path"](https://agentfactory.panaversity.org/preface/#why-certification-governance-and-earning-belong-on-one-path)

**5. C.** Each rung up needs more control, not less (A) or the same checks and approvals as before (B). A stronger model (D) doesn't replace limits and approvals. *Domain 4: Workflow Design and Integration. Read:* [Preface, "The ladder of interaction"](https://agentfactory.panaversity.org/preface/#the-ladder-of-interaction)

**6. B.** Dated, sourced claims stay checkable. A colleague's own use (A), the AI's word (C) or a guess about which half is true (D) isn't a source. *Domain 2: Output Evaluation and Quality Control. Read:* [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/)

**7. A.** The same text box can lead to different machines with different needs. The model (B) and the price (C) are details, and the box (D) hides the difference. *Domain 4: Workflow Design and Integration. Read:* [Preface, "The same box, a different machine behind it"](https://agentfactory.panaversity.org/preface/#the-same-box-a-different-machine-behind-it)

**8. C.** Match the route to the work you want. Speed (A), friends (B) or price (D) doesn't pick the right skills. *Domain 4: Workflow Design and Integration. Read:* [How to Use This Book](https://agentfactory.panaversity.org/how-to-use-this-book/)

**9. B, C.** Client work and selling services are the book's earning routes. Waiting (A) and certificates without work (D) earn nothing on their own. *Domain 4: Workflow Design and Integration. Read:* [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/)

**10. B.** They test the same kind of foundation skills, so preparing for PCAO-F covers what CCAO-F tests. It doesn't replace it (A), they aren't unrelated (C), and it isn't a follow-on (D). *Domain 4: Workflow Design and Integration. Read:* [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/)

**11. C.** Chatbots are prompted, agents are delegated tasks, AI Workers are managed and AI Workforces are composed. Training (A), prompting (B) and automation (D) describe other things, not how each rung is run. *Domain 4: Workflow Design and Integration. Read:* [The Five Horizons: From Agent to Autonomous Economy](https://agentfactory.panaversity.org/five-horizons/)

**12. A.** Coordinating many workers builds on managing one well, so the book starts there. The other options are claims about products and prices that the book doesn't make. *Domain 4: Workflow Design and Integration. Read:* [The Five Horizons: From Agent to Autonomous Economy](https://agentfactory.panaversity.org/five-horizons/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-08: the big picture` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-08-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/three-ways.md` and `work/briefing-for-amira.md`
- [ ] `work/chatgpt-briefing-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted or rejected
- [ ] **Checked:** every product claim in the briefing opened at its source and dated, and every rung checked against the Preface
- [ ] `NOTES.md`: your route through the book, the exams you plan to take, and one way to earn
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-08-done` and pushed

## References

- [Preface](https://agentfactory.panaversity.org/preface/) and [The Five Horizons](https://agentfactory.panaversity.org/five-horizons/)
- [How to Use This Book](https://agentfactory.panaversity.org/how-to-use-this-book/), [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/), [The FDE 2027 Master Plan](https://agentfactory.panaversity.org/fde-2027-master-plan/) and [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/)

---

[← Step 07: One Setup for the Month-End](../step-07-month-end-setup/) · [Roadmap](../README.md#roadmap) · [Step 09: What AI Actually Is →](../step-09-what-ai-actually-is/)
