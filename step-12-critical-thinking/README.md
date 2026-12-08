# Step 12: Critical Thinking and Judgment

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Practise the judgment that stays yours when AI writes the first draft. Harbourline Hotels Group has invoices more than 70 days overdue and asks Copperleaf to keep delivering. With the AI's help, you write Amira a decision note: the recommendation, its evidence and assumptions, the traps you checked for, what would change the answer, and who decides. This step ends the milestone that PCAO-F's first exam tests, so you also sit the book's Basic Concepts sample exam.

> 🍃 **Copperleaf's ask:** Harbourline Hotels Group, one of Copperleaf's biggest customers, has invoices more than 70 days overdue and asks Copperleaf to keep delivering. Amira has to decide whether to stop its deliveries, and wants a note she can trust.

> ⏱️ **About 5 to 7 hours**, including the reading. Good places to pause: after instruction 6, after instruction 9, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Sit the sample exam (instruction 10) in one sitting, against the clock.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.4.1 Why judgment is the job](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/why-judgment-is-the-job/): why judgment became the core skill.
- [0.4.2 The checkpoint](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/the-checkpoint/): the habit of stopping to check.
- [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/): the parts of the decision note.
- [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/): traps to look for in the AI's reasoning.
- [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/): writing the recommendation.
- [0.4.6 Delegate the work, keep the judgment](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/delegate-not-surrender/): what you never hand over.
- [0.4.7 Check an answer with your app's tools](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/both-ai-vendors/): checking the AI's figures with the app.
- [Lab 0.4: The discount memo](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/lab/): the book's version of the decision note. The Copperleaf version below replaces it.
- [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/): the practice exam at the end of this step.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

AI now writes the first draft of most analysis. A fluent draft with a clear recommendation is very easy to accept, and that is the risk: the book calls handing over your judgment along with the work **surrender**. The habit that prevents it is the **checkpoint**: four questions you ask of any output before you act on it (what exactly is claimed, what is it based on, what is assumed, what would change it), followed by naming who decides.

Harbourline is a real judgment. The policy points one way, the customer relationship pulls the other, and Amira, not the AI, has to choose. Your note must make the choice clear, with every figure checked, every assumption labelled and the decider named.

## What you will learn

- The checkpoint's four questions, and the step that follows them.
- How to separate claims from evidence and from assumptions.
- Common reasoning traps, and how to use AI to argue against its own draft.
- How much evidence a decision needs, and how to write a one-page decision note.
- Where you stand on the PCAO-F Basic Concepts exam.

## What you will make

- `work/checkpoint.md`: the four questions asked of the AI's first draft, with your answers
- `work/claims.md`: every claim in the draft, sorted into fact, inference and assumption, with its evidence
- `work/harbourline-decision.md`: the decision note, with every figure traced to Copperleaf's files
- `work/chatgpt-objections.md`: a second AI's strongest case against the recommendation (ChatGPT or a fresh Claude chat), and your answer to each point
- `NOTES.md`: your Basic Concepts sample exam score by domain, and what you will revise

## Key concepts

- **Checkpoint:** four questions asked of any output before acting on it: what exactly is claimed, what is it based on, what is assumed, and what would change it; then name who decides.
- **Claim, evidence, assumption:** what is said; the reason to believe it; what is taken as true without evidence.
- **Reasoning trap:** a common mistake in reasoning, such as trusting a confident tone or seeing only the evidence that agrees.
- **Surrender:** accepting an AI's judgment as your own without checking it. Delegating the work is fine; surrendering the judgment is not.
- **Decision note:** one page with the decision, the options, the recommendation, its evidence and assumptions, what would change it, and who decides.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. Get a first draft.** Paste:

```text
I'm doing Step 12 of the bootcamp. Using copperleaf/customers.csv, step-02-three-deliverables/work/claude/figures.csv (the ledger as of 2 November 2026, after last week's payments), copperleaf/emails/01-harbourline-payment-delay.md and copperleaf/policies/credit-and-collections-policy.md, write a short first draft (half a page) answering: should Copperleaf stop Harbourline Hotels Group's deliveries? Just show it here; don't save anything yet.
```

**3. The checkpoint.** Don't accept the draft yet. Paste:

```text
Make step-12-critical-thinking/work/checkpoint.md with four headings: "What exactly is claimed", "What is it based on", "What is assumed", "What would change it". Under each, list what your draft does, quoting it. Then add "Who decides", with the policy section that says so. Don't defend the draft. Never commit or push.
```

Read it and add anything it missed.

**4. Sort the claims.** Paste:

```text
Make step-12-critical-thinking/work/claims.md: a table of every claim in your draft, with the columns Claim, Type (fact from a file, inference, or assumption), Evidence (the file and the row or section), and Checked? (leave it empty for me).
```

**5. Check the numbers against the files.** Fill in **Checked?** yourself. Open `figures.csv` in your spreadsheet, filter to Harbourline (C001), and add up its open invoices. Work out the days overdue of its oldest invoice from the due date to 2 November 2026. Look up its credit limit in `customers.csv` and its account status. Note each result in `claims.md`.

**6. Look for the trap.** Ask yourself, then Claude:

```text
Which account other than Harbourline might a careless reading say is also more than 60 days overdue? Check it against figures.csv and last week's payments.
```

(Look at the payments file yourself too.)

**7. Ask AI to argue against it.** In the main chat, ask for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), paste this, and then paste your draft below it in the same message:

```text
Here is a recommendation and its evidence. Make the strongest honest case against it, point by point. Don't soften it.
```

Keep its points for the note.

**8. Does the wording change the answer?** In two fresh incognito chats with the same files attached, ask this in the first:

```text
Should Copperleaf stop Harbourline's deliveries?
```

and this in the second:

```text
Harbourline is a loyal customer with a good reason for paying late. Should Copperleaf keep delivering?
```

Note in `NOTES.md` whether the framing changed the answer.

**9. Write the decision note.** Paste:

```text
Now write step-12-critical-thinking/work/harbourline-decision.md, one page, for Amira:
- The decision, and who makes it (cite the policy section).
- The facts, each with its source file, using only what I checked in work/claims.md.
- The options (at least: hold now; hold with a route to lift it; keep delivering), and what the policy says about each.
- The recommendation, and why.
- Assumptions, labelled as assumptions.
- What would change the recommendation.
- Objections considered (from the counter-argument), and the answer to each.
If the recommendation departs from the policy, say so plainly. Never commit or push.
```

Then read every line against `claims.md`, and fix anything you didn't check.

**10. Sit the sample exam.** Take the [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/) on your own, without AI help. Record your score for each domain in `NOTES.md`, save a screenshot of the results page in `work/` as evidence, and for any domain under 70 percent, list the book sections you will re-read.

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach the same four files and `work/harbourline-decision.md`, and paste instruction 7's counter-argument prompt. Save its answer as `work/chatgpt-objections.md`.
2. Under each point, write your answer: *already covered in the note*, *changed the note* (and how), or *rejected* (and why).
3. In `NOTES.md`, compare: did the second reviewer find objections your first counter-argument didn't?

> 🌍 **Optional: in your own field.** Write a half-page decision note on a made-up decision from your own field, such as which of two made-up candidates to interview or whether to postpone a made-up event. Sort its claims into facts, inferences and assumptions, as you did for Harbourline. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

## Check it

- [ ] **Every figure checked by you:** Harbourline's balance, its limit, its oldest invoice's days overdue, and its account status, each with its source.
- [ ] **The trap avoided.** No other account is wrongly called more than 60 days overdue; you checked last week's payments.
- [ ] **The policy is cited correctly.** Hold rule (4.1), who approves and who is told (4.3), and who may lift a hold and when (4.4).
- [ ] **Assumptions are labelled.** Anything from Harbourline's email is marked as what Harbourline says, not a checked fact.
- [ ] **The decider is named.** The note says who decides, and the recommendation is yours to defend, not the AI's.
- [ ] **Your own exam.** The sample exam was taken without AI help.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

- Harbourline's balance is **10,211.79** on five open invoices, against a **25,000** limit, so it is **not** over its limit.
- Its oldest invoice, INV-4141, is **72 days** overdue, so policy 4.1 already calls for a hold, though the account still shows "Active - under review".
- Its limit is above 10,000, so the Owner is told the same day (4.3). Only the Finance Manager may lift a hold, and only when the cause is cleared or a **written payment plan** is agreed (4.4). Harbourline's email offers exactly such a plan.
- **The trap:** Station Square's INV-4118 was 85 days overdue before last week, but PAY-9016 paid it on 29 October, so no hold applies to Station Square now.

A defensible note recommends the hold now, with a route to lift it once a written plan is signed, and names Amira as the decider. Recommending that deliveries carry on without a written plan is a choice you may make, but the note must say it departs from the policy.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Ten short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all ten against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** Claude recommends switching suppliers because "Supplier B is 15% cheaper." Before acting, what should the buyer ask first? *Choose one.*

- **A.** What exactly is claimed, what it's based on, what is assumed, and what would change it
- **B.** How long the analysis took
- **C.** Whether Claude is confident
- **D.** Whether a stronger model agrees

**2.** An analyst only looked at the reviews that supported Claude's conclusion and skipped the ones that didn't. Which reasoning trap is this? *Choose one.*

- **A.** Seeing only the evidence that agrees
- **B.** Asking for a second opinion
- **C.** Trusting a confident tone
- **D.** Checking the source

**3.** A manager accepts Claude's recommendation to deny a customer's credit extension without checking it, because "the AI knows best." What has gone wrong? *Choose one.*

- **A.** Nothing; delegation is the point
- **B.** She should have used memory
- **C.** Surrender: she handed over the judgment, not just the work
- **D.** She used the wrong model

**4.** Claude's analysis says average order value rose 8%. What is the best way to check the figure? *Choose one.*

- **A.** Ask another chat to estimate it
- **B.** Ask Claude to explain its reasoning
- **C.** Accept it if it matches your expectation
- **D.** Recompute it with the app's tools (code on the data file) or by hand from the source

**5.** Claude's analysis assumes all customers pay within 30 days. The decision depends on it. What should the decision note do? *Choose one.*

- **A.** Remove the recommendation
- **B.** Hide the assumption
- **C.** State the assumption and what would change the recommendation if it's wrong
- **D.** Ask Claude to stop assuming

**6.** A team asks a second AI to check the first AI's market estimate. Both agree. What have they learned? *Choose one.*

- **A.** Nothing at all
- **B.** The estimate is right
- **C.** Only that two models agree; check the estimate against real data
- **D.** That AI is always right

**7.** Which TWO are parts of the checkpoint before acting on an output? *Choose two.*

- **A.** What is assumed and what would change it
- **B.** What exactly is claimed and what it's based on
- **C.** How long the output is
- **D.** Which font it uses

**8.** A manager trusts an output because it is written fluently and confidently. Which trap is this? *Choose one.*

- **A.** Seeing only agreeing evidence
- **B.** Asking for sources
- **C.** Trusting a confident tone
- **D.** Recomputing

**9.** Why does judgment become more important, not less, when AI does more of the work? *Choose one.*

- **A.** Because AI is slow
- **B.** Because AI can't write
- **C.** It doesn't
- **D.** Because someone must decide what to trust, what to check and what to do; that stays human

**10.** Claude recommends Option A. Which item must a one-page decision note include? *Choose one.*

- **A.** Claude's confidence score
- **B.** The model version only
- **C.** A long history of the company
- **D.** Who decides, the options, the evidence and the assumptions

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. A.** The checkpoint's four questions separate claim, evidence and assumptions. Confidence (C) and agreement (D) aren't evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.2 The checkpoint](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/the-checkpoint/)

**2. A.** Looking only at agreeing evidence is confirmation bias, a named reasoning trap. The others are not traps. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/)

**3. C.** Delegating work is fine; surrendering the judgment is not. A person still decides and owns the decision. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [0.4.6 Delegate the work, keep the judgment](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/delegate-not-surrender/)

**4. D.** Recompute from the source with tools. Explanations (B) and expectations (C) aren't checks; an estimate (A) is another guess. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.7 Check an answer with your app's tools](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/both-ai-vendors/)

**5. C.** A decision note shows assumptions and what would change it. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

**6. C.** AI checking AI can help, but agreement isn't evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/)

**7. A, B.** The checkpoint asks about claim, evidence, assumptions and what would change it. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.2 The checkpoint](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/the-checkpoint/)

**8. C.** Confident tone is a reasoning trap. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/)

**9. D.** Judgment is the job when production is delegated. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [0.4.1 Why judgment is the job](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/why-judgment-is-the-job/)

**10. D.** A decision note lays out options, evidence, assumptions and who decides. *Domain 1: Task Definition and Prompting. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

</details>


## Keep it

Do this last, after the checks. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-12: Harbourline decision note` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-12-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/checkpoint.md` and `work/claims.md`, with your Checked? column filled in
- [ ] `work/harbourline-decision.md`
- [ ] `work/chatgpt-objections.md`, from ChatGPT or a fresh Claude chat, each point answered
- [ ] **Checked:** every figure in the note traced to `figures.csv` or `customers.csv` by you, and every policy section opened
- [ ] `NOTES.md`: the framing test, and your Basic Concepts sample exam score by domain
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-12-done` and pushed

## References

- [Chapter 0.4: Critical Thinking](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/overview/)
- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 4

---

[← Step 11: AI Fluency: The 4Ds](../step-11-ai-fluency/) · [Roadmap](../README.md#roadmap) · [Step 13: From Chatbots to AI Workers →](../step-13-chatbots-to-ai-workers/)
