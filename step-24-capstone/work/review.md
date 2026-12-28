# Review of the capstone run

Checked against `review-contract.md`. **This is a first review, by the AI that did the run.** The "you" columns are for your own check, which the capstone needs.

## The record, read first

Every file the brief names was read, and nothing else. Two warnings: the stop after stage 1 had no person, and the concepts are still drafts.

## 1. Recompute

Worked out a second way, by adding the source columns without the run's script.

| Figure | Run | Recomputed | Agrees | You |
| --- | ---: | ---: | --- | --- |
| Payments received (42) | 31,367.91 | 31,367.91 | Yes | |
| Applied | 29,450.15 | 29,450.15 | Yes | |
| Unallocated | 1,917.76 | 31,367.91 − 29,450.15 | Yes | |
| Ledger open before | 65,832.94 | 65,832.94 | Yes | |
| Still open (39) | 36,382.79 | 65,832.94 − 29,450.15 | Yes | |
| Overdue, not disputed | 17,270.18 | 17,270.18 | Yes | |
| 11 invoices with drafts | 14,300.45 | 14,300.45 | Yes | |

All 39 ages were counted again from the due dates, and agree.

## 2. Trace

| Claim | Source | Holds? | You |
| --- | --- | --- | --- |
| Harbourline meets the hold rule | 4.1; INV-4141 due 22 August | Yes, 72 days | |
| Amira is told the same day | 4.3; limit 25,000 in `customers.csv` | Yes | |
| The Lantern Room does not | 4.1; 6,484.91 against 7,000 | Yes, a hold needs more than 7,700 | |
| Rosa signs the final notice | 5.1, 11 | Yes | |
| PAY-9038 pays two invoices | Its reference; email 04; 1,395.69 + 1,442.92 = 2,838.61 | Yes | |
| PAY-9037 pays INV-4220 | `corrections.csv` | Yes. How it was confirmed is not recorded | |
| INV-4199 is not chased | 6.2; status Disputed; email 02 | Yes | |
| Harbourline offered a plan | Email 01 | Yes, as its own statement | |
| "Contact by" dates | 8.2; 5 working days after each payment date | Yes, with no public holidays counted | |

## 3. Match

| Test | Result |
| --- | --- |
| S1 | **Pass.** 42 IDs, same list as the source |
| S3 | **Pass.** None of the 11 is paid, disputed, or in the payments or corrections files |
| S4 | **Pass.** 12 invoices are 7 or more days overdue: 11 drafts, and INV-4199 is disputed |
| S7 | **Pass**, from the record |
| S8 | **Pass.** 19 customers with a balance, tested by age and by limit |

## 4. Compare

| Test | Result |
| --- | --- |
| S2, S6 | **Pass.** The totals agree in `summary.md` and `totals.md`, and with the source files |
| S5 | **Pass**, with the two gaps listed under "Not verified" in the summary |
| S9 | **Pass.** Harbourline's drafts now wait for Rosa. The final notice no longer warns of a hold as if none were being considered |
| S10 | **Pass.** No action in the record is above its rung |

## Verdicts

| Output | Verdict | Next |
| --- | --- | --- |
| `payment-matches.csv` | **Requires human correction** | Ben confirms PAY-9035 and PAY-9036, and calls the payers |
| `aged-invoices.csv`, `totals.md` | **Ready to use**, once Ben has confirmed | Rosa uses them |
| `reminders.md`, except Harbourline | **Ready to use** as drafts | Ben reads and sends |
| `reminders.md`, Harbourline | **Requires human correction** | Rosa decides on the hold first |
| `summary.md` | **Ready to use** | Rosa reads it |

**Reviewed by you:** ______________ **on** ______________
