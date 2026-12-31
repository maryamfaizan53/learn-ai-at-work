# Ben's one line

> **Not run yet.** This needs an ordinary chat that has never seen the policy. The session that prepared this step has read all of it, so any result it wrote here would not be a real test.

**To run it:** open a new Claude chat outside your project, attach `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/customers.csv`, and send only:

```text
Do this week's reminders.
```

## What came back

_(Paste it here.)_

## What the worker has to guess

Worked out from the request itself, before any run:

| Decision | What the one line leaves open |
| --- | --- |
| Intent | A list for Ben, or finished letters? One per invoice, or one per customer? |
| Scope | What date is "this week"? Is a disputed invoice in? Which payments are already counted? |
| Authority | May it send anything? May it promise a payment plan or threaten a hold? |
| Review contract | When does a reminder start? The 7, 21, 35, 45 and 60 day stages are in the policy, which is not attached |

**The failure to look for:** skipping the first 10 percent ([3.6](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/three-failures/)). The sign is a result that does what was said and not what was meant.

**Which failure your run showed:** _(your answer)_

## A run the learner sent, 31 December 2026

**Where it ran is not settled.** The learner says it ran outside the project ("bahar"). But it used the policy, the payments and the emails, so it looks like a run in the Claude project (instruction 7), and not the two-file run described above. The bare run is still to do. The answer is saved word for word:

> Totals: 10 invoices chased, 12,885.69 in all, as of 2 November 2026 (the exercise's date). Nothing has been sent. The drafts are in reminder-drafts-2026-11-02.md.
>
> | Stage | Invoices |
> | --- | --- |
> | Final notice (Rosa signs) | Harbourline INV-4161 |
> | Phone call notes | Harbourline INV-4193, Pocket Espresso INV-4196 |
> | Second reminder with statement | Harbourline INV-4207, Pocket Espresso INV-4206 |
> | Friendly reminder | Seven Bridges, Maple Court, Westgate (2 invoices), Fig & Honey |
>
> Left for a person
>
> - Harbourline INV-4141 (1,414.76, 72 days): propose a hold. Rosa approves it and Amira is told the same day.
> - Harbourline's 29 October email: they offered to pay by the end of November or in two parts. Decide your reply before sending their drafts.
> - Brickyard INV-4199 (1,084.06): disputed, so no reminder.
> - Riverside INV-4220 (495.46): no reminder, as PAY-9037 pays it.
> - INV-4215 (792.45): PAY-9001 and PAY-9039 both pay it. This looks like a double payment, so check with the customer.

**Claude's check of the total:** this run lists the hold separately. 12,885.69 + 1,414.76 for INV-4141 = 14,300.45, the total of the 11 invoices in [`rhythm-run/reminder-list.md`](rhythm-run/reminder-list.md). The stages are the same too.

**What Claude had to guess, in the learner's words:**

> "Is hafte" ki tareekh (2 November 2026), kaunsi files use karni hain, stages policy 5.1 se leni hain, sirf draft banana hai, aur emails ke alfaz, kyunke approved template nahi mila.

**What the project's setup supplied that the one line did not:** *waiting for the learner.*
