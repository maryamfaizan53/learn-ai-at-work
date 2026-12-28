# Record of the run

- **Run by:** Claude, in a cloud session, on 28 December 2026, as of Monday 2 November 2026. Started by hand.
- **Order:** the brief, concepts, envelope and review contract were committed first, in `b91abf6`.
- **Type:** a **trial run**. The five concepts are not approved yet.

| Files read | Date or version | Used for |
| --- | --- | --- |
| `copperleaf/invoices.csv` | Ledger before week 44 | Matching, ages |
| `copperleaf/payments-week-44.csv` | 26 to 30 October 2026 | Matching |
| `copperleaf/customers.csv` | Current list, no date in the file | Names, limits, terms |
| `copperleaf/policies/credit-and-collections-policy.md` | Version 4.0 | Every rule |
| `ksor/`, five concepts | Effective 1 March 2026, `draft` | Rules, each checked against the policy |
| `step-07-month-end-setup/work/month-end/corrections.csv` | 2 November 2026 | PAY-9037 to INV-4220 |
| `copperleaf/emails/01`, `02`, `04` | Late October 2026 | Information only |

| Step | What happened | Rung used |
| --- | --- | --- |
| 1 | `weekly_run.py` matched 42 payments | Execute for exact matches, recommend for the rest |
| **Stop** | **No person was there to approve it.** Later stages are provisional | |
| 2 | Aged the 39 open invoices | Execute |
| 3 | Drafted for the 11 invoices that are due. Tested every customer for a hold, by age and by limit | Draft, recommend |
| 4 | Wrote `summary.md`, starting from the step 18 summary, because the inputs are the same | Draft |

**Not done:** nothing was sent, held, refunded or changed. Nothing in `archive/` was opened by this run.

**Doubts:** the same session wrote the contract, ran the job and made the first review. It also knew the answers from earlier steps.
