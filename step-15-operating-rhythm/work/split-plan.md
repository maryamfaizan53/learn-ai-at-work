# Splitting Rosa's Monday

*Proposed by Claude in a cloud session on 31 December 2026. It is not from your project's coordinator, so ask the coordinator for its own plan too and compare them.*

> **Learner: write your own guess in `my-checks.md` before you read on.** Which jobs would you start first, and why?

## The plan

| Job | When | Waits for | Reads | Produces | How you will know it is right |
| --- | --- | --- | --- | --- | --- |
| 1. Match the payments | First wave | Nothing | `payments-week-44.csv`, `invoices.csv`, step 9's `corrections.csv`, email 04 | One row for each payment | 42 payments, 31,367.91 received. Applied plus unallocated gives the same total |
| 5. Read the emails | First wave, beside job 1 | Nothing | The four files in `copperleaf/emails/`, `customers.csv` | What each email asks for, with a quote | Find each quote with Ctrl+F |
| 2. Update the aged figures | Second | **Job 1.** A paid invoice must not be aged | `invoices.csv`, job 1's result | Open invoices by age band | 36,382.79 open, as in step 9 |
| 3. Draft the reminders | Third | **Job 2** for the stages, and **job 5** for disputes and offers | Job 2's list, job 5's list, policy section 5 | One draft for each invoice at a stage | 11 invoices, 14,300.45, as in `rhythm-run/`. No disputed or paid invoice |
| 4. Check the credit limits | Third, beside job 3 | **Job 2.** The balance must be after the payments | Job 2's balances, `customers.csv`, policy 4.1 | Accounts over a limit or past 60 days | Harbourline only, as in step 9 |

## Files a job's name doesn't mention

- **Job 1** needs email 04 and `corrections.csv`. Without them, PAY-9038 and PAY-9037 stay unmatched. It reads email 04 itself, so it doesn't wait for job 5.
- **Job 3** needs the policy and the dispute in email 02.
- **Job 4** must not use `copperleaf/archive/credit-limits-2025.csv`. Policy 3.2 names `customers.csv` as the only source.

## Approval

**Approved by the learner on 1 January 2027.** Their words, when asked about this plan: "theek hai". No correction was given.

The real run of the first wave (jobs 1 and 5, in two separate threads) started after this, and both have finished. The results are in [`split-run/real/`](split-run/record.md), and the learner's check of them is still open.

## Trial run of the first wave

Claude ran jobs 1 and 5 on 31 December 2026, to show what their results look like. The results are in [`split-run/`](split-run/record.md). **This is simulated:** one session did both jobs, one after the other, and nobody had approved the plan yet. Jobs 2, 3 and 4 were not started.

## Three closing lines

*The learner's words, 1 January 2027, after jobs 1 and 5.*

1. Did the threads ever need each other?

   > Payments aur emails saath chal sake kyun ke dono ek doosre ke result par depend nahi karte the; dono alag information check kar rahe the.
2. What would have gone wrong if a waiting job had started at the same time?

   > Agar reminders bhi saath chalte, to Riverside Deli ko ghalti se payment reminder chala jata, halanke uski payment pehle hi receive ho chuki thi.
3. What did each thread use, and was running them side by side worth it?

   > Paanch kaam alag karwane ka faida yeh hua ke har kaam ka result check ho saka, dependencies samajh aayin aur ghalat reminder, payment ya hold ka risk kam hua.

   What each thread used: *not recorded yet.*

## Approval of the second wave, 1 January 2027

Asked whether to start jobs 2, 3 and 4, the learner first said: "Nahi. Pehle aapki approval zaroori hai." Claude explained that the approval is the learner's to give, and suggested wording for it. The learner then sent:

> Main ne payments aur emails ke results dekh liye hain. Baqi teen kaam shuru karo, sirf drafts, kuch bhejna nahi.

Job 2 ran first, and jobs 3 and 4 after it, side by side. The results are in [`split-run/real/`](split-run/record.md), and the learner's check of them is still open.
