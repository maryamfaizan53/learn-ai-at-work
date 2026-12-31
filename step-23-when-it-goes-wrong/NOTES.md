# Step 23 notes: When the Worker Goes Wrong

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

## To fill in yourself

These need you, and are blank on purpose. A made-up score, screenshot or reflection fails the step.

- **Check yourself:** take the [round](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/) without AI. Score in each domain, and the sections to re-read for any domain under 70 percent:
- **Hours this step took you:**
- **The prompts you wrote yourself:**
- **Defence video link** (your own words and voice, not a script):
- **Reflection**, in your own words:
  - What I learned:
  - What was hard, and how I got past it:
  - What I will learn next on my own:
