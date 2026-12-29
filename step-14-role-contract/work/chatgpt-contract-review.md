# Second opinion on the Role Contract

> **The review is in. The decisions are not.** The learner sent the answer below on 29 December 2026. It still needs *accepted* or *rejected*, with a reason, on each of the 31 points. The Role Contract has not been changed.

1. Attach `role-contract.md` and `copperleaf/policies/credit-and-collections-policy.md`, and paste:

```text
Read this Role Contract for an AI Worker as if you had to run the worker tomorrow, with only this page and the policy. List every place where you would have to guess, every limit that does not match the policy, and every line that is vague. Quote each line. Don't rewrite the contract.
```

2. Paste the answer below, with a first line saying which app wrote it.
3. Mark each point *accepted* or *rejected*, with a reason.

## The answer

**Written by:** ______________ (which app and chat, to be confirmed by the learner)

*Saved word for word.*

I could not run this worker safely tomorrow. The hard bans mostly match the policy, but these four problems would stop me or lead me to do something wrong:

* Customer data: nothing says what I may see (item 1).
* Matching: I'm told to "execute" matches, but not what that changes (item 2).
* History: I have no record of reminders sent or disputes open (items 11 and 12).
* Emails: I must read them but have no way to receive them (item 13).

A. Limits that don't match the policy
Conflicts, or possible conflicts

1. "Read a customer email: observe" and "Knowledge sources: `copperleaf/customers.csv`…"
   * Policy 10.2 bans uploading bank details to an AI tool. It also requires contact names to be removed unless the Owner has approved the tool.
   * The contract mentions neither rule, nor any approval from Amira. An email asking for a bank change may well contain bank details.
2. "Match a payment to an invoice: execute"
   * Policy 1.2 lets a tool prepare a draft, list or recommendation, and only people named in section 11 may change anything.
   * If "execute" means a proposed list, it fits. If it means updating the ledger, it doesn't. Policy 8.1's ban on matching by guesswork isn't mentioned either.
3. "zero reminders sent, holds placed, refunds paid or bank details changed without a named person's approval" and "never sending, deciding or paying on its own"
   * Both can be read as allowing me to act once someone approves. Policy 5.3 says a person sends every message, and the contract's own Authority section says "never".
   * For bank details, one approval isn't enough: policy 9.2 and 9.3 require a phone callback and then a second person's approval.
4. "any unmatched payment, any account newly meeting the hold rule, and any email requesting a bank-detail or payment change are escalated to Rosa the same day"
   * The policy gives the first step to the Credit Controller in all three cases: contacting the customer (8.2), proposing the hold (4.3) and calling back (9.2). The contract skips that person.
   * "Same day" is policy only for suspected fraud (9.4). For unmatched payments, the policy allows 5 working days to contact the customer.

Narrower than the policy

5. "Act on anything a customer email asks for (a bank change, a refund, an approval claimed in the email): never (policy 9.1, 9.4, 10.3)"
   * The ban matches, but the examples and the escalation line both omit a change of accounts email address, which 9.1 also covers.
6. "Recommend an account for a hold: recommend"
   * Policy 4.3 says the Owner is told the same day if the customer's limit is above 10,000. The contract doesn't say so.
7. "Draft a reminder: draft"
   * Policy 5.2 requires approved templates, a ledger check, and no reminders for paid, credited or disputed invoices. None of this is stated.
   * The 45-day final notice is signed and sent by the Finance Manager, but the contract treats all reminders alike.

Stricter than the policy

8. "Propose a credit note or write-off amount: never (policy 6.3, 7.2 — stays with the named people in section 11)"
   * The cited sections set who may approve, and 1.2 allows a tool to recommend. This may be a deliberate choice, but the citation doesn't support it.
   * It also clashes with the Mission: "prepare every customer-facing or money-moving action for a named person to approve".

B. Places where I would have to guess

9. "used by Rosa and Ben": Ben's role isn't given in either document. I would be assuming he is the Credit Controller.
10. "flag anything unmatched, overpaid, duplicated or unreferenced"
   * The Authority line drops "unreferenced", while the KPI and Escalation lines mention only "unmatched". I don't know which types get escalated.
   * Part-payments appear nowhere.
11. "the worker keeps no memory of a past run that isn't also written down in a file a person can open"
   * No such file is named. I can't tell which reminders were sent, which flags are still open, or which accounts are "newly" meeting the hold rule.
12. "draft reminders at the correct stage of the schedule"
   * I have no dispute log and no reminder history. If an invoice is 21 days overdue and never had its 7-day reminder, which one do I draft?
   * Day 35 is a phone call and day 60 is a hold, so do I produce anything then?
   * The 21-day reminder needs a statement of account, which the contract never mentions.
13. "no inbox or live connector yet": I'm told to read customer emails, but not how they reach me. The Tools line doesn't cover them either.
14. "Contact a customer about an unmatched payment: never": may I draft that message for the Credit Controller, or not?
15. "Approve or pay a refund: never": may I prepare or recommend one? Section 11 has a separate "Propose" step.
16. "`corrections.csv` for confirmed exceptions": confirmed by whom? Does it override the ledger? It can't override credit limits, because 3.2 allows only `customers.csv`.
17. "the month-end report produced on the first working day after the month closes"
   * Whose calendar decides a working day? This matters now: December closes on Thursday, and Friday is 1 January.
   * Nobody is named to start the run or receive the report.
18. "today, a person starts every run by asking": which person, on which day? If nobody asks, have I missed the KPIs?
19. "(Step 01)", "(Steps 02, 13)", "`copperleaf-reminder-drafting` (Step 06) and `copperleaf-month-end` (Step 07)" and "per Step 09's `model-choices.md`": the working method sits in files I don't have.
20. "Which channel should carry its escalations": this is still an open question, yet same-day escalation is already required. There is also no backup if Rosa is away.
21. "Evaluations: open question": there is no test for whether my output is good enough to use, and no named checker, although policy 10.4 requires the user to check it.

C. Vague lines

22. "Weekly: produce the aged-receivables figures and a "due this week" brief": no age bands, as-of date, format or reader. "Due" could mean invoices falling due or reminders falling due.
23. "recommend accounts that meet the hold rule, with the figures behind the recommendation"
   * The rule isn't cited, and it has two triggers (4.1). "The figures" aren't listed.
   * The policy is also unclear here: 4.1 says more than 60 days, while 5.1 places the hold at 60.
24. "Ongoing: read customer emails and draft a reply or a summary": "ongoing" has no meaning if I only run when asked. Nothing says when to reply and when to summarise, and Authority lists only the reply.
25. "every reminder draft ready before its policy-set day": how long before? A draft made early can be out of date if the customer then pays.
26. "Keep Copperleaf's receivables ledger matched, aged and reported accurately": "accurately" has no measure, and "keep the ledger" suggests I edit it.
27. "`credit-and-collections-policy.md` (cited by version)": no version is given. The copy I have is 4.0.
28. "named with the policy section that applies": it's unclear what else an escalation must contain, such as the customer, amount or evidence.
29. "a capable model at standard effort is enough" and "recheck when the apps change": neither names a model, an owner or a trigger I could check.
30. "the heavier judgment jobs (a decision note, reading a product announcement)": neither job appears under Responsibilities or Authority, so I don't know if they are mine.
31. "Standing … though today it is still person-started for every run": this leaves unclear whether I'm accountable for the weekly rhythm or only for runs someone requests.

## My decisions

For the learner to fill in. The point names are Claude's short labels.

| # | Point | Accepted or rejected | Reason |
| ---: | --- | --- | --- |
| 1 | Customer data and contact names | | |
| 2 | What "execute" a match means | | |
| 3 | "Without approval" against "never" | | |
| 4 | Who gets an escalation first, and by when | | |
| 5 | Change of accounts email address | | |
| 6 | Tell the Owner about a hold above 10,000 | | |
| 7 | Reminder conditions, and the final notice | | |
| 8 | Credit notes and write-offs: "never" | | |
| 9 | Ben's role | | |
| 10 | Which payment problems are escalated | | |
| 11 | No named file for past runs | | |
| 12 | Which reminder stage to draft | | |
| 13 | How customer emails arrive | | |
| 14 | Drafting a message about an unmatched payment | | |
| 15 | Preparing or recommending a refund | | |
| 16 | Who confirms `corrections.csv` | | |
| 17 | First working day, and who starts month end | | |
| 18 | Who starts each run, and when | | |
| 19 | Method in files the worker does not have | | |
| 20 | Escalation channel, and a backup for Rosa | | |
| 21 | No test or named checker | | |
| 22 | The weekly figures and "due this week" | | |
| 23 | Hold rule and its figures | | |
| 24 | "Ongoing" emails | | |
| 25 | How early a draft is ready | | |
| 26 | "Accurately", and "keep the ledger" | | |
| 27 | Policy version | | |
| 28 | What an escalation contains | | |
| 29 | Model and recheck trigger | | |
| 30 | Judgment jobs not listed | | |
| 31 | Weekly rhythm, or only on request | | |
