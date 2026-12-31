# Step 26: Revise Your Weak Domains

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 26` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners in Claude. Expect small changes.

The second exam-preparation step. Step 25 measured where you stand; this step raises your weakest domains on purpose. You turn the book sections behind your missed questions into a revision plan by skill, using [Appendix C's map of the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills). For each weak skill you re-read the lesson, do its practice again in Claude, and redo the chapter's Check yourself round. Then you write practice questions on those skills, check every answer key against the book, and drill the exam's pace of about 1 minute 43 seconds a question. Last, everyone does a live drill of Claude's features: choosing the right one for a job, and finding which layer of a project changed an answer.

> 🍃 **Copperleaf's ask:** Rosa has seen your baseline. Before Amira pays for an exam, she wants to see that the weak spots were worked on, skill by skill, and that the scores moved.

> ⏱️ **About 8½ to 11 hours.** Good places to pause: after instruction 2, after each skill in instruction 3, after instruction 5, and between the two parts of instruction 7. Spread this step over at least three days: step 27's next sitting must come at least three days after sitting 1.

> ⭐ **Core path: about 3½ to 5½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instructions marked ➕ (4, 5 and 7), and do everything else. Read [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills) first, and the step's other lessons when an instruction needs them. On the full route, do and read it all.

> 🎓 **Semester edition, at home between Mock A and Mock B.** Instructions 1 to 3, the pace drill (instruction 6) and instruction 8. Skip the ➕ instructions ([how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: On your own.** There are no prompts to copy. Each instruction gives the task and its checks; you write the prompt, run it and verify the result. Keep the prompts you wrote in `work/prompts.md`.

> 🆓 **On the free route:** everything except parts of instruction 7 works on a free plan. Where your plan lacks a feature (a project, memory or a skill), mark that part *simulated* and explain how it works in Claude.

> 🎯 **The AI skill in this step:** raising your weakest exam domains on purpose, skill by skill, and checking AI-written practice questions against the book.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [The map: the guide's 21 skills](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills): for each skill, what it asks of you, the lesson that teaches it best and the lab task that practises it. Your revision plan is built from it.
- [Check that you are ready](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#check-that-you-are-ready): the book's own advice: redo the final rounds, and go back to the skills of any domain that scores low.
- [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think): you name one of its five patterns for every practice question you answer.
- Your own `step-25-know-the-exam/work/baseline.md` and `missed.md`: where you start.

## Why this step matters

Re-reading everything feels like work but moves a score slowly. Revising the few skills behind your missed questions, and practising them until you can explain why each wrong choice is wrong, moves it fast. This step makes revision targeted, and it makes you measure whether it worked, so you know before you sit again rather than after.

It also trains a habit the exam itself tests: don't trust an answer key, including one an AI wrote. You check it against the source, the same way you checked Copperleaf's figures.

## What you will learn

- How to turn missed questions into a revision plan by skill, not by chapter.
- How to revise a skill so that it lasts: read, practise in Claude, then test yourself without help.
- How to rule out the three wrong choices, and name what is wrong with each.
- How to check an AI-written answer key against the book.
- How to pace yourself at about 1 minute 43 seconds a question.
- How to choose among Claude's features for a job, and find which layer of a project changed an answer.

## What you will make

All in this step's `work/` folder:

- `work/revision-plan.md`: your weak skills, from the Appendix C map, with what you did for each and your Check yourself scores before and after
- `work/explain-it.md`: each weak skill explained in your own words, with the questions a skeptical examiner asked you and how you answered
- `work/practice-questions.md`: twelve scenario questions on your two weakest domains, each with your answer, why each wrong choice is wrong, the pattern the right one follows, and the book section you checked the key against
- `work/pace-drill.md`: a timed drill of twenty questions, with your time for each block of five
- `work/feature-drill.md`: six jobs done live with the feature you chose and why, and your layer-by-layer table from the `Layer lab` project
- `work/prompts.md`: every prompt you wrote for this step
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: what moved, what didn't, and what you will watch for in step 27

## Key concepts

- **Weak skill:** one of the guide's 21 skills behind a question you missed, or behind a low Check yourself score.
- **Targeted revision:** revising only the skills the evidence points to, then measuring again.
- **Answer key:** the list of right answers; an AI-written key can be wrong, so you check it against the book before you trust it.
- **Pace:** your time per question; the exam allows about 1 minute 43 seconds.
- **Layer:** one part of a Claude setup that can change an answer: the brief, the standing instructions, the knowledge files, memory, a skill or a connector.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/revise-a-skill-dark.png">
  <img src="../assets/revise-a-skill-light.png" alt="How to revise one weak skill. Start from a missed question: the results page names its book section, and the Appendix C map names the skill behind it. Then re-read the lesson without AI, practise the skill in Claude on fresh work, redo the chapter&#x27;s Check yourself round on your own, and explain the skill to a skeptical examiner. Last, measure again: if the score did not move, write what you will try next and go round again." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, write your own prompts for each task below, then check and keep your work as **Check it** and **Keep it** say.

Never copy a sample exam question into an AI chat. You work from book sections, skills and your own words.

Log every check as you go: type `Log:` in your Step 26 thread and say what you did; Claude adds the row and asks you for the result. Answering questions, timed drills and Check yourself rounds are yours alone, with no AI help.

**1. Start your Step 26 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 26". In it, create step-26-revise-weak-domains/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Plan by skill.** Write a prompt that has Claude read `step-25-know-the-exam/work/missed.md` and `baseline.md` and the [Appendix C map](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-map-the-guides-21-skills), and group your missed book sections under the guide's skills, quoting the map's line for each grouping. Then check every grouping yourself: find each quoted line on the map page with Ctrl+F (Cmd+F on a Mac), and check that it names that section. Claude can match a section to the wrong skill. `Log:` any it got wrong. Write `work/revision-plan.md`: the skills in your two weakest domains, plus any other skill with two or more missed questions, in order of how much they cost you. For each one, the lesson and lab task the map names, and the bootcamp step where you practised it.

**3. Revise each skill.** For each skill in your plan, in order:

- re-read the lesson the map names, without AI;
- do its practice again in Claude: the lab task the map names, or the part of your own bootcamp step that practised it, on fresh work rather than by re-reading your old file;
- redo that chapter's Check yourself round on your own, without AI help.

After each skill, tell Claude in your Step 26 thread what you did and your Check yourself score before (from your step's `NOTES.md`) and after, and ask it to write your words in `revision-plan.md`. If a score did not move, say what you will try next.

**➕ 4. Explain it to a skeptic.** In a new chat, write a prompt that makes Claude a skeptical examiner: you explain one weak skill in your own words, and it asks you three hard follow-up questions, one at a time, without ever giving you the answer, then tells you which of your answers were weak and which book section to check. Do this for each skill in your plan. Save the questions and your answers in `work/explain-it.md`, and check every point it called weak against the book section yourself.

**➕ 5. Write practice questions, then argue with the key.** Write a prompt that asks Claude for twelve scenario questions, six on each of your two weakest domains, in the style of the guide's sample questions: a short work scene in a company that is *not* Copperleaf, a question, four choices, and "choose one" or "choose two". Each question must test one skill from the map, name it, and hide its answer key at the end of the file, with the book section each key rests on and the sentence from it that decides the answer, quoted. Save them as `work/practice-questions.md`.

Your prompt works if: every question names a real skill from the map; the wrong choices are tempting (each skips a check, trusts the wrong thing or goes too far), not silly; and no answer appears next to its question.

Answer all twelve on paper first, with a timer. Then open the key. Under each question, write in your own words why each wrong choice is wrong, and which of the five patterns the right one follows. Last, check the **key itself**: open the book section and find its quoted sentence with Ctrl+F. Does that sentence really decide the answer? AI-written questions can have a wrong key, or a quote that doesn't say what the key needs, and finding one is a point in your favour. Mark any question whose key you disagree with, and why.

**6. Drill the pace.** Ask Claude, in a fresh chat, for twenty new scenario questions spread across all six domains in their exam weights, with the key hidden in a separate reply that you ask for only when you have finished, each with its book section and deciding sentence quoted. Answer all twenty in one go in 35 minutes, noting the time at every fifth question. In `work/pace-drill.md`, record your time for each block of five, your score, and which kind of question slowed you down. Check the key against the book as in instruction 5 before you count your score. If any block took more than 9 minutes, write one change you will make in step 27 (for example: read the question line before the scene, or flag and move on at two minutes).

**➕ 7. Prove you can choose and configure Claude's features (everyone, about 2 to 3 hours).** Domains 3 and 5 test what you can do with Claude itself, not only what you know, so everyone does this, whatever their weakest domains.

*Part A: choose the capability.* For each of these six jobs, choose how you would do it in Claude: in a project, with a skill, with research, through a connector, as an artifact, with code execution, with memory on or off, or in an incognito chat. Then **do it, live**, and in `work/feature-drill.md` write what you chose and why it beats two of the alternatives.

1. Count exactly how many of Copperleaf's invoices fall in each overdue band, from `invoices.csv`.
2. Find what the current law or official guidance in your country says about charging interest on late payments, with sources.
3. Produce the same weekly receivables summary every Monday, in the same format, without re-explaining it.
4. Give Rosa an aging chart she can open and look at herself.
5. Ask about a personal matter that should leave nothing behind in your history or memory.
6. Answer questions from a folder of policy documents that the team updates every week.

*Part B: find the layer that changed.* Make a throwaway project called `Layer lab` with short standing instructions, `copperleaf/policies/credit-and-collections-policy.md` as its only knowledge file, and, if your plan allows, memory on and one small skill. Ask it one question, for example "What is the credit limit rule for a customer 60 days overdue?", and save the answer. Then change **one layer at a time**: edit the instructions; replace the knowledge file with an older or wrong version you make up; tell it a contradicting fact so it saves a memory; turn the skill off. After each change, ask the same question in a new chat, note how the answer changed, and put the layer back. Finish `feature-drill.md` with a table: the layer, the symptom you saw, and how you would spot that layer from the symptom alone. Compare it with the second sample question in the exam guide, and with [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think). Delete the project's memories and the project when you are done.

On the free route, do every part your plan allows, mark the rest *simulated*, and write how the feature works in Claude from the book.

**8. Decide what moved.** Paste:

```text
Help me finish step-26-revise-weak-domains/NOTES.md, in the layout of docs/notes-template.md. Show me each weak skill's Check yourself scores before and after from revision-plan.md, and my practice-question and drill scores. Then ask me one at a time, push back once on a vague answer, and write my words:
1. Which skills I trust now, and why.
2. Which I will watch in step 27, and what I will do about each.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. If you skip it, go on to [Check it](#check-it).

Give ChatGPT the same prompt you wrote for instruction 5, for six questions on your single weakest domain. Answer them, then compare the two sets in `NOTES.md`: which questions were closer to the guide's style, and did either app write a question whose key you disagree with?

## Check it

- [ ] **The plan follows the evidence.** Every skill in `revision-plan.md` traces to a missed section or a low score in step 25's files, and every grouping matches the Appendix C map.
- [ ] **The revision was done, not read about.** Each skill has a practice you did in Claude and a Check yourself round redone, with scores before and after.
- [ ] **Every practice key was checked.** Each of the twelve questions, and each drill question you counted, names the book section you checked its key against, and any key you disagree with is marked, with why.
- [ ] **Every wrong choice is explained.** Each practice question says why each wrong choice is wrong, in your own words.
- [ ] **The drill was timed.** `pace-drill.md` has a time for every block of five.
- [ ] **The features were used, not described.** Each of the six jobs in `feature-drill.md` was done live (or is marked *simulated*), and the layer table records what you actually saw after each change.
- [ ] **No exam question left the exam.** No prompt in `prompts.md` contains a sample exam question.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Choose one of my weak skills and have me teach it to you with an example from Copperleaf. Then ask me for a case where the opposite choice would be right. Don't open the sample exams or the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-26.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve questions, written like the exam's: each says how many answers to choose. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 26 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all twelve on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 26.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 26.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Four evenings before Saturday

> Innocent keeps the books of Umurage Growers, a tea cooperative in Rwanda. In the last sitting of the sample exam, Innocent missed most questions on two skills: choosing a model, and protecting data. The next sitting is on Saturday, in four days. They haven't opened the "Check yourself" questions of the two chapters yet.
>
> The internet at home is slow, so Innocent reads the lessons in a printed copy from October. The book's website has new versions of its pages almost every week.
>
> Every evening, Innocent does practice questions that Claude writes, each with an answer key. This happens in a Claude project that Innocent shares with two colleagues. The colleagues use the project every evening too.
>
> **Constraints**
>
> 1. Nobody may put a question of the sample exam into an AI app.
> 2. The project's instructions say, "After each question, explain the right answer at once." The two colleagues asked for this line.

**1.** On Friday evening, Innocent wants to know whether the work on data protection has helped. What shows it best? *Choose one.*

- **A.** New questions that Claude models on the sample exam questions they missed
- **B.** The "Check yourself" questions of that chapter
- **C.** A mixed set of new questions from all six domains
- **D.** The questions on this skill that Claude has written

**2.** One of Claude's answer keys rests on a sentence that it quotes from lesson 10.2. Innocent can't find the sentence in the printed copy. What should they do first? *Choose one.*

- **A.** Mark the key as wrong, as the quote was invented
- **B.** Ask Claude for the heading that the quote is under
- **C.** Keep the key if it fits the rest of the lesson
- **D.** Look for the sentence on today's web page

**3.** On Wednesday, Innocent wants Claude to act as a strict examiner for one hour, and never give the answer. In the project, Claude explains everything at once. What should Innocent do? *Choose one.*

- **A.** Change the line for an hour, and change it back later
- **B.** Open a chat outside the project, and give the rule there
- **C.** Change that line in the project's instructions for good
- **D.** Put the examiner's rule into a file in the project

#### Case 2: Answers about water bills

> Tarqui Aguas supplies water in Cuenca, Ecuador. Carmen, Luis and Paola answer customers' letters with one shared Claude project. It holds the price list, some standing instructions and a skill called "reply", which sets the parts of each letter. One of these parts is the customer's meter number.
>
> Three things changed in December. On 7 December, Luis replaced the price list. On 9 December, a new version of the skill "reply" was turned on. On 11 December, Paola added a line to the instructions: "Keep each letter short and friendly."
>
> The board has also asked for one report on water leaks, for a talk about old pipes in January. It will read the report on a screen. After the talk, Carmen will change some parts of it with Claude.
>
> **Constraints**
>
> 1. Names, street addresses and phone numbers may not go into Claude.
> 2. The board wants to see the number of leaks in each of the 15 districts.

**4.** It is 14 December. A customer writes that the last letter gave no meter number. Carmen looks at four drafts.

```text
Draft of 4 December: price right, meter number given
Draft of 8 December: price right, meter number given
Draft of 10 December: price right, meter number given
Draft of 14 December: price right, no meter number
```

What should Carmen put back to its earlier version? *Choose one.*

- **A.** All three of them
- **B.** The skill "reply"
- **C.** The price list
- **D.** The instructions

**5.** For the report, Claude will count the leaks. The file has the date, the street address and a short note for each leak. The notes hold nothing personal. What should happen to the file before the upload? *Choose one.*

- **A.** Change each address into its district
- **B.** Give each address a number as a code
- **C.** Take out the whole column of addresses
- **D.** Leave it, and turn the memory off

**6.** Carmen has made the leak report in one chat. After 14 rounds of corrections, it is just right. What should Carmen keep from this chat? *Choose one.*

- **A.** The finished report, saved as an artifact
- **B.** The full chat, with all of its versions
- **C.** The steps to follow, saved as a skill
- **D.** The 14 corrections, saved in the project's memory

#### Single questions

**7.** An office manager wants Claude to plan a day out for 40 staff. Three drafts went in different directions, and none was right. The manager can't say what the request lacks. What is the best next step? *Choose one.*

- **A.** Write down all that comes to mind, and send it as a longer brief
- **B.** Give Claude another company's plan, and ask for one that is just like it
- **C.** Let Claude ask questions, one at a time, and then write the brief
- **D.** Ask Claude for five more plans, and work on with the closest one

**8.** An AI Worker sorts requests for refunds by the company's rules. For one request it writes, "The rules don't cover this case. I have put it on the manager's list." That is true. What should the reviewer do with this line? *Choose one.*

- **A.** Send it back, with the rule that comes closest
- **B.** Send it back, and ask for the most likely answer
- **C.** Mark it as an error, and decide the case themselves
- **D.** Accept it, and leave the case to the manager

**9.** A team uses a balanced model at normal effort. The team leader looks at four weak results. Which two are a good reason to try a higher effort? *Choose two.*

- **A.** It quoted a price from an old list that is still in the folder
- **B.** It wrote four pages, but the reader has time for only one
- **C.** It had all the figures, and drew a wrong conclusion from them
- **D.** It compared three offers, and missed that two terms conflict

**10.** A clerk needs one fact for a contract today: the country's minimum wage. The labour ministry publishes it. How should the clerk use Claude for this? *Choose one.*

- **A.** Ask the most capable model, with web search off
- **B.** Start a research report with many cited sources
- **C.** Ask for a web search, and open the ministry's page
- **D.** Add last year's contract to a project, and ask there

**11.** An office has a small monthly allowance for Claude's most capable model. That is enough for one of four jobs. Which job should get it? *Choose one.*

- **A.** Weighing three offers for a ten-year lease with conflicting terms
- **B.** Sorting 2,000 short customer emails a week into six folders
- **C.** Putting the notes of each meeting into the company's usual form
- **D.** Adding up the overtime of 140 staff for this month's pay

**12.** A city office may use Claude to sum up residents' comments for its own staff. A person reads a sample of the summaries. Now the mayor wants to put all of them on the city's website. What should come first? *Choose one.*

- **A.** A test of a stronger model on some of the older summaries
- **B.** A note under each summary that says that AI has written the text
- **C.** The same sample as before, as Claude's task stays the same
- **D.** A new decision on this use, as the readers will be the public

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. B.** Innocent hasn't seen the chapter's questions yet, so a good score there can't come from memory. They are also on the right skill, and each answer links to its lesson. (A) needs the missed exam questions in an AI app, and constraint 1 forbids that. (C) shows how the whole preparation stands. Only a few of its questions would be on data protection. (D) are on the right skill, but Innocent has done them every evening. A high score could be memory. *Domain 2: Output Evaluation and Quality Control. Read:* [How to Use This Book, "A routine that works"](https://agentfactory.panaversity.org/how-to-use-this-book/#a-routine-that-works)

**2. D.** The copy is from October, and the pages change almost every week. The sentence may be new, so only today's page can show whether the quote is real. (A) is right when the copy is up to date. An old copy can't prove that a sentence was invented. (B) may point to a place, but Claude would confirm its own quote. The page itself is one search away. (C) is a sensible feeling, not a check. A sentence can fit the lesson and still not be in it. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**3. B.** The two colleagues asked for the line in the instructions (constraint 2), and use the project every evening. A rule for one hour of one person belongs in that person's own chat. (A) would work for Innocent. But the colleagues use the project every evening, so they could lose their explanations in that hour. (C) is right when everybody who uses the project wants the new rule. The colleagues want their explanations. (D) leaves two rules against each other in the project, and Claude may follow either one. *Domain 5: Configuration and Knowledge Management. Read:* [8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)

**4. D.** The draft of 10 December still had the number, and the next one lost it. Only the instructions changed between the two, on 11 December. A line that asks for short letters can also make Claude drop a part. (A) would bring the number back, and the old prices with it. It also hides which change was the cause. (B) is the first place to look when a part of a letter is missing. But the new version was turned on on 9 December, and the draft of the next day still had the number. (C) changed on 7 December, and two later drafts had the number. A price list also doesn't set the parts of a letter. *Domain 5: Configuration and Knowledge Management. Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**5. A.** The policy keeps street addresses out (constraint 1), but the board needs the districts (constraint 2). The district in place of the address serves both. (B) hides the address, but it hides the district as well, so the count isn't possible. (C) is the safest cut when the place doesn't matter. Without it, nobody can count the leaks by district. (D) limits what Claude remembers. The addresses would still have gone in, and the policy forbids that. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**6. A.** The board wants one report, to read on a screen, and Carmen will change it later. An artifact holds the finished piece, so it can be shared and then edited with Claude. (B) holds everything, wrong turns included. The board needs only the last version. (C) is right for a report that comes back and must always look the same. This one is made once. (D) keeps how Carmen came to the result, but not the report itself. Claude also chooses what memory holds. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**7. C.** The manager knows the staff and the budget, but doesn't see what Claude is missing. Questions bring this out, and the new brief then holds it. (A) adds text, but not always the missing point. The manager would have named it if they knew it. (B) shows a form that works. It says nothing about these 40 people or what they can spend. (D) may bring a lucky hit. But the plans would still be guesses, as the request is the same. *Domain 1: Task Definition and Prompting. Read:* [5.3 Decompose, "Three ways to split it"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/#three-ways-to-split-it)

**8. D.** The rules are silent, and the worker said so and passed the case to the right person. That is good work, and it is ready to use. (A) makes a rule cover a case that it wasn't written for. Only the owner of the rules may do that. (B) teaches the worker to guess when it doesn't know. The next guess may not be marked as one. (C) corrects something that is right, and it takes a decision away from the manager. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**9. C, D.** In both cases, everything needed was there, and the thinking fell short. That is what more effort on the same model can improve. (A) comes from the source. More thinking about an old list still gives an old price. (B) comes from the brief, which didn't give a length. One line there costs less than more effort. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**10. C.** This is one quick fact with one official source. A web search finds the page, and opening it shows the figure and its date. (A) gives an answer from training, which may be older than the last change of the wage. (B) is right for a question that needs many sources. Here one page settles it, and the report takes longer. (D) shows what the company paid last year. The wage may have changed since then. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/)

**11. A.** The lease needs hard judgment, and a mistake would last for ten years. The other three jobs follow simple rules, and a cheaper way does them well. (B) is simple work in large numbers. A small, fast model suits it, and it would use up the allowance. (C) is everyday writing with a fixed form. A balanced model with a saved procedure is enough. (D) matters a lot, but it is arithmetic. Code gives the exact sum, whichever model writes it. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model, "Choose the model"](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/#choose-the-model-by-trading-off-capability-speed-and-cost)

**12. D.** The use was approved for staff, with a light check. On a public page, a mistake or a private detail does more harm, so the approval and the check must be looked at again. (A) can make the summaries better. It doesn't answer whether this use is allowed, and with which check. (B) may well be part of the new rules. It doesn't settle whether the texts may be public, or who reads them first. (C) fits work that stays in the office. The task is the same, but a mistake now reaches everyone. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record, "The Governance Record"](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/#the-governance-record)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 26 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `revision-plan.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-26: revise weak domains` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/revision-plan.md`: each weak skill, what you did, and Check yourself scores before and after
- [ ] `work/explain-it.md`
- [ ] `work/practice-questions.md`: twelve questions, your answers, every wrong choice explained, and each key checked against the book
- [ ] `work/pace-drill.md`: twenty questions, timed in blocks of five
- [ ] `work/feature-drill.md`: the six jobs, each with your choice and why, and the layer table
- [ ] `work/prompts.md`: every prompt you wrote for this step
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** every grouping's quoted map line found by you, and every answer key you counted checked by finding its deciding sentence in the book section
- [ ] `NOTES.md`: what moved, what didn't, and what you will watch for in step 27
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- Anthropic's [Claude Certified Associate: Foundations exam guide, version 1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- This bootcamp's [CCAO-F skills map](../docs/ccao-f-skills-map.md)

---

[← Step 25: Know the Exam](../step-25-know-the-exam/) · [Roadmap](../README.md#roadmap) · [Step 27: Timed Practice and Booking →](../step-27-timed-practice/)
