# Review of the weekly run

Checked against `review-contract.md`. **This is a first review by the AI that did the run.** It is not independent. You still need to do your own, using the "you" column.

## The record, read first

The run read the files the brief names and no others. The archive is not on the list (S7). One warning: the stop after stage 1 was passed with nobody there.

## 1. Recompute

Worked out a second way, by adding the source columns directly instead of using the run's script.

| Figure | Run | Recomputed | Agrees | Checked by you |
| --- | ---: | ---: | --- | --- |
| Payments received | 31,367.91 | 31,367.91 | Yes | |
| Ledger open before | 65,832.94 | 65,832.94 | Yes | |
| Applied | 29,450.15 | 29,450.15 | Yes | |
| Unallocated | 1,917.76 | 1,917.76 | Yes | |
| Still open | 36,382.79 | 65,832.94 − 29,450.15 = 36,382.79 | Yes | |
| Overdue, not disputed | 17,270.18 | 17,270.18 | Yes | |

Every invoice's days overdue was also counted again from its due date. All 39 agree.

## 2. Trace

| Claim | Source | Holds? | Opened by you |
| --- | --- | --- | --- |
| Harbourline meets the hold rule | Policy 4.1; INV-4141 due 22 August | Yes, 72 days | |
| Amira is told the same day | Policy 4.3; limit 25,000 in `customers.csv` | Yes | |
| The final notice needs Rosa's signature | Policy 5.1 and 11 | Yes | |
| PAY-9038 pays two invoices | Its reference and email 04; 1,395.69 + 1,442.92 = 2,838.61 | Yes | |
| PAY-9037 pays INV-4220 | `corrections.csv`, Rosa, 2 November | Yes. Who phoned the customer is not recorded | |
| Harbourline offered a plan | Email 01 | Yes, as its own statement | |
| INV-4199 is not chased | Policy 6.2; ledger status Disputed; email 02 | Yes | |

Nothing in the summary cites nothing. Two things are listed there as not verified.

## 3. Match

- 42 payment IDs in the file, 42 in the result, and the two lists are identical (S1).
- None of the 11 reminded invoices is Paid or Disputed in the ledger, and none appears in the payments file or the corrections (S3). **Rosa's case is covered.**
- 12 invoices are more than 6 days past due: 11 have a draft, and INV-4199 is left out because it is disputed (S4).

## 4. Compare

- The five main totals are the same in `summary.md` and `totals.md` (S6).
- **Finding.** Harbourline's drafts disagree with each other. One section recommends a hold now, because INV-4141 is past 60 days. The final notice for INV-4161 says a hold follows *if* an invoice passes 60 days. The customer would read a warning about something that may already have happened.

## Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| `payment-matches.csv` | Requires human correction | Ben confirms PAY-9035 and PAY-9036, and contacts the customers behind the 1,917.76 |
| `aged-invoices.csv`, `totals.md` | Ready to use, once Ben has confirmed | Rosa uses them on Monday |
| `reminders.md`, all except Harbourline | Ready to use as drafts | Ben reads and sends |
| `reminders.md`, Harbourline | Requires human correction | Rosa decides the hold first. Then the final notice is reworded to match |
| `summary.md` | Ready to use | Rosa reads it |

**Reviewed by:** ______________ **on** ______________
