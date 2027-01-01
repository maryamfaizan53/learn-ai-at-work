# Record of the first wave

There are two sets of results here: the real run, and an earlier trial by Claude.

## The real run: two threads, 1 January 2027

The learner approved the plan first ("theek hai", in [`split-plan.md`](../split-plan.md)). The project's coordinator then started jobs 1 and 5 as two separate threads. Their files are saved here unchanged.

| Job | Result | Control totals |
| --- | --- | --- |
| 1. Match the payments | [`real/01-payment-matching.md`](real/01-payment-matching.md) | 42 payments. 31,367.91 received = 29,450.15 applied + 1,917.76 unallocated |
| 5. Read the emails | [`real/05-email-requests.md`](real/05-email-requests.md) | 4 emails: 3, 1, 6 and 1 requests |

**Claude's check, by code:** the totals are the plan's figures for job 1. All 42 rows agree with the trial below on payer, amount, invoice, applied and unallocated. Each email quote was found word for word in its email.

**For the learner to decide:** PAY-9036. The thread applied 281.05 and left 120.00 unallocated, and says that this is its assumption, because policy 8.1 does not say if the whole payment waits or only the extra.

**The learner's check of job 1, word for word (1 January 2027):**

> 1. PAY-9001 ki raqam, tareekh aur invoice: £792.45, 27 October 2026, INV-4215
> 2. PAY-9039 ki raqam, tareekh aur invoice: £792.45, 30 October 2026, INV-4215
> 3. Mujhe is se kya samajh aaya: Ek hi customer ne same invoice ke liye same amount ki do payments ki hain. PAY-9039 duplicate payment lagti hai, kyun ke PAY-9001 pehle hi receive ho chuki thi.
> 4. Ben ko is par kya karna chahiye: Ben ko bank statement aur payment records verify karne chahiye, PAY-9039 ko dobara invoice par apply nahi karna chahiye, aur extra payment ke bare mein Rosa se approval lena chahiye.
> 5. Kya ek hi invoice do dafa pay ho sakti hai? Agar haan, to paisa kis ka hai? Haan, ho sakti hai. Extra payment customer ka paisa hai; use customer ke account mein unallocated credit ke taur par rakhna chahiye jab tak refund ya future invoice ke liye proper approval na mil jaye.

Claude compared the amounts, dates and invoice with `payments-week-44.csv`, and they match. The file gives no currency. One point missing from answer 4: policy 8.2 has Ben contact the customer within 5 working days. Rosa's approval is for a refund (8.3).

**The learner's check of job 5, email 03 only (1 January 2027), in the order it happened:**

1. Claude showed most of the email and the address on file in the chat. The learner's first answer:

   > ai payments nahi bhaij skti
   >
   > mai ben hoti to isko review kar k khud bhjti

   This would have let Ben send the refund after a review.
2. Claude then explained the changed sender address, the new bank account, and policies 9.2 and 9.4.
3. The learner's answer after that:

   > kyun k email me fraud ka bohat zada khatra lag rha hai, islye k purana number company ka registered hai un se tasdeek zruri hai

**Email 02 (Brickyard).** Asked which sentence comes before the credit note request, the learner sent this one:

> "Four of the six cases of takeaway cups in that delivery arrived crushed and wet, and we sent them back with your driver on 1 September."

It is in the email, a little earlier than the sentence directly before the request.

**Emails 01 and 04, 1 January 2027 (UTC), in the learner's words:**

> Email 01 mein customer ne payment do hisson mein karne ka plan diya. Email 04 mein Westgate ne £2,838.61 ki ek payment se do invoices pay karne ki baat ki.

Claude compared this with the files. Email 01 offers the two parts only if paying everything by the end of November is not possible. Email 04 gives 2,838.61 for two invoices, and no currency sign.

### The second wave, 1 January 2027

The learner approved it after looking at jobs 1 and 5 (their words are in [`split-plan.md`](../split-plan.md)). Job 2 ran first. Jobs 3 and 4 then ran side by side in two more threads. Nothing was sent, and nobody was put on hold. The files are saved unchanged.

| Job | Result | Control totals |
| --- | --- | --- |
| 2. Update the aged figures | [`real/02-aged-receivables.md`](real/02-aged-receivables.md) | 39 invoices, 36,382.79 open |
| 3. Draft the reminders | [`real/03-reminder-drafts.md`](real/03-reminder-drafts.md) | 11 invoices, 14,300.45 |
| 4. Check the credit limits | [`real/04-credit-limits.md`](real/04-credit-limits.md) | 30 customers checked, 1 meets a hold rule: Harbourline |

**Claude's check, by code:** all three totals are the plan's figures. Job 2's open amounts and days agree with `invoices.csv` and job 1's payments for all 39 invoices. Job 3's amounts and days agree with [`rhythm-run/reminder-list.md`](../rhythm-run/reminder-list.md) for all 11. Job 4's limits agree with `customers.csv`, and its balances with job 2's, for all 30 customers. The trial below covers only jobs 1 and 5, so there is no simulated result to compare these with.

**Two leads for the learner, not verdicts:**

- **Decided by the learner, see below.** Draft 1 tells Harbourline "Your account is on hold". `customers.csv` says "Active - under review", and only Rosa approves a hold (4.3). Job 3 points this out itself. The draft can't go as it is unless the hold is approved first.
- Job 3 took Harbourline's wording from the capstone's finished run (step 24), which the plan did not list. So that draft is not new work by this thread.

**The learner's check of jobs 3 and 4, word for word (1 January 2027).** Claude's question had already named the two invoices, and said that the credit limit was not the reason for the hold.

> Job 3: INV-4220 kisi email mein nahi hai; woh Riverside Deli ki paid invoice thi. INV-4199 Brickyard Bistro ki disputed invoice hai, jo dispute ki wajah se reminder drafts mein shamil nahi hui.
>
> Job 4: Harbourline par hold balance ki wajah se nahi, balkay INV-4141 ke 72 din overdue hone ki wajah se banta hai. Policy 4.1 ke mutabiq 60 din se zyada overdue invoice par hold lagta hai.

**The learner's decision on draft 1, the Harbourline email (1 January 2027):**

> Nahi, email abhi isi tarah nahi bheji ja sakti. customers.csv mein Harbourline ka status Active – under review hai. Pehle Rosa (Finance Manager) ko hold formally approve karke confirm karna hoga. Agar hold confirm nahi hota, to email se hold wali lines hata kar hi bheji ja sakti hai.

**The learner's check of job 2, the part payment (1 January 2027, UTC):** INV-4247 is 100.99, PAY-9035 paid 50.49, and 50.50 is left. This was first written with an AI's help. The learner then looked at it: "maine khud dekha, number yehi hai".

## The trial, 31 December 2026

**Simulated.** One Claude session did both jobs in turn on 31 December 2026, as of Monday 2 November 2026. They were not two threads running at the same time.

| Job | Result | Files read |
| --- | --- | --- |
| 1. Match the payments | [`payment-matches.csv`](payment-matches.csv), made by step 17's `weekly_run.py` | `payments-week-44.csv`, `invoices.csv`, `customers.csv`, step 9's `corrections.csv`. The rule for PAY-9038 comes from email 04 |
| 5. Read the emails | [`emails.md`](emails.md) | The four emails, `customers.csv` |

**Did either job need the other's result?** No.

**Checked by code:** [`checker-matches.md`](checker-matches.md), 42 payments. 31,367.91 received = 29,450.15 applied + 1,917.76 unallocated. Each quote in `emails.md` was found word for word in its email.

**For a person:** four payments need Ben. PAY-9035 and PAY-9036 are proposals for him to confirm.

**Not done:** jobs 2, 3 and 4. They wait for these results to be reviewed.
