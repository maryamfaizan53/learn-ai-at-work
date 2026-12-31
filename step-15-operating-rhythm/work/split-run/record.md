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

**The learner's check:** *waiting for the learner.*

**Not started:** jobs 2, 3 and 4. They wait until the learner has reviewed these two results.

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
