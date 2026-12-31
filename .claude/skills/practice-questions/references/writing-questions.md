# Writing new questions

Use this when the learner asks for more practice questions or a new mock. You write the whole set and its key **before** the learner sees any of it, save both, and run `validate` until it passes. The verdicts then come from the saved key, never from a judgement made after the learner answers.

## Where to save

- **More questions for a step:** `step-NN-<name>/work/extra/set-N/questions.md` and `answers.md` (the next free N).
- **A new mock:** `step-27-timed-practice/work/mock-c/` (then `mock-d/`, and so on), with `questions.md` and `answers.md`. Its sitting answers go in the same folder.

## What to write about

**Never ask the learner what to cover.** The scope is already set:

- **A step's set** covers only that step's topics: the book sections its **Learn first** section (and its ⭐ must-read note) tells the learner to read, and its **What you will learn** and **Key concepts**. Take each right answer from what those sections say, and link the section in the answer's **Read:** link.
- **A mock** covers the syllabus of the PCAO-F and CCAO-F exams: the six CCAO-F 1.1 domains and their 21 skills (`docs/ccao-f-skills-map.md`) and the PCAO-F topics in the book's [Appendix C](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/), each question linked to the book lesson that teaches it (lesson links from the step READMEs).

- **For a step:** only that step's topics: its **What you will learn**, **Key concepts** and the lessons its README links (in **Learn first** and in its existing answers' **Read:** links). Test the ideas the existing questions cover least, and never copy or lightly reword an existing question.
- **For a mock:** 70 questions in the CCAO-F 1.1 blueprint's counts: Domain 1: 11, Domain 2: 14, Domain 3: 10, Domain 4: 13, Domain 5: 10, Domain 6: 12, covering all 21 skills listed in `docs/ccao-f-skills-map.md` and the PCAO-F topics, in mixed order. About one in five asks for two answers.
- **The ask (number of questions):** 10 by default for a step, or what the learner asks for, up to 20 a set.

## The questions file

Open with these lines, then the questions:

```markdown
# Extra practice questions: step NN, set N        (or: # Generated Mock C)

> 🤖 Claude-written on <date> for extra practice. Its keys haven't been checked by an expert: if one looks wrong, check the lesson it names.
```

Each question:

```markdown
**N.** <a short work scenario, then the question> *Choose one.*

- **A.** <option>
- **B.** <option>
- **C.** <option>
- **D.** <option>
```

### Questions that share a case

The Claude exams can also ask several questions on one longer case. Write about half of a set this way when it has eight questions or more, and the rest as single questions. Put the cases first:

```markdown
#### Case 1: <a short title>

> <the case: who it is about, what they have built, what is going on, in 80 to 210 words>
>
> **Constraints**
>
> 1. <a limit that holds for every question>
> 2. <another>

**1.** <this question's own facts, then what it asks> *Choose one.*

- **A.** ...

**2.** ...

#### Single questions

**5.** ...
```

- **The case must decide the answer.** For each question, name the one fact or constraint *in the case* that decides it, and the option that would be right if that fact were different. If no option would, the question doesn't need its case: rewrite it, or make it a single question.
- **Hide the case and read the question again.** If you can still pick the right answer with confidence, move the deciding fact out of the question and into the case.
- **Don't print the deciding fact twice.** The question doesn't repeat it, and neither does another question's text.
- **Three to five questions on a case,** each on a different decision, and never one whose answer gives away the next.
- **The answer names the fact:** "The case says the report is due within the hour (constraint 2), so ...".

## The answers file

```markdown
**N. B.** <why B is right, in one or two sentences>. <why each other option is wrong, naming it: (A) ..., (C) ..., (D) ...>. *Domain 2: Output Evaluation and Quality Control. Read:* [<lesson title>](<a lesson URL copied from a step README>)
```

A choose-two answer is written `**N. A, D.**`.

## The style rules (the same as the bootcamp's own questions)

- **Scenarios from many kinds of work** (a clinic, a school office, a bakery, a sales team, a law firm), not only Copperleaf, so the idea transfers.
- **Four options, one right** (two for "Choose two"), and every wrong option a mistake a learner could really make: checking AI with AI, trusting a confident tone, fixing the output instead of the brief, a rule in a prompt instead of a permission. No joke options, and none that argue against themselves.
- **No giveaways.** The right answer is the longest option in no more than about a quarter of the questions, and not the shortest much more often. "Always", "never" or a two-part "X, and Y" shape must not mark the right or wrong options. Spread the right letters across A to D.
- **Plain English,** short sentences, for learners who may read English as a second language.
- **Never invent a URL.** Every **Read:** link is copied from a step README.
- **Never copy** a question from the book's sample exams, the two mocks or the steps.

## Before the first question

Run `validate` on the folder (`--mock` for a mock). If it says NOT READY, fix every problem in the files and run it again. Then tell the learner: how many questions, that they are Claude-written with keys not checked by an expert, and that a key they doubt is worth checking against its lesson.
