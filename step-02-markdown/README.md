# Step 02: Markdown: One Page, Checked

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 02` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Learn the simple language AI reads and writes. You turn Copperleaf's credit policy into one Markdown page, prove it matches the policy, and teach your Worker to write every summary that way.

> 🍃 **Copperleaf's ask:** Copperleaf's **credit policy** (its rules for customers who buy now and pay later) is a long document that few people read to the end. Your manager, Rosa, wants a one-page version the team and the AI can both use, and proof that it says what the full policy says.

> ⏱️ **About 2 to 2½ hours**, including the reading. Good places to pause: after instruction 2 and after instruction 4. Your files stay in your folder.

> ⭐ **Core path: about 1 hour.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and do everything else. Read [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 2.** In class: instructions 1 to 3. At home: instructions 4 to 6, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 2 workspace](../docs/classes/class-02.md); [how the semester edition works](../docs/semester-edition.md)).

> 🚀 **On the fast track?** Do the Check yourself round first. If you score 80 percent or better in every domain, do only instructions 1, 2, 3, 5 and 6, and write `Fast track` and your scores at the top of `NOTES.md` ([how the fast track works](../README.md#fast-track-for-experienced-professionals)).

> 🎯 **The AI skill in this step:** reading and writing Markdown, the plain format AI reads and writes best, and checking an AI summary rule by rule against its source. Copperleaf is only the material you practise on.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/): the marks for headings, lists and tables.
- [0.2.2 What comes back](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/): reading the Markdown the AI writes.
- [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/): checking a page line by line against its source.
- [0.2.4 Keep a page as a file in your app](https://agentfactory.panaversity.org/how-ai-works/markdown/both-ai-vendors/): saving the page as a file.
- [Lab 0.2: One page, checked](https://agentfactory.panaversity.org/how-ai-works/markdown/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

You opened a Markdown file, the credit policy, in [Step 00](../step-00-readiness-check/README.md#2-working-with-your-projects-coordinator) and saw in Step 01 that a sure answer can be wrong. New here: the same reply looks different wherever you paste it, so you ask for the shape the reader needs. And a neat page can still drop a condition or carry an old rule, so every line names its section, and you check it.

## What you will learn

- How Markdown looks in the app, in a plain text editor and in an email.
- How to change a page's shape without changing its facts.
- How to check a summary against its source quickly, and spot what it left out.
- How to use a page as an AI's only source.

## What you will make

- `work/credit-policy-summary.md`: the one-page summary, each rule marked with its section.
- `work/policy-check.md`: each bullet with its section, exact quote, Claude's flag and your verdict, plus the rules the page left out.
- Optional: `work/chatgpt-summary.md`, ChatGPT's page, compared with yours.
- `NOTES.md`: your answers, recorded by Claude as you give them.
- Your Worker's second rule, in your project instructions.

## Key concepts

- **Markdown:** plain text with a few marks: `#` headings, `-` lists, `**bold**`, `|` tables. *Typed notes on how text should look.*
- **Rendered:** shown as a neat page by the app; a plain text box shows the marks. *The printed page, not the draft.*
- **Code block:** text shown exactly as typed, marks and all. *A glass case: nothing inside gets formatted.*
- **Source mark:** the section a rule came from, written after it, such as "(4.1)". *A footnote pointing to the rule.*
- **Superseded rule:** a replaced rule that must not be used; Copperleaf lists its old rules in Appendix A. *An old rule kept on file.*
- **Line-by-line check:** marking each line of a copy right or wrong against its source. *Ticking a copy against the original.*

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

**1. Same facts, two shapes.** The main chat can't write files, so this starts one thread for the whole step. In your project's main chat, paste:

```text
In a new thread called Step 02 page: I'm doing Step 02; do all its work in this thread, and never commit or push. Show the five largest payments in copperleaf/payments-week-44.csv as a Markdown table (payer, amount, reference), then the same table in a code block, then as a plain list Ben could paste into an email. Show only those five, and say nothing about the rest of the file.
```

Copy the code block (its copy button) into a plain text editor (Notepad on Windows, or TextEdit set to plain text with **Format → Make Plain Text** on a Mac): you see the `|` marks. Select the first table on screen and paste it into a new email: you see a table. Do all three versions show the same five payers and amounts? The shape may change; the facts must not. Then check they really are the five largest: open `copperleaf/payments-week-44.csv` in your spreadsheet app and sort the **amount** column, largest first.

From here on, paste each prompt in the **Step 02 page** thread (open it from the Overview pane) unless an instruction says otherwise.

**2. Turn the policy into one page.** The prompt is a short specification: one line for each thing the page must have, so each line becomes a tick on the finished page ([0.2.3](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)). Paste:

```text
Read copperleaf/policies/credit-and-collections-policy.md.
Write step-02-markdown/work/credit-policy-summary.md: one page, no more than 25 bullets.
- a title, then one line with the version, effective date and owner
- a ## heading per topic
- one rule per bullet, ending with its section, such as (4.1)
- every number and every "or" exactly as written
- only the rules in force today
```

Open the file and look at its shape: the title, the version line, a `##` heading per topic, and a section mark at the end of every bullet. A page of 25 bullets can't carry every line of an 11-section policy, so some rules will be left out. Instruction 3 shows you the ones that matter.

**3. Let Claude check, then give every row your verdict.** Paste:

```text
Check step-02-markdown/work/credit-policy-summary.md against copperleaf/policies/credit-and-collections-policy.md.
Write step-02-markdown/work/policy-check.md:
- a table with #, Bullet, Section, Exact quote, Claude's flag, My verdict
- Claude's flag: Yes, or No and what is wrong
- leave My verdict empty; never fill it yourself
- below the table, the 3 most important rules in force that the page leaves out
```

Claude's flag is a pointer, not a check: it can miss a mistake, or flag a line that is right. Give every row your verdict, starting with the rows flagged No, using the quickest check that fits:

- **The four rules that changed in version 4.0** (payment terms, hold trigger, where limits come from, the Finance Manager's credit-note limit): Appendix A names them, but its right-hand column is a short version, so check each against the section it cites. No bullet may use or cite an Appendix A rule.
- **Who approves what:** match section 11's table.
- **Already checked:** the hold rule, checked in Step 01. Compare the numbers and both halves of the rule; write "checked in Step 01".
- **Every other row:** open the policy in your fork on GitHub, press Ctrl+F (Cmd+F on a Mac) and search 3 or 4 words from the middle of the quote (bold marks can stop a longer search). Is it in the section named? Does the bullet say all the line says, and nothing more?
- **Left out:** read the 3 left-out rules. Does the finance team need each one on the page?

Then type your verdicts in one line, and Claude writes them in your words, for example: `Verdicts: 1 and 2 yes, section 11; 3 drops "or 10 percent over the limit"; 4 to 9 yes, section 11; …`. Claude's quote is evidence; your verdict is the check.

**4. Fix what you found.** Paste, with your own findings in place of the brackets:

```text
Fix the page for each row I marked wrong, from the policy: [their numbers]. Add these left-out rules: [the ones the team needs]. Show each old and new line with its quote, and update policy-check.md.
```

Open the page again: each fixed line should match its quote, and each added rule should end with its section. Find each new quote once and give it your verdict. A page a little over 25 bullets is fine, if the extra lines are rules the team needs.

**5. Use the page alone.** Open a new [incognito chat](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary) (if one is open, close it with the **X** at the top right, then click the ghost icon). It keeps connectors and web search on, so the prompt rules them out. Attach only `credit-policy-summary.md` and ask:

```text
Use only the attached page. No tools, connectors or web search.
Answer each with its section mark:
1. When is an account put on hold?
2. Who can approve a credit note of 1,800?
3. What are the payment terms?
```

Compare each answer with your checked rows, not the policy. Does any answer add something the page doesn't say?

**6. Answer Rosa, keep a rule, and reflect.** First do the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-02-markdown/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. What the payments table looked like in the text editor and in the email.
2. The page-only chat's three answers, and whether each matched my checked rows.
3. My reply to Rosa: is the page ready, and what is the proof?
4. My Check yourself score in each domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
Then suggest one line for our project instructions that makes this step's check automatic. Show it; don't add it.
```

Expect something like "When you summarise rules, end each line with its section, and use only the rules in force."

Now see what the rule changes. In your project's main chat, send `In a new thread that sees only this message: From Copperleaf's credit policy, give Ben a three-line summary of who can approve credit notes and write-offs.` ([a fresh thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)). Open that thread and read its own reply: does each line end with its section and give today's limits (2,500, not the old 1,000)? Add the line to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)), your Worker's second rule, and send the same message again. Compare the two replies: the second should carry both on its own. You started with a policy nobody reads; you end with a page you have proved and a Worker that writes summaries you can check.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In ChatGPT (a project, or a new chat), attach the policy, paste instruction 2's prompt, and ask for the file to download. Save it as `work/chatgpt-summary.md`.
2. Your Claude page is checked, so check only the differences. In your Step 02 page thread, paste:

   ```text
   Compare step-02-markdown/work/chatgpt-summary.md with my checked credit-policy-summary.md. Add a "ChatGPT" section to policy-check.md listing only the rules where they differ (a number, a condition, a section, or a rule one left out), each with the policy's exact quote and an empty My verdict.
   ```

3. Find each quote and give your verdicts, as in instruction 3.
4. In instruction 6, end your reply to Rosa with which app's page needed more fixes.

## Check it

Most of these are in your check table, so this is one read of `work/policy-check.md`.

- [ ] **Every row has your verdict** and how you know: the section it cites, section 11, Step 01, or the quote you found. Claude's flag is never the verdict.
- [ ] **No superseded rule.** The four changed rules match the sections they cite (payment terms are 30 days), and no bullet uses or cites an Appendix A rule.
- [ ] **Every condition is whole.** Both halves of the hold rule in 4.1 are there.
- [ ] **Nothing needed is left out.** You read the 3 left-out rules, and the ones the team needs are on the page with their sections.
- [ ] **One page:** no more than 25 bullets (plus any left-out rules you added), with the version, effective date and owner at the top.
- [ ] **The five payments are the five largest.** You sorted the amount column yourself.
- [ ] **It works alone.** The three page-only answers match your checked rows and add nothing.
- [ ] **The rule works.** After you added it, the fresh thread's summary for Ben (read in the thread) came back with sections and today's limits, unasked, and you can say what changed from the reply before the rule.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

Instruction 1, the five largest payments in week 44: Westgate College Catering **2,838.61** (reference INV-4256 INV-4197), Northfield Canteen Services **1,946.95** (INV-4248), Tall Pines Lodge **1,678.28** (INV-4259), Greenway Office Cafés **1,637.58** (INV-4255), Maple Court Care Home **1,536.39** (INV-4226).

The rules your summary must carry, as version 4.0 states them:

- Terms **30 days** (45 days was the old rule, before 1 March 2026).
- The Finance Manager sets limits up to **10,000**, the Owner above, and the only valid limits are those in the customer list.
- Hold at **more than 60 days** overdue **or** more than **10 percent** over the limit.
- Reminders at **7, 21, 35, 45 and 60** days.
- Disputes logged within **2 working days**.
- Credit notes up to **500** by the Credit Controller, **2,500** by the Finance Manager, the Owner above (so 1,800 is the Finance Manager's).
- Write-offs up to **250** by the Finance Manager, the Owner above.
- Unmatched money followed up within **5 working days**.
- Bank-detail changes need a phone call-back on the number on file and the Finance Manager's approval.

The usual mistakes are dropping "or 10 percent over the limit", quoting an Appendix A figure as current, and, on a 25-bullet page, leaving out one of the rules above (the dispute days, the 5 working days or the bank call-back). Claude's left-out list differs from run to run: judge it against the list above.

</details>

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-at-work/practice/step-02.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 **Practice in the CCAO-F 1.1 style.** Ten questions, written like the exam's: each says how many answers to choose. The first five are on one shared case: read the case, and look for the fact or the constraint that decides each question. The other five stand alone. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 02 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all ten on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 02.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 02.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. They were renewed on 27 December 2026, so if you answered them before that day, answer them again. If you miss one, read the section it names.

#### Case 1: Skis, boots and bikes

> Zuzana leads the counter of Sneh a Pedál, a shop in Slovakia that rents out skis in winter and bikes in summer. The owner's rules are nine pages long. A sheet of 1 December has new deposits. It replaces section 3, but the nine pages were never changed.
>
> From the nine pages, Claude made one page in Markdown, which is plain text with marks such as ## for a heading. Each rule on it ends with its section number, such as (3.2). Zuzana keeps the page as a file, and is checking it now.
>
> The staff will read a copy at the till, the computer where customers pay. It has a box for notes, which shows plain text only.
>
> **Constraints**
>
> 1. Six new people start on Saturday, for the winter only. The bikes stay locked away until April.
> 2. The new people get this one page. For anything that isn't on it, they phone Zuzana.

**1.** Zuzana asks Claude for the copy that the staff will read. Which form should they ask for? *Choose one.*

- **A.** A table, with one row for each of the rules
- **B.** A web page, with the fees in bold letters
- **C.** Markdown, with a heading for each topic
- **D.** Short lines, with no marks and no table

**2.** Zuzana asks Claude which important rules the page leaves out. This is the answer, with the most important rule first.

```text
1. A lost bike costs 400 euros. (7.2)
2. A child gets a bike only with a parent. (7.5)
3. Skis that come back after 6 p.m. cost one more day. (4.6)
```

What should Zuzana add to the page now? *Choose one.*

- **A.** None of them, to keep it short
- **B.** Rule 7.2, the first in the list
- **C.** All of the three rules in the list
- **D.** Rule 4.6, but not 7.2 or 7.5

**3.** Zuzana looks at one line again: "The deposit for skis is 60 euros (3.2)." Section 3.2 has exactly these words. What should Zuzana note about the line? *Choose one.*

- **A.** "Open. Ask the owner which deposit is meant."
- **B.** "Right. It says the same as section 3.2."
- **C.** "Wrong. This deposit is no longer in force."
- **D.** "Right, but add the date of the nine pages."

**4.** In January, the owner raises the fee for lost ski poles. The staff must see the new fee at the till. What should Zuzana change first? *Choose one.*

- **A.** The text at the till, as the staff read it there
- **B.** The Markdown file, and then the copy at the till
- **C.** Claude's instructions, with the new fee in them
- **D.** The nine pages, and then let Claude make a new page

**5.** Zuzana also wants the new people to be able to ask Claude, with only this page attached. In a test, Zuzana asks: "May I change skis for a snowboard?" Claude says, "Yes, once a day." The page doesn't say this. What should Zuzana change in the request that the staff will use? *Choose one.*

- **A.** Attach the nine pages too, and ask for the section
- **B.** Add: "If the page doesn't say it, answer: phone Zuzana."
- **C.** Add: "Search the web for what is usual in ski shops."
- **D.** Add: "Think about it carefully before you answer."

#### Single questions

**6.** A hostel has 14 pages of house rules. Its manager asks Claude for one page, and wants to check it against the 14 pages in a few minutes. Which two lines in the request help with this check? *Choose two.*

- **A.** "End each rule with its section number."
- **B.** "Copy each number and each condition exactly."
- **C.** "Say at the end how sure you are of the page."
- **D.** "Put each rule in simpler words for guests."

**7.** Claude made a one-page summary of a hospital kitchen's staff handbook. One line says, "Order new shoes by the 10th (5.1)." Another says, "Order new shoes by the 15th (5.4)." What should the kitchen's manager do? *Choose one.*

- **A.** Read sections 5.1 and 5.4 in the handbook
- **B.** Ask Claude to compare the lines and pick one
- **C.** Keep the 10th, as it is safe in both cases
- **D.** Keep the 15th, as it stands later in the book

**8.** A language school checks a summary against its rules.

```text
Rules, 6.2:  A student gets the money back if the school cancels
             the class, or if the student is ill and has a doctor's note.
Summary:     Money back if the school cancels the class (6.2)
```

What should the school note about the summary's line? *Choose one.*

- **A.** "Right. The section number leads to the rule."
- **B.** "Wrong. It doesn't use the school's words."
- **C.** "Right. What it says is true, and it's short."
- **D.** "Wrong. Half of the rule is missing."

**9.** A cleaner's plan for 40 rooms is a wide table in a spreadsheet. The office gave Claude a screenshot of it, with very small print. Three room numbers came back wrong. What helps most? *Choose one.*

- **A.** Give Claude the table itself, as rows of text
- **B.** Give Claude two larger screenshots of it
- **C.** Ask Claude to read the picture twice
- **D.** Choose a stronger model for the picture

**10.** The five people of a flower shop's office share a Claude project. The owner has approved a one-page summary of the delivery rules. All five should use the same text, in every new chat. How should the office keep it? *Choose one.*

- **A.** As a saved prompt, so that each person can make it
- **B.** As a file in the project, with its source and date
- **C.** As the chat in which the page was made, for all to open
- **D.** As a note in Claude's memory, which one person adds

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. D.** The box at the till shows plain text only. Marks such as ## and | would stand between the words, so short plain lines are easier to read there. (A) is good for comparing fees on a screen. In the box, the columns would not line up. (B) is easy to read on a screen, but the box can't show a web page. (C) is right for an app that turns the marks into a neat page, or for an AI. The box would show the marks. *Domain 1: Task Definition and Prompting. Read:* [0.2.2 What comes back, "What do you get when you copy a reply?"](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/#what-do-you-get-when-you-copy-a-reply)

**2. D.** The new people work in winter only, and the bikes are locked away (constraint 1). They need the rule about late skis, and the two bike rules can wait until April. (A) keeps the page short. But skis come back late all winter, and each time the staff would have to phone. (B) follows Claude's order. But Claude ranked the rules without knowing what the staff will do this winter. (C) leaves nothing out, but nobody can use two of the rules before April. They only make the page longer. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, start to finish, "What does the brief say?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/#what-does-the-brief-say)

**3. C.** The line is a true copy of a rule that is no longer in force. The sheet of 1 December has replaced section 3. (A) is right when nothing settles the matter. Here the sheet settles it. (B) is how a line is usually checked. It works only when the source itself is still in force. (D) tells the staff how old the rule is, but they would still ask for the old deposit. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check, "What does one morning with the notes look like?"](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/#what-does-one-morning-with-the-notes-look-like)

**4. B.** The till's text is only a copy of the page. When the page is changed first and the copy is made again, both say the same thing. (A) is the fastest way. But the page would keep the old fee, and the next copy would bring it back. (C) helps Claude in new chats. The staff read the till, and nothing would change there. (D) sounds thorough. But the nine pages still have the old deposits, so a new page would bring them back. *Domain 5: Configuration and Knowledge Management. Read:* [0.2.2 What comes back, "When a fact changes, which file do you change?"](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/#when-a-fact-changes-which-file-do-you-change)

**5. B.** The page is the only source for the new people, and they phone for the rest (constraint 2). The request should let Claude say that the page is silent. (A) gives Claude more to look in, and often that is best. But the nine pages still have the old deposits. (C) finds the habits of other shops. A guess would only get a better sound. (D) gives Claude more time, but no rule about snowboards. The answer would still be a guess about this shop. *Domain 1: Task Definition and Prompting. Read:* [0.2.1 Markdown going in, "Does a neat page make the answer right?"](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/#does-a-neat-page-make-the-answer-right)

**6. A, B.** The section number shows where to look. The exact numbers and conditions can then be compared word for word. (C) gives a feeling about the whole page. It doesn't show which line to doubt. (D) is kind to the guests, but new words make each line harder to compare with its source. *Domain 1: Task Definition and Prompting. Read:* [0.2.1 Markdown going in, "Which shape fits your notes?"](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/#which-shape-fits-your-notes-and-what-does-each-one-let-you-check)

**7. A.** Both lines name their section, so the manager can look at the source. It may show that one rule was replaced, or that the two are for different people. (B) is quick, but Claude's pick is one more answer to check. The handbook has to settle it. (C) avoids a late order. But the page would then give a rule that may not be in force. (D) chooses the 15th only because it comes later in the book. A later section isn't always a newer rule. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

**8. D.** The rule has two reasons for getting the money back, and the line gives one. A student who is ill would be told that there is no money back. (A) helps the reader who looks the rule up. Most people will read only the summary, and miss the second reason. (B) asks too much. A summary may use shorter words, as long as the rule stays the same. (C) checks only that the line says nothing false. A copy must also keep each condition of the rule. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.2 What comes back, "When a fact changes, which file do you change?"](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/#when-a-fact-changes-which-file-do-you-change)

**9. A.** Small print in a picture is hard for a model to read. In a text table, Claude gets each number as text, in its own row and column. (B) is a good way when only a picture exists. Here the spreadsheet exists, so nothing has to be read from a picture. (C) may find a slip, but the print stays as small as before. (D) may read a little better, but it still has to read small print that the office could give as text. *Domain 3: Capability, Model, and Context Selection. Read:* [0.1.2 Why it behaves the way it does, "What are tokens, and what do they measure?"](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/#what-are-tokens-and-what-do-they-measure)

**10. B.** A file in the shared project keeps one approved text, and each chat there can read it. The source and the date show later if it is still in force. (A) is handy for a page that changes each week. But each run can give other words, and nobody has approved them. (C) is easy to find, but it also holds the older drafts. A new chat doesn't start with that text. (D) helps with small facts. A note can shorten the page, and the approved words must stay as they are. *Domain 5: Configuration and Knowledge Management. Read:* [Work in a project, "What is in a project?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#what-is-in-a-project)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 02 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-02: one-page policy, checked` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/credit-policy-summary.md`, each rule marked with its section
- [ ] `work/policy-check.md`, every row with Claude's flag and your verdict and how you know, and the left-out rules
- [ ] Optional: `work/chatgpt-summary.md`, with its differences checked in `policy-check.md`
- [ ] **Checked:** every bullet compared with the policy by you, the page fixed, the five payments sorted, and no Appendix A rule used
- [ ] Your project instructions have the new line: summaries end each line with its section and use only the rules in force
- [ ] `NOTES.md`: the page-only test, your reply to Rosa, and how the two apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 0.2: Markdown](https://agentfactory.panaversity.org/how-ai-works/markdown/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 11 and Appendix A

---

[← Step 01: What AI Actually Is](../step-01-what-ai-actually-is/) · [Roadmap](../README.md#roadmap) · [Step 03: Your First Whole Job →](../step-03-first-whole-job/)
