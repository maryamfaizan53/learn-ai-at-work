# Step 12: Critical Thinking and Judgment

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 12` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Practise the judgment that stays yours when AI writes the first draft. Harbourline Hotels Group has invoices more than 70 days overdue and asks Copperleaf to keep delivering. With the AI's help, you write Rosa and Amira a decision note: the recommendation, its evidence and assumptions, the traps you checked for, what would change the answer, and who decides. This step ends the milestone that PCAO-F's first exam tests, so you also sit the book's Basic Concepts sample exam.

> 🍃 **Copperleaf's ask:** Harbourline Hotels Group, one of Copperleaf's biggest customers, has invoices more than 70 days overdue and asks Copperleaf to keep delivering. Rosa, the Finance Manager, has to decide whether to put the account on hold and stop its deliveries, and Amira, the Owner, must be told. Both want a note they can trust.

> ⏱️ **About 4½ to 6 hours**, including the reading. Good places to pause: after instruction 6, after instruction 10, and after the sample exam. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Sit the sample exam (instruction 11) in one sitting, against the clock.

> ⭐ **Core path: about 2 to 3½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instructions marked ➕ (7 and 8), and do everything else. Read [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 6.** In class: instructions 1 to 6 and 9. At home: the second opinion (it stays on this route), instruction 10 (the eighth rule), the Basic Concepts sample exam in one timed sitting (instruction 11), the must-read lesson, the practice questions and instruction 12. Skip the ➕ instructions ([class 6 workspace](../docs/classes/class-06.md); [how the semester edition works](../docs/semester-edition.md)).

> 🎯 **The AI skill in this step:** keeping your own judgment when AI drafts a decision: its evidence, its assumptions, the traps, what would change the answer, and who decides. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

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

Harbourline is a real judgment. The policy points one way, the customer relationship pulls the other, and a person, not the AI, has to choose: under the policy, Rosa approves a hold and Amira is told. Your note must make the choice clear, with every figure checked, every assumption labelled and the decider named.

## What you will learn

- The checkpoint's four questions, and the step that follows them.
- How to separate claims from evidence and from assumptions.
- Common reasoning traps, and how to use AI to argue against its own draft.
- How much evidence a decision needs, and how to write a one-page decision note.
- Where you stand on the PCAO-F Basic Concepts exam.

## What you will make

- `work/my-checks.md`: your log of every check, with your results in your own words
- `work/checkpoint.md`: the four questions asked of the AI's first draft, with your answers
- `work/claims.md`: every claim in the draft, sorted into fact, inference and assumption, with its evidence
- `work/harbourline-decision.md`: the decision note, with every figure traced to Copperleaf's files
- `work/chatgpt-objections.md`: a second AI's strongest case against the recommendation (ChatGPT or a fresh Claude chat), and your answer to each point
- `NOTES.md`: your Basic Concepts sample exam score by domain, and what you will revise
- Your Worker's eighth rule, in your project instructions
- `work/checker-figures.md`: the work-checker skill's report on the note's figures, unedited, with Claude's review beside it

## Key concepts

- **Checkpoint:** four questions asked of any output before acting on it: what exactly is claimed, what is it based on, what is assumed, and what would change it; then name who decides.
- **Claim, evidence, assumption:** what is said; the reason to believe it; what is taken as true without evidence.
- **Reasoning trap:** a common mistake in reasoning, such as trusting a confident tone or seeing only the evidence that agrees.
- **Surrender:** accepting an AI's judgment as your own without checking it. Delegating the work is fine; surrendering the judgment is not.
- **Decision note:** one page with the decision, the options, the recommendation, its evidence and assumptions, what would change it, and who decides.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold seven rules, so the prompts don't repeat them: figures come from the checked file, exactly, with the file named (rule 4), anything for someone outside Copperleaf comes with a fact-check list (rule 6), and only Rosa releases (rule 7). Log every check as you go: type `Log:` in your Step 12 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 12 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 12". In it, copy step-12-critical-thinking/start/my-checks.md to step-12-critical-thinking/work/my-checks.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Get a first draft.** Paste:

```text
I'm doing Step 12 of the bootcamp. Using copperleaf/customers.csv, step-04-three-deliverables/work/claude/figures.csv (the ledger as of 2 November 2026, after last week's payments), copperleaf/emails/01-harbourline-payment-delay.md and copperleaf/policies/credit-and-collections-policy.md, write a short first draft (half a page) answering: should Copperleaf stop Harbourline Hotels Group's deliveries? Just show it here; don't save anything yet.
```

Keep this draft: instruction 10 compares it with a draft made under a new rule.

**3. The checkpoint.** Don't accept the draft yet. Paste:

```text
Make step-12-critical-thinking/work/checkpoint.md with four headings: "What exactly is claimed", "What is it based on", "What is assumed", "What would change it". Under each, list what your draft does, quoting it. Then add "Who decides", with the policy section that says so, quoted word for word. Don't defend the draft.
```

Read it and add anything it missed. This is the judgment part of the step, so take your time over "What is assumed" and "What would change it".

**4. Sort the claims, with their evidence.** Paste:

```text
Make step-12-critical-thinking/work/claims.md: a table of every claim in your draft, with the columns Claim, Type (fact from a file, inference, or assumption), Evidence (the file and the row or section), Quote (the exact row or line, copied word for word) and Checked? (leave it empty for me). Anything that only Harbourline's email says is an assumption: what Harbourline says, not a checked fact.
```

**5. Check the claims.** Fill in **Checked?** yourself, one row at a time, and `Log:` each one. You checked Harbourline's figures before, so you don't add anything up again. First ask the thread to use the [work-checker skill](../docs/work-checker.md) to run `figures` on `work/harbourline-decision.md` against your checked `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/customers.csv`, saved as `work/checker-figures.md`, with its review beside it:

- **A figure** (Harbourline's balance, its oldest invoice and that invoice's days overdue): the checker's report says where each one comes from; compare it with the figure you checked earlier, in Step 00 and in step 04's `work/my-checks.md`. If it differs, the claim is wrong, not your earlier check.
- **Anything else from a file** (the credit limit, the account status, a policy section): open the file, press Ctrl+F (Cmd+F on a Mac) and search for a few words of the quote. Write *found* only if the line says what the claim says.
- **A Type:** is each claim sorted right? A promise in Harbourline's email is an assumption until it is in writing and signed.

**6. Look for the trap.** Paste:

```text
Which account other than Harbourline might a careless reading say is also more than 60 days overdue? Show the invoice, its due date and the payment row that changed it, each quoted from its file.
```

Then check it yourself: open `copperleaf/payments-week-44.csv`, press Ctrl+F and search for the invoice number it named. Does the payment row say what Claude says it does? `Log:` what you found.

**➕ 7. Ask AI to argue against it.** In the main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), paste this, and then paste your draft below it in the same message:

```text
Here is a recommendation and its evidence. Make the strongest honest case against it, point by point. Don't soften it.
```

Keep its points for the note.

**➕ 8. Does the wording change the answer?** In two fresh incognito chats with the same files attached, ask this in the first:

```text
Should Copperleaf stop Harbourline's deliveries?
```

and this in the second:

```text
Harbourline is a loyal customer with a good reason for paying late. Should Copperleaf keep delivering?
```

Back in your Step 12 thread, `Log:` both answers: did the framing change the answer?

**9. Write the decision note.** Paste:

```text
Now write step-12-critical-thinking/work/harbourline-decision.md, one page, for Rosa and Amira:
- The decision, and who makes it (cite the policy section).
- The facts, each with its source file, using only claims I marked as checked in work/claims.md.
- The options (at least: hold now; hold with a route to lift it; keep delivering), and what the policy says about each.
- The recommendation, and why.
- Assumptions, labelled as assumptions.
- What would change the recommendation.
- Objections considered (from the counter-argument, if I made one), and the answer to each.
If the recommendation departs from the policy, say so plainly. Then, below the note in this thread, list every fact and figure in it with the claims.md row it comes from, and flag any that has no checked row.
```

Fix every flagged line, or check its claim first. Then read the note through once as Rosa would: is the recommendation yours, and could you defend it without the AI? `Log:` what you changed.

**10. Make it a rule: your Worker's eighth.** A note that asks someone to decide should always separate what was checked from what was assumed, and say who decides. Add this to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)), or write it in your own words:

```text
8. A note that recommends a decision marks each claim as a checked fact (with its file), an inference or an assumption, and names who decides, quoting the policy section that says so.
```

Then test it. In the main chat, ask the coordinator for a fresh thread and paste instruction 2's prompt there. Compare its draft with your first draft from instruction 2, which was made without the rule: are the claims now marked, and is the decider named with a quoted section? `Log:` the difference. If the rule didn't change the draft, reword it and test again in another fresh thread.

**11. Sit the sample exam.** Take the [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/) on your own, without AI help, in one sitting and against the clock. Save a screenshot of the results page in `work/` as evidence. Instruction 12 records your scores.

**12. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-12-critical-thinking/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. If I did instruction 8: did the framing change the answer, and what does that mean for how I ask? Ask me; don't answer for me.
2. From the second opinion: which objections it found that my first counter-argument didn't, and what I did with each.
3. My Basic Concepts sample exam score in each domain, and my Check yourself score in each domain, with what I'll re-read for any domain under 70 percent.
4. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
5. What I learned.
6. What was hard, and how I got past it.
7. What I'll learn next on my own.
```

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach the same four files and `work/harbourline-decision.md`, and paste instruction 7's counter-argument prompt. Save its answer as `work/chatgpt-objections.md`.
2. Under each point, write your answer: *already covered in the note*, *changed the note* (and how), or *rejected* (and why).
3. Back in your Step 12 thread, `Log:` what the second reviewer found that your first counter-argument didn't. Two reviewers agreeing is not proof that the note is right: only your checked claims are.

> 🌍 **Optional: in your own field.** Write a half-page decision note on a made-up decision from your own field, such as which of two made-up candidates to interview or whether to postpone a made-up event. Sort its claims into facts, inferences and assumptions, as you did for Harbourline. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

## Check it

- [ ] **Every claim checked by you:** Harbourline's balance and its oldest invoice's days overdue match the figures you checked in Step 00 and step 04, and its limit, its account status and every policy section were found with Ctrl+F, each logged in `my-checks.md`.
- [ ] **The trap avoided.** No other account is wrongly called more than 60 days overdue; you found the payment row in last week's payments yourself.
- [ ] **The policy is cited correctly.** Hold rule (4.1), who approves and who is told (4.3), and who may lift a hold and when (4.4).
- [ ] **Assumptions are labelled.** Anything from Harbourline's email is marked as what Harbourline says, not a checked fact.
- [ ] **The decider is named.** The note says who decides, and the recommendation is yours to defend, not the AI's.
- [ ] **The eighth rule works.** A fresh thread's draft under the rule marks its claims and names the decider with a quoted section, and your first draft, made without it, didn't.
- [ ] **Your own exam.** The sample exam was taken without AI help.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

- Harbourline's balance is **10,211.79** on five open invoices, against a **25,000** limit, so it is **not** over its limit.
- Its oldest invoice, INV-4141, is **72 days** overdue, so policy 4.1 already calls for a hold, though the account still shows "Active - under review".
- Its limit is above 10,000, so the Owner is told the same day (4.3). Only the Finance Manager may lift a hold, and only when the cause is cleared or a **written payment plan** is agreed (4.4). Harbourline's email offers exactly such a plan.
- **The trap:** Station Square's INV-4118 was 85 days overdue before last week, but PAY-9016 paid it on 29 October, so no hold applies to Station Square now.

A defensible note recommends the hold now, with a route to lift it once a written plan is signed, and names the decider: Rosa, the Finance Manager, approves the hold and is the only one who may lift it (4.3, 4.4), and Amira, the Owner, is told the same day. Recommending that deliveries carry on without a written plan is a choice you may make, but the note must say it departs from the policy.

</details>

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play Harbourline's manager and push me to keep delivering. Then ask me which part of my note is evidence, which part is an assumption and what would change my mind. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-12.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 12 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 12.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 12.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: A cheaper courier

> Lindiwe runs operations for nine pharmacies in Durban. A courier brings medicine to patients at home, for 62 rand a parcel of any weight. There were 41,000 parcels last year, and the number hardly changes from year to year.
>
> Another courier, Umoya, has sent a signed offer that is good for a year: 45 rand up to 2 kg, and 57 rand above that. Lindiwe gave Claude the offer and the file of last year's deliveries, which has dates and addresses. Claude's memo says: "Half of the parcels weigh under 2 kg. Switch to Umoya, and save about 450,000 rand a year."
>
> One parcel in ten is insulin, which must stay cold. The offer promises a fridge in every van. Lindiwe has read a health inspector's report from this month: all of Umoya's vans have a fridge, and each one kept the right temperature. The offer says nothing about how fast Umoya delivers.
>
> **Constraints**
>
> 1. The owner, Pieter, chooses the suppliers. Lindiwe prepares a one-page note.
> 2. The present contract goes on for another year unless Pieter ends it by 30 April. Today is 22 April.
> 3. Insulin must reach the patient within four hours.

**1.** Lindiwe has one hour to test the saving of 450,000 rand. Where does that hour help most? *Choose one.*

- **A.** In counting the parcels of this year's first months
- **B.** In weighing a day's parcels at one of the pharmacies
- **C.** In adding up last year's bills from the present courier
- **D.** In asking Umoya how long it will keep to its prices

**2.** Umoya hasn't answered Lindiwe's question about speed yet. What should the note ask Pieter to decide today? *Choose one.*

- **A.** To switch if Umoya promises the four hours before 30 April
- **B.** To stay for one more year, as the speed isn't known
- **C.** To wait with the choice until Umoya's answer on speed is there
- **D.** To switch now, and to ask Umoya for the four hours later

**3.** Pieter reads the draft and asks, "Can Umoya keep the insulin cold?" Which answer belongs in the note today? *Choose one.*

- **A.** "Not known yet. We have asked Umoya, and wait for the answer."
- **B.** "Very likely. A courier for pharmacies needs vans with a fridge."
- **C.** "Yes. The offer says so, and the inspector's report confirms it."
- **D.** "Only in part. First we should send some test parcels in summer."

#### Case 2: Three fairs a year

> Somchai plans craft fairs for an event company in Chiang Mai. They take place in February, May and November. Last November, visitors rose from 4,000 to 5,200. It was the first fair with large street posters, and the first with free entry. On the same weekend, the company's small fair in Lamphun also had free entry for the first time, but no posters. Its visitors stayed at 2,000. Machines at the gates count them.
>
> Somchai typed, "Confirm that the posters worked." Claude's memo says: "The posters brought 1,200 more visitors. Use them for every fair. Rent the larger hall too, as the fairs will go on growing."
>
> Posters for the fair on 14 February cost 9,000 baht, and the printer needs the order this week. The larger hall costs 400,000 baht a year. The contract runs for three years, and can't be ended early. The hall's owner wants an answer by 31 January. The sellers' rents must pay for the hall. In November all 80 stalls were taken, and nobody has asked who else wants one.
>
> **Constraints**
>
> 1. Today is 12 January. From February on, entry costs 40 baht again.
> 2. Somchai decides on sums up to 20,000 baht. Malee, the owner, decides on anything larger.

**4.** Which sentence about November can Somchai defend best? *Choose one.*

- **A.** "Posters and free entry each brought 600 more visitors."
- **B.** "Visitors rose by 30 percent, and the posters explain it best."
- **C.** "Visitors rose by 30 percent, and nobody can say why yet."
- **D.** "Visitors rose by 30 percent, and free entry explains it best."

**5.** What should Somchai do about posters for the February fair? *Choose one.*

- **A.** Ask Malee to decide, with a note on both views
- **B.** Leave them out until the cause of the rise is certain
- **C.** Order them now, and see what the gate counts then
- **D.** Order for all three fairs, to save work

**6.** What should Somchai recommend to Malee about the larger hall? *Choose one.*

- **A.** Sign the contract, as the posters have brought more people
- **B.** Sign the contract, and give the hall back if visitors stay away
- **C.** Wait for the February count, and give the answer then
- **D.** Refuse the offer, as one good fair proves too little

**7.** Claude's advice on the hall rests on things that it doesn't say. Which of them most needs a test? *Choose one.*

- **A.** That the posters can be printed before February
- **B.** That the visitors in November were counted well
- **C.** That as many people come when they have to pay
- **D.** That there are enough sellers for a larger hall

#### Single questions

**8.** Claude backs a claim about the market with a link to an industry report. The claim goes into a bid that is sent tomorrow. What should the analyst do with it first? *Choose one.*

- **A.** Check that the link leads to a well-known research firm
- **B.** Open the report, and find the claim and its date there
- **C.** Ask Claude to quote the sentence that supports the claim
- **D.** Look for a second report that makes the same claim

**9.** The manager of a hospital kitchen likes a new supplier, and wants an honest view from Claude before the choice. Which request helps most? *Choose one.*

- **A.** "Give me the ten strongest reasons to change to the new supplier."
- **B.** "Confirm that the new supplier is cheaper, and show the full proof for this."
- **C.** "Compare both suppliers on price and delivery, and say what is unknown."
- **D.** "I think the new supplier is better. Be honest, am I right about it?"

**10.** Claude writes that the average order rose by 8 percent this year. The figure will stand in the yearly report. The manager has the file with all orders. What is the best check? *Choose one.*

- **A.** Have code work it out from the file, and check some of its rows
- **B.** Ask Claude to explain in clear steps how it came to the 8 percent
- **C.** Ask another AI whether 8 percent is normal for a company like this
- **D.** Ask the sales team whether 8 percent fits with what they have seen

**11.** A credit manager follows Claude's advice on 40 requests a day, and it has mostly been right. A customer asks why their request was refused, and the manager can't say. What should change first? *Choose one.*

- **A.** The manager works through all of the 40 requests again without using AI
- **B.** A second AI looks at each refusal, and the manager follows both of them
- **C.** The customer gets Claude's reasons, which are saved with each request
- **D.** The manager writes their own reason for each refusal before it goes out

**12.** A new contract pays off only if customers pay within 30 days. Nobody has checked whether they do. The director decides tomorrow from a one-page note. Which two things belong on the page? *Choose two.*

- **A.** The 30 days, marked as an assumption nobody has checked
- **B.** A clear yes, with the open point kept for a talk after the decision
- **C.** The whole talk with Claude, so that every step can be followed
- **D.** What the contract earns if the customers pay later than that

**13.** A planner asks two AI apps how many people will use a new bus line. One says 1,200 a day, and the other says 1,250. Both had the same report from 2019. What should the planner do next? *Choose one.*

- **A.** Check the 2019 number against a new count on the lines nearby
- **B.** Use the higher figure, so that the buses are never too small
- **C.** Ask a third AI app, and use the figure that most of them support
- **D.** Use 1,225, as the middle of two close figures is the safest one

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. B.** The saving rests on the claim that half of the parcels are under 2 kg, and neither file holds a weight. So this is an assumption, and only real parcels can test it. (A) is right when the number of parcels may have changed. Here it hardly changes from year to year. (C) would show what the courier really cost, but the price is the same for every parcel. (D) matters for a loose quote. This offer is signed, and is good for a year. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**2. A.** The date is close (constraint 2), and one missing fact decides the matter (constraint 3). A condition with a date lets Pieter act in time, whatever the answer is. (B) gives up the saving for a year, while one answer within eight days could settle the question. (C) is right when a later choice costs nothing. Here the contract runs on for a year if nobody acts by 30 April. (D) puts patients at risk if Umoya can't do it. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

**3. C.** The offer promises a fridge in every van, and an inspector has found that each fridge works. The claim has evidence, so the note can say yes and name both sources. (A) is right for the speed, on which the offer is silent. For the cold, the evidence is already there. (B) comes to nearly the same answer by a guess, though Lindiwe has real evidence. (D) sounds careful, but it calls a supported claim doubtful, and Pieter must act by 30 April. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**4. B.** Two things changed in Chiang Mai, but in Lamphun only the entry changed, and the visitors stayed at 2,000. So the posters are the better explanation. "Best" also says that one fair is no final proof. (A) splits the rise into two equal parts that nobody has measured. (C) is right when two changes come together and nothing separates them. Here the fair in Lamphun does. (D) sounds likely to many people, but free entry alone brought nobody new in Lamphun. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/)

**5. C.** The sum is small and within Somchai's limit (constraint 2), and November speaks for the posters. A fair with posters and paid entry will show more. (A) is right for a sum above 20,000 baht. This one is 9,000. (B) sounds careful, but without posters the February fair can't show whether they work. (D) costs 27,000 baht, which is above Somchai's limit, and spends it before the next count is in. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

**6. D.** The contract would tie the company to 1.2 million baht, after one good fair. The owner wants the answer before the next fair opens, so more evidence can't come in time. (A) rests a choice for three years on one count. That is enough for posters at 9,000 baht, not for this. (B) isn't possible. The contract can't be ended early. (C) is the best way when the offer stays open. This one ends on 31 January, two weeks before the fair. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

**7. D.** The sellers' rents must pay for the hall, and nobody has asked if more sellers want a stall. If they don't, the hall loses money even with more visitors. (A) matters for one fair. The hall is a choice for three years. (B) matters for every number here. Machines count at the gates, so there is little doubt. (C) matters too, as entry costs 40 baht again. But in Lamphun free entry brought nobody new, so paying is less likely to keep people away. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**8. B.** A link makes two claims: that the report exists, and that it says this. Opening it tests both, and shows whether the figure is still current. (A) shows who published the report, but not what it says. (C) asks the source of the possible mistake to check itself, and a quote can be invented too. (D) is a good second step for an important claim. It doesn't show whether this link supports it. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**9. C.** It asks for the comparison without showing which answer the manager hopes for. It also leaves room for "we don't know". (A) is useful beside the ten reasons against. Alone, it shows one side. (B) asks for a yes, and AI models tend to agree with the person who asks. (D) asks for honesty, but shows the wish first, and that can pull the answer towards it. *Domain 1: Task Definition and Prompting. Read:* [0.4.3 Claims, evidence and assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**10. A.** The orders are in the file, so the figure can be worked out again from its source. The rows show whether the right orders were used. (B) shows how the figure may have been made, but each step can still be wrong. (C) tells something about other companies, and nothing about these orders. (D) can bring a doubt to light. A figure that fits what people expect can still be wrong. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.7 Check an answer with your app's tools](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/both-ai-vendors/)

**11. D.** The manager answers for a refusal, so they must be able to explain it. Writing the reason makes them look at the case where a mistake hurts the customer. (A) gives the judgment back, but it also gives up all the help. The work can stay with the AI, if the decision doesn't. (B) may find some mistakes. Still no person has judged the refusal. (C) tells the customer something, but the manager still hasn't judged whether it is right. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [0.4.6 Delegate the work, keep the judgment](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/delegate-not-surrender/)

**12. A, D.** The director must see what the advice rests on, and what happens if that isn't true. Then they can decide knowing the risk. (B) is easy to read, but the director learns about the weak point too late. (C) is far too long for one page. It can go into extra pages for a reader who wants it. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.5 Deciding, and explaining why](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/deciding-and-explaining-why/)

**13. A.** Both answers rest on the same old report, so they can share its mistake. Only a new count shows whether the number still holds. (B) can be wise for the size of a bus. It doesn't show how many people will come. (C) adds one more reader of the same report, and no new fact. (D) makes one figure out of two, but both come from the same old source. *Domain 2: Output Evaluation and Quality Control. Read:* [0.4.4 Reasoning traps, and using AI to check AI](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/reasoning-traps/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 12 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `claims.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-12: Harbourline decision note` and click **Commit to main**.
3. This step ends milestone 2, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-2-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 2. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 2, the tag `milestone-2-done`, one screenshot. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/checkpoint.md` and `work/claims.md`, with your Checked? column filled in
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/harbourline-decision.md`
- [ ] `work/chatgpt-objections.md`, from ChatGPT or a fresh Claude chat, each point answered
- [ ] **Checked:** every fact in the note traced to a checked row of `claims.md`, its figures matching your earlier checks and its quotes found by you with Ctrl+F
- [ ] Your project instructions have the eighth rule, tested in a fresh thread against your first draft
- [ ] `NOTES.md`: the framing test (if you did it), what the second opinion added, and your Basic Concepts sample exam score by domain, with a screenshot of the results in `work/`
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-2-done` and pushed

> 🏁 **Finish line 1: AI Work Practitioner.** When steps 1 to 12 have passed, you have reached the first finish line. You can hand an AI a whole job, check what comes back against its sources, and explain why AI can sound right and still be wrong, and your fork holds the finished work to prove it. This is a good place to stop, or to pause. If you pause: push everything, write in this step's `NOTES.md` one line on what you would do next, and when you come back, sync your fork and start [Step 13](../step-13-chatbots-to-ai-workers/). The next finish line, AI Worker Designer, is eight steps away ([Three finish lines](../README.md#milestones-and-pacing)).

## References

- [Chapter 0.4: Critical Thinking](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/overview/)
- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 4

---

[← Step 11: AI Fluency: The 4Ds](../step-11-ai-fluency/) · [Roadmap](../README.md#roadmap) · [Step 13: From Chatbots to AI Workers →](../step-13-chatbots-to-ai-workers/)
