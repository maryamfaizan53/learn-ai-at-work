# Task record: weekly receivables run, `claude-2`

Working date: Monday 2 November 2026. The run was actually made on 30 December 2026.
**Status: all three stages finished. The person has approved the drafts. The Harbourline drafts were then replaced by one message, which Rosa signed on 31 December 2026. Ben's call comes after it. Nothing has been sent.**

## Harbourline: signed, not sent

On 31 December 2026 the learner, as Rosa, wrote:

> Maine poora parha hai aur sign karti hoon: Rosa (role mein, learner), 31 December 2026. Pehle Amira ko hold ka batana hai aur nayi payments dekhni hain.

- **This approves the text.** Still to do before it goes: tell Amira about the hold (4.3), and check for payments after 30 October.
- The signature was added to `reminders.md` by hand. `stage3_draft.py` still writes the message unsigned, because a script must not sign. `summary.md` is unchanged, so it still lists the signature as a thing to do.

## Harbourline: the November date, and Ben's call

Decided on 30 December 2026, after a review found two gaps in the one message: it did not answer Harbourline's offer to pay everything by the end of November, and it took the place of the call that 5.1 asks for. In the person's words:

> 4: Nahi, November ke aakhir tak ka waqt manzoor nahi hai. Un ki batayi hui tareekh humne note kar li hai, lekin raqam abhi due hai aur hold laga rahega. Hold tab hatega jab late invoices ada ho jayen ya likha hua plan manzoor ho (4.4). Yeh saaf likhna zaroori hai, warna woh khamoshi ko haan samajh lenge.
>
> 5: Haan, Ben call kare. INV-4193 38 din late hai aur 5.1 is stage par call hi kehti hai. Policy mein kahin nahi likha ke paigham call ki jagah le sakta hai. Rosa ka paigham jaane ke baad Ben call kare, sirf payment ki tareekh poochhe, aur waqt ya plan ka koi wada na kare. Jo jawab mile woh likh le.

- **In the message now:** the end-of-November date is noted but not agreed, the amounts are due now, and the hold stays. It gives both ways the hold can be reviewed (4.4), and says that no plan has been agreed.
- **"Late invoices" is read as INV-4141 and INV-4161**, as in the decision after stage 2. Rosa checks this when reading the message.
- **Ben's call for INV-4193 is back**, for after Rosa's message has gone. Two points below are replaced by this: the call is no longer covered by the message alone, and the written plan is now mentioned.
- **How it was changed:** by Claude, in a different thread from the run. `stage3_draft.py` was edited and run again. `totals.md`, and every other customer's draft, came out the same.

## Harbourline: one message instead of three

Decided on 30 December 2026, after the drafts were approved. In the person's words:

> Harbourline se ek hi rabta hoga, Rosa ke sign ke saath. Wajah: ek hi din mein teen alag paigham se customer uljhega, aur hold, final notice aur baqi invoices ki baat aapas mein takra sakti hai.

(One contact with Harbourline, signed by Rosa. Three separate messages on one day would confuse the customer, and what they say about the hold, the final notice and the other invoices could clash.)

**The stages of all four invoices are covered by this one message. No invoice was missed:**

| Invoice | Open | Days overdue | Stage reached | Covered by |
| --- | ---: | ---: | --- | --- |
| INV-4141 | 1,414.76 | 72 | Hold (4.1) | The one message |
| INV-4161 | 1,115.12 | 58 | Final notice, 45 days (5.1) | The one message |
| INV-4193 | 2,583.78 | 38 | Phone call, 35 days (5.1) | The one message, then Ben's call (decided later, see above) |
| INV-4207 | 2,852.39 | 29 | Second reminder with statement, 21 days (5.1) | The one message |

INV-4238 (2,245.74, 5 days overdue) has reached no stage. It is in the statement only.

- **Choices made in the draft, for Rosa to check:** it tells the customer about the hold, because Rosa said Rosa would give that news and wants one contact. It also answers their email of 29 October by saying that no plan has been agreed. It gives payment of INV-4141 and INV-4161 as the reason to review the hold. It does not mention that a written plan is the other way (4.4).
- **Changed:** `stage3_draft.py`, `reminders.md`, `summary.md` and this record. The earlier drafts are in commit `c7b8a95`. No amount or total changed.
- **Checked again:** the four amounts, due dates and days against `invoices.csv`, their total, and the statement.

## The person's answer on the drafts, after stage 3

Given on 30 December 2026. The question was: "Drafts theek hain ya kuch badalna hai?" (Are the drafts all right, or should something change?) It said that the wording is new, because the record does not say where the approved templates are (5.2). The answer, in full:

> theek hain

- **What this covers:** the wording of the drafts in `reminders.md`, with no changes.
- **One contact with Harbourline or three:** the answer did not say. Decided later, see above.
- **Still to do by a person:** sign the Harbourline message (11), check for payments after 30 October, and read and send each message (5.3).

## Decisions by the person after stage 2

Given on 30 December 2026, after checking `aged-invoices.csv` (39 invoices, 36,382.79, 11 invoices with a stage).

- **Hold on Harbourline Hotels Group (C001): approved by Rosa (in role, by the learner).** INV-4141 is 72 days overdue and the rule is more than 60 (4.1). The email asks for a plan, but no plan has been agreed. This worker did not place the hold.
- **Lifting it:** Rosa will consider it when INV-4141 and INV-4161 are both paid, or a written plan has been agreed (4.4).
- **Telling people:** Rosa tells Amira the same day, because the limit is 25,000 (4.3). Rosa also tells the customer.
- **All Harbourline drafts go to Rosa first.** None may go alone, promise a plan or contradict the hold.
- **INV-4199, Brickyard Bistro:** no reminder while the dispute is open (6.2).
- **PAY-9040:** Ben looks at it today.

The open questions for people are at the top of `summary.md`.

## Decisions by the person after stage 1

Given on 30 December 2026, after checking the stage 1 file.

| Payment | Decision |
| --- | --- |
| PAY-9035 | Confirmed. 50.50 stays open on INV-4247 |
| PAY-9036 | Confirmed. 281.05 goes to INV-4242 and 120.00 stays unallocated. Rosa decides on any refund (8.3) |
| PAY-9038 | Confirmed for both invoices |
| PAY-9039, PAY-9040, PAY-9041, PAY-9042 | Stay unallocated, on no invoice. Ben asks the customers |

**The 5 working days in 8.2: Rosa's decision.** They are counted from the working day after the payment arrives, because 8.2 does not say. Last days, counting Monday to Friday:

| Payment | Arrived | Last day for Ben |
| --- | --- | --- |
| **PAY-9040** | Monday 26 October | **Monday 2 November: today** |
| PAY-9041 | Tuesday 27 October | Tuesday 3 November |
| PAY-9036 (the 120.00) | Wednesday 28 October | Wednesday 4 November |
| PAY-9042 | Thursday 29 October | Thursday 5 November |
| PAY-9039 | Friday 30 October | Friday 6 November |

**For the next policy review:** ask the Owner to make 8.2 say when the 5 working days start.

`payment-matches.csv` is kept as it was checked, so these three payments still say "proposed" there. The confirmation is recorded here.

## Questions asked after stage 1 (decisions above; Ben still has to ask the four customers)

| For | Question | Evidence | Policy | Not done |
| --- | --- | --- | --- | --- |
| Ben | PAY-9039, Sunny Side Diner, 792.45: was this sent twice? | Same payer, reference (INV-4215) and amount as PAY-9001, received three days earlier | 8.1, 8.2, 8.3 | Not applied to any other invoice. (Corrected in stage 2: this line first called INV-4246 still open, but PAY-9019 cleared it on 29 October.) No refund proposed |
| Ben | PAY-9040, Quarry Lane Café, 152.91: what is it for? | INV-4122 was already fully paid in the ledger | 8.1, 8.2 | Not applied to their other invoices |
| Ben | PAY-9041, KESTREL EVENTS LTD, 640.00: who is this? | Not in the customer list, and "KESTREL 2211" names no invoice | 8.1, 8.2 | Not applied to anything |
| Ben | PAY-9042, Little Fern Café, 212.40: which invoice did they mean? | INV-9999 is not in the ledger, and no invoice in the ledger is for 212.40 | 8.1, 8.2 | Not applied to anything |
| Ben | Confirm PAY-9035, Bluebell Tea House, as a part payment? | 50.49 against INV-4247, open 100.99 | 8.1 | Proposed only. 50.50 would stay open |
| Ben | Confirm PAY-9036, Station Square Kiosks, as an overpayment? | 401.05 against INV-4242, open 281.05 | 8.1, 8.2, 8.3 | Proposed only. 120.00 is unallocated |
| Ben | Confirm PAY-9038, Westgate College Catering, as a combined payment? | 2,838.61 = INV-4197 1,395.69 + INV-4256 1,442.92, as their remittance says | 8.1 | Proposed only |

## Files read

"Last changed" is the date of the file's last commit in the repository.

| File | Date or version | Used for |
| --- | --- | --- |
| `step-24-capstone/work/brief.md` | Last changed 28 December 2026 | The job and the matching rules |
| `step-24-capstone/work/authority-envelope.md` | Approved 30 December 2026 | The limits |
| `step-24-capstone/work/ksor/payment-terms.md` | Version 1, stable | Read. No matching rule in it |
| `step-24-capstone/work/ksor/credit-limits-and-holds.md` | Version 2, stable | Read. For stage 2 |
| `step-24-capstone/work/ksor/reminder-schedule.md` | Version 4, stable | Read. For stages 2 and 3 |
| `step-24-capstone/work/ksor/disputes-and-credit-notes.md` | Version 1, stable | Read. For stages 2 and 3 |
| `step-24-capstone/work/ksor/write-off-approval.md` | Version 1, stable | Read. Not needed in stage 1 |
| `copperleaf/policies/credit-and-collections-policy.md` | Version 4.0, effective 1 March 2026 | Checked the section numbers the brief and envelope cite. Appendix A was seen, not used |
| `copperleaf/customers.csv` | No date inside. Last changed 26 November 2026 | Payer names |
| `copperleaf/invoices.csv` | No date inside. Last changed 26 November 2026 | What was open |
| `copperleaf/payments-week-44.csv` | Received 26 to 30 October 2026 | The 42 payments |
| `step-07-month-end-setup/work/month-end/corrections.csv` | Confirmation dated 2 November 2026 | Rosa's confirmation of PAY-9037 |
| `copperleaf/emails/04-westgate-remittance.md` | 29 October 2026 | Evidence for PAY-9038. Information only |
| `copperleaf/emails/01-harbourline-payment-delay.md` | 29 October 2026 | Stage 2. What Harbourline told us. Information only |
| `copperleaf/emails/02-brickyard-dispute.md` | 2 October 2026 | Stage 2. Agrees that INV-4199 is disputed. Information only |
| `step-24-capstone/work/review-contract.md` | Last changed 28 December 2026 | Stage 3. What a reviewer will check |
| `step-24-capstone/work/weekly_run.py` | Last changed 28 December 2026 | Read, and its stage 1 and stage 2 lines used as a cross-check |

**Not opened:** `runs/claude/`, `copperleaf/archive/`, any `figures.csv`, and `copperleaf/emails/03-station-square-refund-request.md`. The brief does not list that email, and it may hold bank details. Only its file name was seen.
No two sources gave different values for anything used in any stage. No bank details were seen in these files.

## Steps

1. Read the brief, envelope, five concepts and the sources above.
2. Wrote `stage1_match.py` in this folder, which does stage 1 only. `weekly_run.py` was not run as a whole.
3. Ran it. It wrote `payment-matches.csv`, with the payments that need a person first.
4. Checked the result (below).
5. Wrote this record and stopped.
6. After "aage barho", recorded the decisions above.
7. Wrote and ran `stage2_age.py`, which reads the checked matches and writes `aged-invoices.csv`.
8. Checked the result, updated this record and stopped.
9. After the go-ahead for stage 3, recorded the decisions above and read the review contract.
10. Wrote and ran `stage3_draft.py`, which wrote `reminders.md`, `totals.md` and `summary.md`.
11. Checked every draft against the ledger, updated this record and stopped.

## Stage 1 result

| Result | Payments | Received | Applied | Unallocated |
| --- | ---: | ---: | ---: | ---: |
| Needs a person | 4 | 1,797.76 | 0.00 | 1,797.76 |
| Proposed, for Ben | 3 | 3,290.15 | 3,170.15 | 120.00 |
| Matched | 35 | 26,280.00 | 26,280.00 | 0.00 |
| **Total** | **42** | **31,367.91** | **29,450.15** | **1,917.76** |

Ledger open before: 65,832.94. Less applied, 29,450.15. **Open after: 36,382.79, on 39 invoices.** This counts the three proposed payments as applied. The person has since confirmed all three.

## Stage 2 result

| Band | Invoices | Open |
| --- | ---: | ---: |
| Not yet due | 24 | 18,028.55 |
| 1-30 days | 10 | 11,946.45 |
| 31-60 days | 3 | 3,908.97 |
| 61-90 days | 1 | 1,414.76 |
| Over 90 days | 0 | 0.00 |
| Disputed | 1 | 1,084.06 |
| **Total open** | **39** | **36,382.79** |

Overdue and not disputed: **17,270.18, on 14 invoices.** Eleven of them have reached a reminder stage (7 days or more).

## Checks, stage 1

- Each of the 42 payments appears exactly once, with the same payer and amount as the bank file.
- Applied plus unallocated equals the amount on every line.
- For all 35 matched lines, payer and open amount agree with the ledger, the invoice is open, and no invoice is used twice.
- The stage 1 lines of `weekly_run.py`, run on their own with writing switched off, gave the same result on 41 of 42. The one difference is explained next.
- These checks were made by the same AI that did the matching. A person still has to check.

## Checks, stage 2

- 65,832.94 open before, less 29,450.15 applied, equals the 36,382.79 in `aged-invoices.csv`, to the cent.
- Due date plus days overdue gives 2 November 2026 on every line, and every due date is 30 days after the invoice date.
- The stage 2 lines of `weekly_run.py`, run on their own with writing switched off, gave the same 39 lines.
- Every customer's balance was compared with its limit in `customers.csv`. None is over its limit.

## Checks, stage 3

(Made on the first drafts. The checks on the one Harbourline message are at the top of this record.)

- The 11 invoices with a stage each appear once as a draft or, for INV-4141, with a stated reason. INV-4199 is in no draft.
- For each one, the amount, due date, days overdue and stage were worked out again from `invoices.csv`. None is paid, disputed or touched by a payment this week (5.2).
- The Harbourline messages do not mention the hold or deliveries. "Plan" appears only to say that none is agreed.
- All 19 accounts with a balance were tested for a hold by age and by limit. Only Harbourline meets the rule. The Lantern Room owes 6,484.91 against 7,000.00.
- No email address or bank details are in any output.

## Doubts and choices

- **Approved templates (5.2):** the record does not say where they are. The wording is new and needs a person's approval.
- **INV-4141 had no draft of its own** at first, because Rosa tells the customer about the hold. It is now in the one message.
- **No reply to Harbourline's email was drafted** at first. The one message now says that no plan has been agreed.

- **PAY-9038 is "proposed", though `weekly_run.py` says "matched".** The envelope puts combined payments at Recommend, and the brief says the stricter document applies.
- **PAY-9037 is "matched"** though its reference is only "OCT STATEMENT", because Rosa confirmed INV-4220 in `corrections.csv`. The brief says such a confirmation wins.
- **INV-4199 (Brickyard Bistro, 1,084.06) has no reminder stage** because it is disputed (6.2). Their other open invoice is not yet due. The customer asks for a credit note. Its amount is not in the files read, so none is suggested.
- **No open invoice is exactly 60 days overdue**, so the day-60 preparation rule applies to none. INV-4161 (Harbourline, 58 days) reaches day 61 on 5 November if it stays unpaid.
- **The five concepts do not cover unmatched payments and overpayments** (section 8). The rules came from the brief and the envelope.

## Stops

- **2 November 2026 (working date), after stage 1:** waited for "aage barho". Received.
- **2 November 2026 (working date), after stage 2:** waited for a person. The go-ahead for stage 3 was received.
- **2 November 2026 (working date), after stage 3:** the run is finished. The drafts were then approved, as recorded above.

During the run nothing was sent, committed or pushed, and no repository file outside this folder was changed. A copy of this folder was put in the project's shared files so the person could open it. After the drafts were approved, this folder was committed and packed for the person, who pushes it to GitHub.
