# Step 23 notes: When the Worker Goes Wrong

Route: Core path
Hours: in class ___ · at home ___ · total 4

## How this was done

Claude drafted this in a cloud session on 28 December 2026, all in one session. The reruns use a small script, `work/rerun/check_run.py`, and nothing was sent.

## What came out of it

- **The cause was the brief.** It said "the credit-limit sheet", and the run chose the file with that name.
- **The first fix uncovered a second fault.** Our step 4 `figures.csv` leaves out payments 9035 to 9038, so two paid invoices were still on the list. That is a separate change, in rerun 2.

## The transfer challenge: marketing

*Claude's draft. Change these lines to what you found.*

- **Carried over unchanged:** the order of work. Brief, contract and envelope first, then the run, then a trace of every item.
- **Had to be adapted:** the check. There is no ledger total to agree with, so the trace table puts each of the 20 comments in one place.
- **A check that caught something:** comparing the text showed that comments 07 and 20 are the same. Counted twice, one theme would have looked like the clear winner.

## How Claude shows a run's record

Open a thread in your project and look at the steps above its answer: the files it read and what it did. This session could not see your app, so check it there and correct this line.

## Left for you

- Work out The Lantern Room's balance and both limits, and Harbourline's days overdue under 30 and 45 days, by hand. The working is in `work/incident.md`, section 3.
- Run the transfer job again in a fresh thread. You can use your own made-up comments.
- Put the new brief and the credit-limits concept in your Claude project.

## What carried over to the transfer job, what I adapted, and one check that caught something

*Waiting for the learner.* The three lines above are Claude's draft.

## The prompts I wrote myself, and which one I would write differently now

*Written by the learner on 31 December 2026, from an idea by Claude. Saved word for word. Claude ran it on 1 January 2027: [`work/learner-prompt-run.md`](work/learner-prompt-run.md).*

```text
Is kharab run ka record parho. Kuch bhi badalna nahi hai. Mujhe batao ghalti kahan se shuru hui, aur saboot mein wo line dikhao. Jahan pakka na ho wahan bol do.
```

Which one I would write differently now: *waiting for the learner.*

## Defence video link

https://youtu.be/8BEQ_NabrmU

*Link sent by the learner on 31 December 2026. Claude has not watched the video.*

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 5 |
| 2 | 2 of 5 |
| 3 | 2 of 6 |
| **Total, added up by Claude** | **7 of 16 (44%)** |

- Without AI help: not said.
- What I will re-read, in my own words: *waiting for the learner.*
- No domain scores were sent, so the table below stays empty.

*Hours given above are Claude's, not the learner's.*

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 1 January 2027 (UTC). Claude had first given one thinking hint. The name of the learner's business is replaced with [mera business], because this repo is public.*

- What I learned: Ek waqt mein ek cheez theek karne se asal ghalti ka pata chalta hai.
- What was hard, and how I got past it: Ghalti ki shuruaat dhoondna mushkil tha; maine inputs, instructions aur output ko step-by-step check kiya.
- What I will learn next on my own: [mera business] ke order system mein agar total ghalat aaye to pehle order data, phir calculation aur phir AI output check karungi.
