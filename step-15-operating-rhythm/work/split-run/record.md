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

**Still to do:** finding the quotes from emails 01, 02 and 04 in their files with Ctrl+F.

**The second wave:** the learner approved jobs 2, 3 and 4 on 1 January 2027, after looking at these two results. Their results are not in yet.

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
