# Step 10: Markdown: One Page, Checked

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Learn the simple language AI reads and writes. You turn Copperleaf's long credit and collections policy into a clean one-page Markdown summary, mark every rule with the policy section it came from, check each one line by line, and keep the page as a file the team can use.

> 🍃 **Copperleaf's ask:** Copperleaf's credit policy is a long document that few people read to the end. Rosa wants a one-page version the team and the AI can both use, and proof that it says what the full policy says.

> ⏱️ **About 3 to 4 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> 🚀 **On the fast track?** Do the Check yourself round first. If you score 80 percent or better in every domain, do only instructions 1, 4, 5 and 7, and write `Fast track` and your scores at the top of `NOTES.md` ([how the fast track works](../README.md#fast-track-for-experienced-professionals)).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/): the marks for headings, lists and tables.
- [0.2.2 What comes back](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/): reading the Markdown the AI writes.
- [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/): checking a page line by line against its source.
- [0.2.4 Keep a page as a file in your app](https://agentfactory.panaversity.org/how-ai-works/markdown/both-ai-vendors/): saving the page as a file.
- [Lab 0.2: One page, checked](https://agentfactory.panaversity.org/how-ai-works/markdown/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Every AI reply is Markdown: plain text with a few marks, like `#` for a heading, `-` for a list item and `|` for a table. The app turns the marks into a neat page. That matters for two reasons. First, the marks show the model the shape of what you give it, so a policy written as Markdown, with headings and numbered rules, is easier for it to use correctly. Second, **a neat page is only as right as its lines**. A summary that looks clean can still drop a condition, change a number or quote a rule that was replaced.

Copperleaf's policy has a trap for summaries: Appendix A lists the old rules, so a careless summary can pick up a superseded number. A summary in which every line names its section is one you can check, and one the AI can be held to.

## What you will learn

- The handful of Markdown marks you need: headings, lists, bold, tables and links.
- How the same Markdown looks in an app and in a plain text box.
- How to ask for a copy in the shape its next reader needs.
- How to check a summary line by line against its source.
- How to keep a page as a `.md` file and use it in a new chat.

## What you will make

- `work/credit-policy-summary.md`: the one-page summary, each rule marked with the policy section it came from
- `work/policy-check.md`: your line-by-line check, and anything you corrected
- Optional: `work/chatgpt-summary.md`, ChatGPT's summary, checked the same way
- `NOTES.md`: what you learned about Markdown, and how the summary did in a new chat

## Key concepts

- **Markdown:** plain text with a few marks for a page's shape: `#` headings, `-` lists, `**bold**`, `|` tables.
- **Rendered:** shown as a neat page by the app. The same text in a plain box shows the marks.
- **Source mark:** the policy section a rule came from, written next to it, such as "(4.1)".
- **Superseded rule:** a rule that has been replaced and must not be used; Copperleaf lists them in Appendix A.
- **Line-by-line check:** comparing each line of a copy with its source, one at a time, and marking it confirmed or wrong.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork, pull in GitHub Desktop, and open your Claude project's main chat for this step.

**2. See the marks.** Paste:

```text
I'm doing Step 10 of the bootcamp. Show me last week's five largest payments from copperleaf/payments-week-44.csv as a Markdown table, with payer, amount and reference. Then show me the same table again inside a code block, so I can see the marks.
```

Copy the first table and paste it into a plain text editor (TextEdit set to plain text, or Notepad). You see the `|` marks. Paste it into a Word or Google document, and you may see a table or a mess. That is the difference between Markdown and what the app shows you.

**3. Ask for the shape the next reader needs.** Paste:

```text
Now give me the same five payments as a simple list Ben could paste into an email, with no table.
```

Notice that the facts must stay the same when the shape changes.

**4. Turn the policy into one page.** Paste:

```text
Read copperleaf/policies/credit-and-collections-policy.md (version 4.0). Write a one-page Markdown summary for Copperleaf's finance team and for AI tools, saved as step-10-markdown/work/credit-policy-summary.md.

Use: a title; one line saying the policy version, effective date and owner; then a heading for each topic (payment terms, credit limits, holds, reminders, disputes and credit notes, write-offs, unmatched payments and refunds, bank-detail changes, AI use, who approves what). Under each, short bullet points, one rule per bullet, each ending with its section in brackets, such as "(4.1)". Every number and every "or" condition must be exactly as the policy says. Do not use anything from Appendix A, which lists superseded rules. Keep it to one page.

Don't change the policy. Never commit or push.
```

**5. Check each rule against the policy.** Open the summary and the policy side by side. Then paste:

```text
Make step-10-markdown/work/policy-check.md: a table with one row for every bullet in the summary, with the columns: Bullet, Section cited, What the policy says there (quote it), Match? Leave the Match? column empty for me.
```

Now fill in **Match?** yourself for every row (*yes*, or what is wrong), reading the quoted line and, for anything that looks off, the policy itself. Don't trust the quote column without looking: the quotes are the AI's too.

**6. Fix it, and see its marks.** For each row that isn't a match, ask Claude to fix that bullet only, naming the row. Then open `credit-policy-summary.md` in a plain text editor and look at its marks. Is every heading a `#` line, and every rule a `-` line?

**7. Use the page in a new chat.** Start a fresh ordinary chat, attach only `credit-policy-summary.md`, and ask three questions: `When is an account put on hold?`, `Who can approve a credit note of 1,800?` and `What are the payment terms?` Check each answer against the full policy. Write the results in `NOTES.md`.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach the policy and paste the prompt from instruction 4, asking for the file to download. Save it as `work/chatgpt-summary.md`.
2. Check it line by line in the same way, adding a "ChatGPT" section to `work/policy-check.md`.
3. In `NOTES.md`, compare: did either summary drop a condition, change a number or use a superseded rule?

## Check it

- [ ] **Every bullet is checked by you.** Every row of `policy-check.md` has your own Match? entry.
- [ ] **No superseded rule.** Nothing in the summary comes from Appendix A. Check the payment terms, the hold trigger, where credit limits come from, and the Finance Manager's credit-note limit especially.
- [ ] **Every condition is whole.** Both halves of the hold rule in 4.1 are there.
- [ ] **One page,** with the version, effective date and owner at the top.
- [ ] **It works in a new chat.** The three answers in instruction 7 match the full policy.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

The rules your summary must carry, as version 4.0 states them: terms **30 days** (45 days was the old rule, before 1 March 2026); the Finance Manager sets limits up to **10,000**, the Owner above; hold at **more than 60 days** overdue **or** more than **10 percent** over the limit; reminders at **7, 21, 35, 45 and 60** days; disputes logged within **2 working days**; credit notes up to **500** by the Credit Controller, **2,500** by the Finance Manager, the Owner above (so 1,800 is the Finance Manager's); write-offs up to **250** by the Finance Manager, the Owner above; unmatched money followed up within **5 working days**; bank-detail changes need a phone call-back on the number on file and the Finance Manager's approval. The usual mistakes are dropping "or 10 percent over the limit" and quoting an Appendix A figure as current.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Ten short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all ten against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** Claude turns a 12-page HR policy into a one-page Markdown summary of the leave rules. Before the team uses it, what is the best check? *Choose one.*

- **A.** Check that the headings render nicely
- **B.** Read it once to see if it sounds right
- **C.** Ask Claude if it left anything out
- **D.** Compare each line with the policy section it came from, marking each confirmed or wrong

**2.** A summary of travel rules includes a meal allowance that the policy replaced last year. How could the summary have made this easy to spot? *Choose one.*

- **A.** By using bold for every rule
- **B.** By making it shorter
- **C.** By writing the source section next to each rule, so a reader can check it is current
- **D.** By using a table instead of a list

**3.** A project manager wants Claude's checklist to come back so it can be pasted into the team's wiki with headings and a table intact. What should the request specify? *Choose one.*

- **A.** An image of the checklist
- **B.** Plain text with no structure
- **C.** Nothing; Claude decides
- **D.** Markdown, with headings, a bulleted list and a table

**4.** A team wants an approved summary page to be the one version everyone uses. What should they do with it? *Choose one.*

- **A.** Ask each person to regenerate it
- **B.** Paste it into memory
- **C.** Leave it in a chat thread
- **D.** Save it as a file in the project, with its source and date, so everyone works from the same copy

**5.** A manager pastes a Claude summary into an email and sees # and ** symbols everywhere. What happened? *Choose one.*

- **A.** The Markdown wasn't rendered in the email; paste it where Markdown renders or ask for plain text
- **B.** Claude made errors
- **C.** The file is corrupt
- **D.** The email is broken

**6.** A team wants a policy summary they can check rule by rule. Which request is best? *Choose one.*

- **A.** "Summarise the policy."
- **B.** "Make it short."
- **C.** "List each rule as a bullet with its section number in brackets, and leave out any rule marked superseded."
- **D.** "Make it pretty."

**7.** Which TWO help a reviewer check a summary page against its source quickly? *Choose two.*

- **A.** Colourful emojis
- **B.** A clear status for each line after checking: confirmed or wrong
- **C.** Longer sentences
- **D.** A source section next to each line

**8.** A summary table has one row per rule. Two rows contradict each other. What should the reviewer do? *Choose one.*

- **A.** Ask Claude to choose
- **B.** Delete the table
- **C.** Keep both
- **D.** Check both against the source policy and keep only the current rule

**9.** Why give Claude a reference document in Markdown rather than as a screenshot? *Choose one.*

- **A.** Markdown is shorter
- **B.** Markdown is text Claude reads directly, with structure it can follow and quote
- **C.** Screenshots are always blurry
- **D.** Screenshots are illegal

**10.** A rule in the summary was replaced last year, and the replacement is listed in the policy's appendix. What should the page do? *Choose one.*

- **A.** Use only the current rule, and never include superseded ones
- **B.** Remove the topic
- **C.** Include both and let readers choose
- **D.** Keep the old rule

### Answers

<details>
<summary>Open the answers only after you have answered all ten</summary>

**1. D.** A line-by-line check against the source is how a copy is verified. Sounding right (B), Claude's own view (C) and formatting (A) aren't checks of content. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

**2. C.** A source mark on each rule lets a reader trace and check it, including against a list of superseded rules. Formatting choices (A, D) and length (B) don't. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

**3. D.** Specify the format the next reader needs; Markdown keeps structure when pasted. Images (A) and plain text (B) lose it. *Domain 1: Task Definition and Prompting. Read:* [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/)

**4. D.** Keep the page as a file in a known place. Chats (C) scatter it, regenerating (A) creates different versions, and memory (B) isn't a document store. *Domain 5: Configuration and Knowledge Management. Read:* [0.2.4 Keep a page as a file in your app](https://agentfactory.panaversity.org/how-ai-works/markdown/both-ai-vendors/)

**5. A.** Markdown shows its marks where it isn't rendered. Ask for the format the destination needs. *Domain 1: Task Definition and Prompting. Read:* [0.2.2 What comes back](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/)

**6. C.** Asking for source marks and excluding superseded rules makes the copy checkable. *Domain 1: Task Definition and Prompting. Read:* [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/)

**7. B, D.** Source marks and a per-line status make checking fast. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

**8. D.** Go back to the source; don't let the AI pick. *Domain 2: Output Evaluation and Quality Control. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

**9. B.** Text with structure is easier to read, follow and quote back accurately. *Domain 3: Capability, Model, and Context Selection. Read:* [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/)

**10. A.** Superseded rules must not be used. *Domain 5: Configuration and Knowledge Management. Read:* [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)

</details>


## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-10: one-page policy, checked` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-10-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/credit-policy-summary.md`, each rule marked with its section
- [ ] `work/policy-check.md`, every row checked by you
- [ ] Optional: `work/chatgpt-summary.md`, checked the same way
- [ ] **Checked:** every bullet compared with the policy by you, and no Appendix A rule used
- [ ] `NOTES.md`: the new-chat test, and how the two apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-10-done` and pushed

## References

- [Chapter 0.2: Markdown](https://agentfactory.panaversity.org/how-ai-works/markdown/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 09: What AI Actually Is](../step-09-what-ai-actually-is/) · [Roadmap](../README.md#roadmap) · [Step 11: AI Fluency: The 4Ds →](../step-11-ai-fluency/)
