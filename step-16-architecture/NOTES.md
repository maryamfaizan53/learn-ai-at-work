# Step 16 notes: The Architecture in One Picture

Route: Core path
Hours: in class ___ · at home ___ · total 2

## The accountant's question: a draft answer for Amira

_(Drafted by Claude from the map and the move test. The step asks for your own words, so rewrite it before you submit.)_

**If the AI company changes its product, what does Copperleaf lose?** Some setup work, and anything we failed to write down.

We rent two things: the app people type into and the program behind it. Those will change, and we would spend time setting up a replacement.

We own what matters. Our credit policy, customer list, ledger, the worker's job description and the instructions it follows are plain files that any AI product can read. They would come with us unchanged.

There are two gaps to close. First, we have no proper record of where each customer matter stands. For example, nothing shows whether Harbourline was sent a final notice. If someone settles a point in a chat and never writes it down, we lose it when we move. Second, the worker has no controlled way to act on our bank, ledger or email. Today that keeps us safe, because people do all of that themselves. If we ever let it act, we must own the checks.

So the rule for the team is short: if it matters, it goes in a file we own.

## What to show in the defence

One row of `architecture.md` traced to its file, one thing Copperleaf must own, and one thing you changed in these drafts. Use your own words.

## My own answer to the accountant's question

*The learner's words, 1 January 2027. This is extra on the core path. The answer at the top is Claude's draft, and this one is the learner's own.*

First answer:

> Copperleaf ne kiraye par liya hai: Claude ki app, AI ka model
>
> Copperleaf ka apna hai: Credit policy, Customers ki list
>
> Kal Claude band ho jaye to Copperleaf ka kya nuqsan hoga, aur kya bacha rahega: Payments aur invoices ka hisaab, Worker ka role contract
>
> agar theek nahi hai to btao mai theek kerlungi

Claude then explained that the payments records and the role contract are Copperleaf's own files, with a shop as an example. The learner's corrected answer:

> Nuqsan kya hoga: Claude band hone par AI worker ko dobara set up karna hoga, naye AI model ya app par shift karna padega aur kuch configuration dobara karni hogi.
>
> Kya bacha rahega: Credit policy, customers ki list, payments aur invoices ka hisaab aur worker ka role contract mere paas rahenge.
>
> Is se bachne ke liye aaj se kya karna chahiye: Har zaroori instruction, rule aur decision ko apni files mein save karna chahiye, sirf AI chat par depend nahi karna chahiye.

## One prompt I changed before pasting it, and why

The prompt of instruction 7, the move test. The learner changed it before the run on 1 January 2027, by adding the last paragraph:

```text
Write step-16-architecture/work/move-test.md: if Copperleaf moved the Receivables Worker from this app to the other vendor's tomorrow, what would it keep (because it owns it), what would it lose, and what would it have to set up again? Use chapter 4.6's test. Give the path of every "keep". Then answer: what changes when Ben and Rosa, not only I, use the worker (chapter 4.10)?

Additional instruction: Jo information files mein available nahi hai, usay guess na karein. Saaf likhein ke kya confirm hai aur kya verify karna baqi hai. Pehle result mujhe review ke liye dikhayein; meri approval ke baghair final file save na karein.
```

What changed and why, in the learner's words:

> Maine AI ko guess karne se roka aur kaha ke pehle result review ke liye dikhaye. Is se ghalat information save hone ka risk kam hoga.

The learner's decision on the result, 1 January 2027:

> Abhi approve nahi. Pehle Keep list ki files verify karein aur Claude memory check karein. Uske baad result approve ya changes ke liye wapas dein.

Both checks were then done, and the draft was corrected. Asked whether to save it, the learner answered "haan". It is now [`work/move-test.md`](work/move-test.md).

## Defence video link

https://youtu.be/ZdHk9ai2jOI

*Link sent by the learner on 31 December 2026. Claude has not watched the video.*

## Check yourself (on my own, without AI)

[The chapter 4 round](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/check-yourself/). The learner typed these scores on 1 January 2027. No results page was sent.

| Case | Score |
| --- | --- |
| 1 | 2 of 5 |
| 2 | 3 of 4 |
| 3 | 3 of 5 |
| **Total, added up by Claude** | **8 of 14 (57%)** |

- Without AI help: *waiting for the learner.*
- **No domain scores were sent**, so the table below stays empty.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 1 January 2027.*

- What I learned: AI app kiraye ki hai, lekin meri policies, customer records aur important files meri apni hain.
- What was hard, and how I got past it: 60 din ke rule mein confusion tha; hal yeh hai ke policy owner se clarification lekar rule update karwaya jaye.
- What I will learn next on my own: Har zaroori decision aur approval ko chat ke bajaye proper file mein record karungi, taake baad mein proof aur record available ho.
