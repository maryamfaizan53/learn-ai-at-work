# Ben's one line

> **Run by the learner on 1 January 2027,** outside the project, with only the two files below attached.

**How to run it:** open a new Claude chat outside your project, attach `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/customers.csv`, and send only:

```text
Do this week's reminders.
```

## What came back

> I'll look through both files to work out who needs a reminder this week.
>
> The files show who owes what, but not your reminder rules, so I'll check your email and Drive for those and for anything recent on these accounts.
>
> I've drafted 7 reminders covering 10 overdue invoices, totalling 7,553.85. They're in payment_reminders.md, and nothing has been sent.
>
> Check payments before you send. The figures are aged as of 2 November 2026, and today is 1 January 2027. Some of these may have been paid since, and invoices shown as "not yet due" would now be overdue if still unpaid. A fresh export would let me redo the list properly.
>
> | Customer | Invoices | Amount | Oldest, days overdue at 2 Nov |
> | --- | --- | --- | --- |
> | Pocket Espresso Bar | 2 | 339.22 | 37 |
> | Seven Bridges Hostel | 1 | 341.14 | 19 |
> | Riverside Deli | 1 | 495.46 | 17 |
> | Maple Court Care Home | 1 | 1,487.44 | 16 |
> | Westgate College Catering | 2 | 3,978.99 | 15 |
> | Fig & Honey Patisserie | 2 | 708.88 | 8 |
> | Morning Tide Coffee | 1 | 202.72 | 5 |
>
> I left these out:
>
> Harbourline Hotels Group: 5 invoices, 10,211.79, the oldest 72 days overdue at 2 November. It's the largest and oldest debt here, but the account says "Active - under review" and I don't know why. Check with whoever is reviewing it before chasing.
>
> Brickyard Bistro, INV-4199: 1,084.06, marked disputed. It needs the dispute resolved rather than a reminder.
>
> The contact addresses are all example.com placeholders, so replace them with real ones before sending. If you have rules for tone or timing, such as a minimum number of days overdue, tell me and I'll adjust the drafts. Once the figures and addresses are right, I can also save them as Gmail drafts.

### Claude's notes on this run, not the learner's

- The seven rows add up to 7,553.85, and the five Harbourline invoices to 10,211.79, as the run says.
- It chases INV-4220 (Riverside, 495.46), which PAY-9037 had already paid. The run had no payments file.
- It chases two invoices before the first stage at 7 days: INV-4237 (Morning Tide, 202.72, 5 days) and INV-4245 (Fig & Honey, 521.27, 2 days). The run had no policy, and it asked for a minimum number of days.
- It leaves out all of Harbourline, so the 72-day invoice gets no hold proposal.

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

## The same line with the policy at hand

*Sent by the learner on 31 December 2026, before the run above.* It used the policy, the payments and the emails, so it is taken as the run in the Claude project (instruction 7). The learner calls it "Policy wali run". The answer is saved word for word:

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

**The difference between the two runs, in the learner's words** (31 December 2026, before the outside run's full answer was saved here):

> Policy wali run ne 7, 21, 35, 45 aur 60 din ke stages lagaye, INV-4141 ko hold ke liye alag rakha aur sirf drafts banaye. Bahar wali run ne sahi kia.

The last sentence was the learner's first view. The verdict below replaces it.

## The learner's verdict on the outside run, 1 January 2027

*Claude had first shown them the three wrong reminders and the 7-day stage.*

> Bahar wali run sahi nahi thi, kyun ke Riverside Deli ki payment pehle hi aa chuki thi aur Morning Tide (5 din) aur Fig & Honey (2 din) abhi 7 din overdue nahi hue thay.

**The files that would have prevented it, in the learner's words:**

> payments-week-44.csv aur reminder-schedule.md

`reminder-schedule.md` is made in a later step (step 20). In step 15 the same stages are in section 5.1 of `copperleaf/policies/credit-and-collections-policy.md`.

## What the outside run was not given, in the learner's words

*1 January 2027 (UTC), when asked which information it lacked. The two files they had named before are above.*

> Bahar wali run ko meri local files, unki latest updates aur pehle se ki gayi corrections ka access nahi mila tha. Is liye usay poori aur updated information nahi mili.
