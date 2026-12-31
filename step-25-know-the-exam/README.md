# Step 25: Know the Exam

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 25` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners in Claude. Expect small changes.

The first of three exam-preparation steps, built on the book's [Appendix C](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/) and its two sample exams. Doing the work well is the foundation, but an exam also needs a second skill: reading a short scenario about someone else's work and choosing the *best* next step, fast, with no AI to help. In this step you learn the exams themselves (PCAO-F's two exams and Anthropic's CCAO-F), gather your Check yourself scores from every step, check that you have done each task the exam guide asks you to practise in Claude, learn the five patterns behind the right answers and the exam's own words, then sit both of the book's sample exams once to find out where you stand. Step 26 revises what this step finds, and step 27 takes you to the readiness gate and a booking decision.

> 🍃 **Copperleaf's ask:** Amira will pay for one exam attempt per person, so she wants the team to book only when they are ready. Before anyone revises, Rosa wants the facts: what the exam is, which tasks you have really done in Claude, and a measured starting score in every domain.

> ⏱️ **About 5½ to 7½ hours**, including one hour for the Basic Concepts sample exam and two hours for the full sample exam. Good places to pause: after instruction 4, after instruction 7, and after instruction 8. Sit each sample exam in one sitting, against the clock.

> ⭐ **Core path: about 3½ to 5½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (5), and do everything else. Read [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think) first, and the step's other lessons when an instruction needs them. On the full route, do and read it all.

> 🎓 **Semester edition, at home after class 13.** Instructions 1 to 4 and 6 to 10, before Mock A, with both sample exams each in one timed sitting. Skip instruction 5 (➕) ([how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: On your own.** There are no prompts to copy. Each instruction gives the task and its checks; you write the prompt, run it and verify the result. Keep the prompts you wrote in `work/prompts.md`.

> 🆓 **On the free route:** everything in this step works on a free plan, and the book's sample exams are free. If instruction 4 finds a guide task you could only simulate, such as connecting a data source, say so: on the exam you still need to know how it works in Claude.

> 🎯 **The AI skill in this step:** reading a short scenario about someone else's AI work and choosing the best next step, quickly and without AI.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/): the whole page. This step works through it section by section.
- [The PCAO-F exams](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-pcao-f-exams) and [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam): what each exam tests, its size and clock, its pass mark, and who can take it.
- [Your route to CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#your-route-to-ccao-f): the book's five-step route, which this bootcamp has followed.
- [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks): the eight tasks the exam guide asks you to do in Claude itself.
- [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think) and [The exam's words and the book's words](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-exams-words-and-the-books-words): the five patterns behind the right answers, and the exam's names for ideas you learned under the book's.
- [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/): 35 questions in 60 minutes on Claude and ChatGPT 2.0, The Five Horizons, the Preface and Part 0. You sat it in step 12; you sit it again here.
- [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/): 70 questions in 120 minutes, the same size as PCAO-F's Full Certification Exam and CCAO-F. You sit it for the first time here.
- **Outside the book:** Anthropic's [Claude Certified Associate: Foundations exam guide, version 1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) (effective 7 December 2026). Read its blueprint (the six domains and 21 skills) and its three sample questions with their answers. Appendix C explains each one.

## Why this step matters

The exam doesn't ask you to do a job. It shows you someone else's job at the moment something goes wrong, and asks what they should do next. Three of the four choices are tempting, because each one sounds like good practice: ask Claude to check its own work, switch to a stronger model, delete everything that might be wrong. The right answer is usually the careful step *sized to the problem*. You have taken that step many times in this bootcamp, on Copperleaf's work. This step teaches you to recognise it in a stranger's story.

It also makes your preparation honest. A score is evidence, like a figure in a report. Before you revise anything, you measure where you are, from three sources: your Check yourself rounds, the Basic Concepts sample exam and the full sample exam. Revising on a feeling wastes time on what you already know.

## What you will learn

- What PCAO-F's two exams and CCAO-F each test, how long they take, how they are scored, and who can take CCAO-F.
- How the exam's questions are built, and the five patterns behind the right answers.
- The exam's words for ideas you learned under the book's names.
- Which of the guide's practice tasks you have really done in Claude, and how to close any gap.
- How to read a sample exam's results by domain, and find your weakest domains from evidence.

## What you will make

All in this step's `work/` folder:

- `work/exam-facts.md`: the facts of the three exams in your own words, which ones you will take, and the book's five-step route matched to your bootcamp steps
- `work/readiness.md`: your Check yourself scores from steps 1 to 23, by domain
- `work/practice-in-claude.md`: the guide's eight practice tasks, each with the step and file where you did it in Claude, or what you did about it now
- `work/patterns.md`: the five patterns, each in your own words with a moment from your own bootcamp work where you used it
- `work/words.md`: the exam's words and the book's words, with where in the bootcamp you did each one
- `work/basic-resit.png` and `work/sitting-1.png`: the results pages of the two sample exams you sat
- `work/missed.md`: for every question you missed in sitting 1, the book section the results page names, and the domain
- `work/baseline.md`: your starting point in every domain from all three sources, and your two weakest domains
- `work/prompts.md`: every prompt you wrote for this step
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: both sample exam scores by domain, and your two weakest domains

## Key concepts

- **Scenario question:** a short work situation, a question about it and four choices; it says how many to choose.
- **Distractor:** a wrong choice written to look right, usually because it skips a check, trusts the wrong thing, or goes too far.
- **Sized to the problem:** the right action fixes the cause it can see, and no more.
- **Domain score:** your percentage correct in one of the six domains; the sample exams and the CCAO-F score report both show it, and it tells you what to revise.
- **Baseline:** your measured starting score in each domain, taken before you revise, so you can tell later whether revision worked.
- **Scaled score:** the CCAO-F result, from 100 to 1,000; 720 passes. It can't be worked out from a sample exam's percentage, which is why step 27 uses the sample exam's readiness gate instead.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/exam-blueprint-dark.png">
  <img src="../assets/exam-blueprint-light.png" alt="The CCAO-F 1.1 exam has 70 questions in 120 minutes, about 1 minute 43 seconds a question, and tests 21 skills in six domains. The six domains and their weights: Task Definition and Prompting 15 percent; Output Evaluation and Quality Control 20 percent; Capability, Model, and Context Selection 15 percent; Workflow Design and Integration 18 percent; Configuration and Knowledge Management 15 percent; Responsible Use, Data Protection, and Governance 17 percent." width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/exam-route-dark.png">
  <img src="../assets/exam-route-light.png" alt="The three exam steps. Step 25, Know the exam: learn the facts, gather your Check yourself scores, re-sit the basic sample exam and sit the full sample exam for the first time as your baseline. Step 26, Revise weak domains: revise skill by skill, write and check practice questions, drill the pace and use Claude&#x27;s features live. Step 27, Timed practice: sit the full sample exam again, at least three days apart, and check them against the readiness gate of two sittings in a row at 85 percent or better overall with no domain below 75 percent; if not, revise and sit again. Then sit two unseen 70-question mocks, A and B, at least three days apart, and book the exam." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, write your own prompts for each task below, then check and keep your work as **Check it** and **Keep it** say.

Claude helps you prepare in this step, but it never sees a sample exam. During both sittings, close every AI app, and never copy a sample exam question into an AI chat, now or later: record only the book section and the domain.

Log every check as you go: type `Log:` in your Step 25 thread and say what you did; Claude adds the row and asks you for the result. The sittings themselves are yours alone: no AI app is open while you sit.

**1. Start your Step 25 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 25". In it, create step-25-know-the-exam/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Know the exams.** Read [The PCAO-F exams](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-pcao-f-exams), [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam) and [Your route to CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#your-route-to-ccao-f). Then, without AI, write `work/exam-facts.md`:

- a table with one row for each exam (PCAO-F Exam 1, PCAO-F Exam 2, CCAO-F) and columns for what it tests, the number of questions, the time, the time per question, and how it is passed;
- for CCAO-F: how many questions are unscored, the fee, the retake waits, who can take it and how to register;
- which exams you will take, and in what order;
- the book's five-step route, each step matched to the bootcamp steps where you did it.

When it is done, ask Claude to check your table against the Appendix C page (paste the page's text or give its link) and list anything you got wrong, quoting the page's sentence for each. Find each quoted sentence on the page with Ctrl+F (Cmd+F on a Mac) before you fix anything: a "mistake" whose sentence isn't there is Claude's mistake, not yours. `Log:` each one.

**3. Gather your evidence.** Write a prompt that has Claude read the `NOTES.md` file in every step folder from 01 to 23, find the Check yourself scores you recorded, and build `work/readiness.md`: one row per step, one column per exam domain (the six domains in the README's [CCAO-F map](../README.md#what-this-bootcamp-practises-for-ccao-f)), and an average for each domain at the bottom. It must not invent a score: a step with no score gets "missing", and the table ends with its control totals: how many steps have scores, and how many are missing. Check it at the edges yourself: open the `NOTES.md` behind the highest score, the lowest score and one "missing", and find each with Ctrl+F. `Log:` all three. If a step's round is missing, do it now.

**4. Check the practice the guide asks for.** The guide asks you to do eight tasks in Claude itself, and Appendix C's [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks) lists them with the book's lab tasks. Make `work/practice-in-claude.md`: one row per task, with the step and file where you did it in this bootcamp (the README's [CCAO-F map](../README.md#what-this-bootcamp-practises-for-ccao-f) and the [skills map](../docs/ccao-f-skills-map.md) help you find them), and whether you did it **live** or **simulated**. Ask Claude to quote, for each row, the line in the file that shows the task was done, and find each quote with Ctrl+F; a row whose quote you can't find isn't done. For any task you skipped, or only simulated and can now do live, do it now in Claude (the book's lab task for that row is a good guide) and add what you did. For any you still can only simulate, write how it works in Claude in two or three sentences, from the book.

**➕ 5. Learn how the questions think.** Read [How the questions think](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#how-the-questions-think) and the guide's three sample questions. Then write `work/patterns.md` yourself, without AI: for each of the five patterns (verify independently; find the layer that changed; protect data before it is shared; size the action to the problem; a person stays accountable), one sentence on what it means, and one moment from your own bootcamp work where you did it, with the step and the file. For example, verifying independently is what you did in step 6's `fact-check.md`.

**6. Learn the exam's words.** From [The exam's words and the book's words](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-exams-words-and-the-books-words), make `work/words.md`: a table with the exam's word, the book's word, and **Where I did it** (the step and file where you did that thing). You may ask Claude to build the first two columns from the page; fill in the third column yourself.

**7. Re-sit the Basic Concepts sample exam.** Close every AI app. Sign in on the book's site, so your attempts are saved, and sit the [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/) in one sitting, against its 60-minute clock. The book's practice target is 26 of 35 (74 percent): a study guide, not a pass mark. Save the results page as `work/basic-resit.png`, and in `NOTES.md` put your score in each domain beside your step 12 score. Did the steps since step 12 raise it?

**8. Sitting 1 of the full sample exam.** On another day if you can, close every AI app and sit the [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/) in one sitting, against its 120-minute clock. Pace yourself: at question 35, about 60 minutes should have passed. Flag any question you are unsure of and come back to it at the end, rather than stalling. Save the results page as `work/sitting-1.png` and copy your score in each domain into `NOTES.md`. The results page names the chapter and section of the book that teach each question you missed: list those in `work/missed.md`, with the domain of each, but not the questions themselves.

**9. Find your starting point.** Write `work/baseline.md` yourself: a table with one row per domain and a column for each source (your Check yourself average from `readiness.md`, the Basic Concepts re-sit, and sitting 1), plus the domain's weight in the guide. Under the table, in your own words, name your **two weakest domains**, and say why you chose them where the sources disagree. A heavily weighted domain that is a little weak can matter more than a light one that is very weak. Step 26 starts from this file.

**10. Finish.** Paste:

```text
Help me finish step-25-know-the-exam/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. Whether the steps since step 12 raised my Basic Concepts scores, and in which domains.
2. My two weakest domains, and why I chose them.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. If you skip it, go on to [Check it](#check-it).

Give ChatGPT your `exam-facts.md` and the link to Appendix C, and ask it to find any mistake. Compare what it found with what Claude found in instruction 2, and `Log:` which caught more, and whether either one "found" a mistake that wasn't there.

## Check it

- [ ] **The facts are right.** Every figure in `exam-facts.md` (questions, minutes, pass mark, unscored questions, fee, retakes) matches the Appendix C page.
- [ ] **No score was invented.** The highest, the lowest and one missing score in `readiness.md` were found by you in their `NOTES.md` files, and missing scores say "missing".
- [ ] **The practice is real.** Every row of `practice-in-claude.md` names a file that exists, and says live or simulated truthfully.
- [ ] **The patterns are yours.** Every pattern in `patterns.md` names a real step and file from your own work.
- [ ] **The sittings were honest.** Both were timed, in one sitting each, with no AI app open, and their screenshots are in `work/`.
- [ ] **No exam question left the exam.** `missed.md` holds book sections and domains only, and no prompt in `prompts.md` contains a sample exam question.
- [ ] **The weakest domains follow the evidence.** `baseline.md` uses all three sources, and its choice of two domains is explained.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what makes one option the best when two look right. Then ask me which domain was my weakest and which work of mine at Copperleaf belongs to it. Don't open the sample exams or the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-25.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen questions, written like the exam's: each says how many answers to choose. The first seven are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 25 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 25.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 25.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: A clerk measures the start

> Mariam is an export clerk at Delta Loom, a towel maker in Alexandria, Egypt. This week they measured where they stand before an AI exam.
>
> In the book's "Check yourself" rounds, Mariam has 91 percent on average. They did these on the bus, with the lesson open next to the questions. Then they sat the full sample exam: 70 questions in 120 minutes, in one go and without help. Mariam had left the longest scenarios for the end. When the time was over, 12 questions were still blank, 9 of them on Domain 6. Of the 58 answered questions, 51 were right. That makes 73 percent of all 70.
>
> Panaversity's PCAO-F has two exams. Exam 1 covers the basic concepts, and only helps people to prepare. Exam 2 covers everything, earns the certificate, and can be taken directly.
>
> **Constraints**
>
> 1. The owner pays for one exam, and wants a certificate from it. They would like one from Anthropic, but accept one from Panaversity.
> 2. Delta Loom isn't in Anthropic's Claude Partner Network, and doesn't plan to join.
> 3. Customer data may not go into any AI app. Until last week, the company allowed no connectors. Since Monday, it allows them for test data.

**1.** When the scores are good enough, which exam should Mariam ask the owner to pay for? *Choose one.*

- **A.** PCAO-F Exam 1, taken as a first step
- **B.** CCAO-F, booked with a private email
- **C.** PCAO-F Exam 2, taken directly
- **D.** CCAO-F, booked with the company email

**2.** Mariam has four evenings before the next sitting. Which use of them helps Mariam most in that sitting, which has other questions? *Choose one.*

- **A.** Sitting the same sample exam again each evening
- **B.** Reading the lessons of all six domains once more
- **C.** Answering sets they haven't seen, against the clock
- **D.** Studying the skills behind the questions they missed

**3.** For Domain 6, the rounds give 94 percent, and the sample exam gives 25. Which figure shows how well Mariam knows this domain? *Choose one.*

- **A.** The 94, from the Check yourself rounds
- **B.** Neither, so one more short test is needed
- **C.** The 25, from the full sample exam
- **D.** About 60, halfway between the two

**4.** The exam guide asks learners to connect Claude to a workplace data source. In Mariam's own list, this task is marked "only simulated". What should they do about it now? *Choose one.*

- **A.** Connect a test account that holds only invented files
- **B.** Leave it, and use the time for the weakest domain
- **C.** Write three sentences on how a connection works
- **D.** Connect the company's order folder, only for reading

#### Case 2: The guide for 220 exhibitors

> Halda Fairs in Brno, Czechia, runs a trade fair for garden tools. Radek is making the English guide for 220 exhibitors with Claude. For three weeks, all the work has been in one long chat in a Claude project. The project's files hold the brief and the approved texts. About 30 small decisions, such as the English names of the halls, are only in the chat.
>
> The guide has four parts. The loading times and the fire rules go to the printer. The hotel tips and the stand prices are only on the website, where Radek can correct them in a minute.
>
> Radek's brief asks for "plain English, short sentences" in every part.
>
> **Constraints**
>
> 1. The printer starts on Friday at 3 p.m. After that, the printed parts can't be changed.
> 2. The city's fire officer has approved an English text of the fire rules. The guide must carry that text word for word, and no other wording of the rules.

**5.** It is Friday, 1 p.m., and Radek can check only two parts of the guide before 3 p.m. Which two should they be? *Choose two.*

- **A.** The stand prices
- **B.** The loading times
- **C.** The hotel tips
- **D.** The fire rules

**6.** Claude's fire chapter is short, clear and easy to read. Which line should replace "plain English" for this chapter? *Choose one.*

- **A.** "Put the plain text first, and the official text under it."
- **B.** "Copy the chapter from the approved file, and change no word."
- **C.** "Keep every number and every duty, and list unclear sentences."
- **D.** "Write as a fire officer would write for foreign visitors."

**7.** In the second week, Claude's answers begin to use an old hall plan that Radek dropped on day one. Radek has said so twice, and the plan keeps coming back. What should Radek do? *Choose one.*

- **A.** Tell Claude a third time, with the date of the new hall plan
- **B.** Open a new chat, and let the project's memory bring back the rest
- **C.** Start a new chat with the brief and the approved files only
- **D.** Get a handover note, correct it, and start a new chat with it

#### Single questions

**8.** Claude has drafted a letter to one customer. The facts are right, but two sentences sound stiff. In each of the last two rounds, Claude changed them, and they are still stiff. The letter goes out in half an hour, and no other letter like it is planned. What should the writer do? *Choose one.*

- **A.** Write the two sentences by hand, and read the letter once more
- **B.** Ask Claude to write the whole letter again in a warmer tone
- **C.** Add a rule on tone to the project's instructions, and run it again
- **D.** Start a new chat from the same brief, and take the new draft

**9.** A learner writes the facts of an exam in a table. Claude says that one number is wrong, and quotes a sentence from the official page. The learner can't find that sentence on the page. What should they do with the number? *Choose one.*

- **A.** Ask Claude to look at the page once more
- **B.** Keep it if the page itself supports it
- **C.** Delete it, as the two sources don't agree
- **D.** Change it, and add Claude's quote as the source

**10.** Five managers of a hospital are writing next year's plan. For two weeks, all of them will change its parts, often on the same day. They want Claude's help with the wording. Which form fits this work? *Choose one.*

- **A.** A Word file that goes by email from one manager to the next
- **B.** An artifact that one manager changes with Claude, then shares
- **C.** A project in which each manager writes in a chat of their own
- **D.** A shared document that all five edit, with Claude's help

**11.** For three months, an AI Worker has drafted good replies to complaints. A team leader now wants it to decide about refunds too. What should the manager look at first? *Choose one.*

- **A.** Who answers for a refund decision that is wrong
- **B.** Which model would make the best refund decisions
- **C.** How many of the replies needed no correction
- **D.** How much time the team spends on refunds today

**12.** A canteen finds a mistake in its sheet on allergies, and takes it out of the folder of approved files. Two Claude projects still hold an uploaded copy. The corrected sheet will take a week. What should happen in the projects today? *Choose one.*

- **A.** Remove both copies, and ask a test question about allergies
- **B.** Keep both copies, and add a warning to the instructions
- **C.** Leave the projects, as the folder no longer holds the sheet
- **D.** Let Claude correct both copies from what it knows

**13.** A new clerk put a customer list into a private AI account. The company has a clear rule against this, and it is easy to follow. Nobody had told the clerk about it. The data owner has been informed. What should the team leader do next? *Choose one.*

- **A.** Send the rule to the whole team again, with a warning
- **B.** Add a step in which a colleague approves each upload
- **C.** Teach the clerk the rule with an example, and check later
- **D.** Ask the owner of the rule to write it in much stricter words

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** CCAO-F is for people whose organization is in the Partner Network, and Delta Loom isn't (constraint 2). PCAO-F Exam 2 earns Panaversity's certificate, which the owner accepts (constraint 1), and it needs no other exam first. (A) is a good first step for a person who wants to prepare slowly. But the owner pays for one exam only, and this one earns no certificate. (B) sounds like a way around the company's status. A private address can't be used to sign up, and the network rule stays. (D) is the owner's first wish, and right for a company in the network. Delta Loom is outside it. *Domain 4: Workflow Design and Integration. Read:* [The CCAO-F exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#the-ccao-f-exam)

**2. C.** Mariam got 51 of 58 answered questions right, and lost 12 because the time was over. The larger loss is speed, so that is what the evenings should train. (A) trains speed too, but Mariam now remembers these questions. A better score would not show that Mariam is faster on new ones. (B) is slow, and it gives most time to things that Mariam already knows. (D) is the usual best plan, but it aims at 7 wrong answers here. The 12 blank ones have another cause. *Domain 2: Output Evaluation and Quality Control. Read:* [Appendix E, "How do you share out the time?"](https://agentfactory.panaversity.org/appendices/exams/case-based-questions/#how-do-you-share-out-the-time)

**3. B.** The rounds were done with the lesson open, so 94 shows that Mariam can find an answer. In the sample exam, 9 of the 12 questions of Domain 6 stayed blank, so 25 shows the lost time. A short test on this domain, with the book closed and no clock, can show the rest. (A) would be the better sign if the lesson had been closed. An open lesson lifts the score. (C) is right when all the questions were answered. Here Mariam got 3 of 3 right, and the blank ones say nothing about what they know. (D) looks fair to both, but it mixes a score with help and a score with blanks. The result measures neither. *Domain 2: Output Evaluation and Quality Control. Read:* [Check that you are ready](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#check-that-you-are-ready)

**4. A.** Since Monday, the company allows a connector for test data (constraint 3), so Mariam can now do the task for real. Invented files give the full practice and keep customer data out. (B) saves an hour, but the guide lists this task, and Mariam hasn't done it yet. (C) is right while no connection is possible. Since Monday, one is allowed for test data. (D) is the closest to real work, but the orders hold customer data. Reading is enough to bring it into the app. *Domain 5: Configuration and Knowledge Management. Read:* [Practice in Claude, as the guide asks](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/#practice-in-claude-as-the-guide-asks)

**5. B, D.** The loading times and the fire rules are printed, and nobody can change them after 3 p.m. (constraint 1). A mistake in the other two parts can be corrected on the website after that. (A) is about money, so it looks urgent. But this part is only on the website, where a wrong price takes a minute to correct. (C) matters to visitors from abroad, but this part is only on the website. Radek can check it on Monday. *Domain 2: Output Evaluation and Quality Control. Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**6. B.** The fire rules must stand in the guide word for word (constraint 2). For this chapter, the brief must ask for a copy, because even a good new wording breaks the rule. (A) helps the reader, but the guide would then hold a second wording of the rules (constraint 2). (C) is a strong line when no approved English text exists. Here one does, and a new wording isn't allowed. (D) sets the voice of the text. It would still be Claude's text, and not the approved one. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**7. D.** The old turn stays in the long chat, so a new chat helps. But the 30 decisions live only in the old one. A note must carry them over, and Radek must read it first. (A) costs little, but two corrections have already failed. The old plan is still part of the conversation. (B) may carry some of the decisions, but Claude chooses what memory keeps. Radek can't count on all 30. (C) is the cleanest start when the files hold everything. Here the hall names and the other decisions would be lost. *Domain 3: Capability, Model, and Context Selection. Read:* [8.2 Context, memory and the case file](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/context-window/)

**8. A.** Two rounds changed little, and only two sentences are left. Now it is quicker to finish by hand than to improve the brief for a letter that is needed once. (B) changes the parts that are already good. A new version could also bring new mistakes into the facts. (C) is worth it for a kind of letter that comes back. This one is written once. (D) is right when an early wrong turn keeps coming back in a long chat. Here the facts are right, and a new draft must be checked from the start. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate, "Iterate, restart or change approach"](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/#iterate-restart-or-change-approach)

**9. B.** A quote that isn't on the page is no evidence. The page is the source, so it decides about the number. (A) may bring a better quote, but it leaves the decision with the one who made the mistake. The learner has the page open. (C) treats Claude as a second source. The only source here is the page, and it can settle the question. (D) trusts a sentence that nobody can find. A quote is worth something only when it stands in the source. *Domain 2: Output Evaluation and Quality Control. Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**10. D.** The work is one text with five writers at the same time. In a shared document, everybody sees the newest version, and Claude can still help. (A) works when people write one after the other. On a day with three writers, two of them would work on an old copy. (B) is right for a text that one person shapes and the others only read. Here one manager would have to type in the changes of four. (C) gives each manager the same background, but it leads to five versions of the plan. *Domain 3: Capability, Model, and Context Selection. Read:* [2.4 Choosing a surface and a model, "Add what the work needs"](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/#add-what-the-work-needs-and-choose-the-output-by-what-must-last)

**11. A.** Drafting a reply and deciding about money are two steps, and good work on one says little about the other. The first question is whether this decision belongs to a person who must answer for it. (B) comes later, if at all. A better model doesn't take over the responsibility for the decision. (C) shows how well it drafts replies. It doesn't show that it should decide about refunds. (D) shows how much the change could save. That matters only once it is clear that the step may move. *Domain 4: Workflow Design and Integration. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**12. A.** An uploaded copy doesn't change when the folder does. Both copies must go, and a test question shows whether an answer still uses the old sheet. (B) leaves a wrong sheet within reach. A warning is a request, and an allergy can be dangerous. (C) is right for a project that reads the folder itself. An uploaded copy stays until somebody removes it. (D) fills the gap with facts that nobody has approved. *Domain 5: Configuration and Knowledge Management. Read:* [10.3 Ownership, approval and takedown of knowledge, "How do you take knowledge down everywhere?"](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/ownership-and-takedown/#how-do-you-take-knowledge-down-everywhere)

**13. C.** The rule is clear and workable, and the clerk didn't know it. That is a gap in training, so the fix is to teach it and to see that it worked. (A) is quick, but one more message to all doesn't show that the clerk can use the rule at work. (B) fits a person who knows the rule and skips it. It slows everybody down, and it doesn't teach the clerk. (D) helps when a rule is unclear or out of date. This rule is clear, and it never reached the clerk. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 25 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after both sittings and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-25: know the exam` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/exam-facts.md`, checked against Appendix C
- [ ] `work/readiness.md` and `work/practice-in-claude.md`
- [ ] `work/patterns.md` and `work/words.md`, the third column filled in by you
- [ ] `work/basic-resit.png`, `work/sitting-1.png` and `work/missed.md`
- [ ] `work/baseline.md`, with your two weakest domains named and explained
- [ ] `work/prompts.md`: every prompt you wrote for this step
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** every correction to `exam-facts.md` found on the Appendix C page, `readiness.md` checked at its edges, and every quoted line in `practice-in-claude.md` found in its file
- [ ] `NOTES.md`: both sample exam scores by domain, compared with step 12, and your two weakest domains
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/)
- [PCAO-F Basic Concepts sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/basic-sample-exam/) and [PCAO-F sample exam](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/sample-exam/)
- Anthropic's [Claude Certified Associate: Foundations exam guide, version 1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- This bootcamp's [CCAO-F skills map](../docs/ccao-f-skills-map.md)

---

[← Step 24: Capstone: A Delegated Job You Can Prove](../step-24-capstone/) · [Roadmap](../README.md#roadmap) · [Step 26: Revise Your Weak Domains →](../step-26-revise-weak-domains/)
