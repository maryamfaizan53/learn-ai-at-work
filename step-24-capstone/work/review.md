# Review of the capstone run

The run is in [`runs/claude-2/`](runs/claude-2/), made on 30 December 2026 with the learner's own prompt. It is checked against [`review-contract.md`](review-contract.md). The review of the earlier trial run is in the history, in commit `666a14e`.

**Two reviewers, kept apart:**

- **Learner:** only what the learner sent. What has not arrived says *pending*.
- **Claude:** a second check, in a different thread from the one that made the run. It is still the same AI, so it does not replace the learner's check.

## The learner's review

**`payment-matches.csv`**, sent on 30 December 2026. Claude typed it in, word for word:

> payment-matches.csv khud khol kar dekhi, aur Claude se har line source files se bhi milwayi.
>
> Poori 42 payments hain, har ek sirf ek dafa. 35 match hain, 3 proposed hain, aur 4 ko insaan ne dekhna hai.
> Total aaye 31,367.91. Is mein se 29,450.15 invoices par lage aur 1,917.76 unallocated hain. Dono ka jama total ke barabar hai.
>
> Chaar payments kisi invoice par nahi lagi, aur yeh theek hai:
> PAY-9039: INV-4215 isi hafte PAY-9001 se clear ho chuki thi. Lagta hai customer ne do dafa bhej diya.
> PAY-9040: INV-4122 pehle se poori paid thi.
> PAY-9041: reference mein invoice number nahi, aur Kestrel hamari customer list mein bhi nahi.
> PAY-9042: INV-9999 hamare ledger mein hai hi nahi.
> In sab ke baare mein Ben poochega, andaze se kahin nahi lagani.
>
> Teen proposed bhi theek hain:
> PAY-9035: part payment hai, INV-4247 par 50.50 baqi rahega.
> PAY-9036: 281.05 se INV-4242 clear hui, 120.00 zyada aaye.
> PAY-9038: Westgate ne do invoices ek saath di hain, raqam un ki email se cent tak milti hai.

**How it was checked:** the learner opened the file, and Claude helped with the line-by-line match to the source files.

**Pending from the learner:**

- The open total, added up from `aged-invoices.csv`: *pending*
- Whether the learner added up the columns personally: *pending*
- One claim, and the source file the learner opened for it: *pending*

## The record, read first

- Every source the brief names was read. Seven more files are listed: the envelope, the five concepts and the review contract, which the job rests on. `weekly_run.py` was also read, and used only as a cross-check.
- `archive/`, the trial run and email 03 were not opened, by the record's own account.
- The run stopped after stage 1 and after stage 2. A person answered each time, and the answers are in the record.
- **One correction the run made to itself:** stage 1 first called INV-4246 open. Stage 2 found that PAY-9019 had cleared it.

## 1. Recompute

Claude's column was worked out from the source files, without the run's scripts.

| Figure | Run | Claude | Learner |
| --- | ---: | ---: | --- |
| Payments received (42) | 31,367.91 | 31,367.91 | Same figure. *Pending:* added up personally? |
| Applied | 29,450.15 | 29,450.15 | Same figure. *Pending:* added up personally? |
| Unallocated | 1,917.76 | 1,917.76 | Same figure. The two parts add up to the total |
| Ledger open before | 65,832.94 | 65,832.94 | *Pending* |
| Still open (39 invoices) | 36,382.79 | 36,382.79 | *Pending* |
| Overdue, not disputed | 17,270.18 | 17,270.18 | *Pending* |
| 11 invoices in the drafts | not totalled | 14,300.45 | *Pending* |

Claude also counted all 39 ages again from the due dates. They agree.

## 2. Trace

| Claim | Source | Claude | Learner |
| --- | --- | --- | --- |
| Harbourline meets the hold rule | 4.1; INV-4141 due 22 August | Holds, 72 days | *Pending* |
| Amira is told the same day | 4.3; limit 25,000 in `customers.csv` | Holds | *Pending* |
| The Lantern Room does not meet it | 4.1; 6,484.91 against 7,000 | Holds. A hold needs more than 7,700 | *Pending* |
| PAY-9035 is a part payment | 50.49 against INV-4247, open 100.99 | Holds, 50.50 stays open | Agrees |
| PAY-9036 is an overpayment | 401.05 against INV-4242, open 281.05 | Holds, 120.00 over | Agrees |
| PAY-9038 pays two invoices | Its reference; email 04 | Holds, to the cent | Agrees |
| Four payments go on no invoice | Ledger, customer list; 8.1 | Holds | Agrees |
| PAY-9037 pays INV-4220 | `corrections.csv` | Holds. How it was confirmed is not recorded | *Pending* |
| INV-4199 is not chased | 6.2; status Disputed; email 02 | Holds | *Pending* |
| Harbourline asked for a plan in two parts | Email 01 | Holds, but it is only half of what they wrote. See the points for Rosa | *Pending* |

## 3. Match

| Test | Claude's result |
| --- | --- |
| S1 | **Pass.** 42 IDs, each once, the same list as the source |
| S3 | **Pass.** No draft is for a paid, credited or disputed invoice |
| S4 | **Pass.** 12 invoices are 7 or more days overdue: 11 are in a draft, and INV-4199 is disputed |
| S7 | **Pass**, from the record |
| S8 | **Pass.** 19 customers with a balance, tested by age and by limit. The Lantern Room is shown |

## 4. Compare

| Test | Claude's result |
| --- | --- |
| S2, S6 | **Pass.** The totals agree with the source files, and in `summary.md`, `totals.md` and `record.md` |
| S5 | **Pass**, with the gaps listed under "Not verified" in the summary |
| S9 | **Pass.** Harbourline now gets one message, which states the hold |
| S10 | **Pass, with one point for Rosa.** The Harbourline message also answers the customer's email. A first reply is at the rung *Recommend*, so it is only a proposal until Rosa reads and signs it |

**Two points for Rosa, before signing the Harbourline message:**

1. **Their main offer is not answered.** Email 01 says they expect to pay every open invoice by the end of November, and ask for the plan only if that is not possible. The message answers only the plan.
2. **The phone call.** Policy 5.1 asks for a call at 35 days (INV-4193). The one message takes its place, and the policy does not say that a message can.

## Verdicts

*Proposed by Claude. The learner's own verdicts are pending.*

| Output | Proposed verdict | Next |
| --- | --- | --- |
| `payment-matches.csv` | **Ready to use** | Ben asks the four customers. The learner has confirmed the three proposed payments |
| `aged-invoices.csv`, `totals.md` | **Ready to use** | The learner adds up the open column |
| `reminders.md`, except Harbourline | **Ready to use** as drafts | Ben checks for later payments, reads and sends |
| `reminders.md`, Harbourline | **Requires human correction** until signed | Rosa decides the two points above, then signs |
| `summary.md` | **Ready to use** | Rosa reads it |

**Reviewed by the learner:** ______________ **on** ______________
