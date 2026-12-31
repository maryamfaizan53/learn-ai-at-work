# Record of the first wave

**Simulated.** One Claude session did both jobs in turn on 31 December 2026, as of Monday 2 November 2026. They were not two threads running at the same time.

| Job | Result | Files read |
| --- | --- | --- |
| 1. Match the payments | [`payment-matches.csv`](payment-matches.csv), made by step 17's `weekly_run.py` | `payments-week-44.csv`, `invoices.csv`, `customers.csv`, step 9's `corrections.csv`. The rule for PAY-9038 comes from email 04 |
| 5. Read the emails | [`emails.md`](emails.md) | The four emails, `customers.csv` |

**Did either job need the other's result?** No.

**Checked by code:** [`checker-matches.md`](checker-matches.md), 42 payments. 31,367.91 received = 29,450.15 applied + 1,917.76 unallocated. Each quote in `emails.md` was found word for word in its email.

**For a person:** four payments need Ben. PAY-9035 and PAY-9036 are proposals for him to confirm.

**Not done:** jobs 2, 3 and 4. They wait for these results to be reviewed.
