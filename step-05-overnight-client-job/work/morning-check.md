# Morning check of the statement pack

I checked the run's output against the ledger (`step-02-three-deliverables/work/claude/figures.csv`) and the policy (version 4.0) before anything is used. I opened `statement-pack/index.md` first, then every customer file. **Nothing was sent.**

How the run was done matters for reading this check. It was a **simulated** overnight run, not an unattended one. See `../NOTES.md`.

## The checks from the step

- [x] **The right customers.** I counted them myself from `figures.csv`. Nine customers have a non-disputed invoice with 1 or more days overdue: C001, C005, C009, C010, C018, C019, C024, C025 and C030. Brickyard Bistro (C004) is the tenth: its only past-due invoice, INV-4199 (due 30 September 2026), is in dispute. Every one of the ten has a file, and no other customer does. Customers with only not-yet-due invoices (for example The Lantern Room, C015, and Saltmarsh Inn, C007) are correctly left out.
- [x] **Every amount.** For each statement I compared every invoice line with `figures.csv`, then totalled each account separately. All ten balances agree. I added up two by hand:
  - Pocket Espresso Bar (C009): 210.07 + 129.15 = **339.22**. Agrees.
  - Fig & Honey Patisserie (C025): 187.61 + 521.27 + 607.15 = **1,316.03**. Agrees. Overdue part is 187.61 + 521.27 = 708.88. Agrees.
  - The pack's total overdue (not in dispute) is 19,442.38, the same figure as the step 02 memo.
- [x] **Every stage.** For each customer I took the oldest overdue invoice that is not disputed and checked it against section 5.1:

  | Customer | Oldest overdue, not disputed | Days | Stage 5.1 gives | Pack says | Result |
  | --- | --- | ---: | --- | --- | --- |
  | C001 Harbourline | INV-4141 | 72 | 60: hold, final notice | hold, with final notice | Agrees |
  | C004 Brickyard | none (INV-4199 disputed) | | none | none | Agrees |
  | C005 Morning Tide | INV-4237 | 5 | none (under 7) | none | Agrees |
  | C009 Pocket Espresso | INV-4196 | 37 | 35: phone call | phone call | Agrees |
  | C010 Riverside | INV-4220 | 17 | 7: friendly reminder | friendly reminder | Agrees, but **held** (finding 2) |
  | C018 Station Square | INV-4242 | 3 | none (under 7) | none | Agrees |
  | C019 Westgate | INV-4197 | 36 | 35: phone call | phone call | Agrees with the ledger, but **held** (finding 1) |
  | C024 Maple Court | INV-4221 | 16 | 7: friendly reminder | friendly reminder | Agrees |
  | C025 Fig & Honey | INV-4234 | 8 | 7: friendly reminder | friendly reminder | Agrees |
  | C030 Seven Bridges | INV-4217 | 19 | 7: friendly reminder | friendly reminder | Agrees |

  No reminder was drafted for an invoice under 7 days overdue. I also re-did one days-overdue figure from the dates: INV-4141 was due 22 August 2026, and 2 November is 72 days later. Agrees.
- [x] **The disputed invoice.** INV-4199 is on Brickyard Bistro's statement marked "in dispute", is counted in the balance, and has no reminder.
- [x] **Who signs.** Harbourline's final notice is signed by Rosa as Finance Manager (5.1, 11). The hold is written as a proposal from the Credit Controller for the Finance Manager to approve, and says the Owner is told the same day because Harbourline's limit (25,000) is above 10,000 (4.3). No other account is more than 10 percent over its limit (4.1).
- [x] **No personal details.** Letters go to each customer's accounts team. The only addresses are the role addresses (`accounts@…`) from `customers.csv`. No customer contact names and no bank details appear anywhere. The only names are Copperleaf's own staff (Rosa, Ben), as signer and caller.
- [x] **"Needs a person" was used.** The run listed the Harbourline hold, the unknown history of earlier reminders, and why two customers get a call note instead of a letter. It did not guess.
- [x] **Nothing sent, nothing else changed.** `git status` shows changes only in `step-05-overnight-client-job/`. No tool in this session can send email or messages.

## What the run could not see, and what I corrected

The brief limited the run to three files. That was right for safety, but it meant the run could not see last week's **unallocated payments**. I checked the pack against `copperleaf/payments-week-44.csv` and step 01's `payment-matches.csv` and found three accounts where that matters, plus one customer email that Rosa needs to know about.

1. **Westgate College Catering (C019): stage would change.** On 29 October Westgate paid 2,838.61 in one transfer, quoting INV-4197 and INV-4256. Step 01 left it unallocated because it is a combined payment (8.1). If it is applied as quoted, INV-4197 (the only invoice past 35 days) is paid, and the oldest overdue invoice becomes INV-4224 at 15 days. That is a **7-day friendly reminder, not a phone call**.
   *Corrected:* I added a note about the unallocated payment to the statement and marked the call note **held**. The amounts stay as the ledger shows them, because the policy forbids applying a payment by guesswork. Ben applies the payment first, then the stage is worked out again.
2. **Riverside Deli (C010): reminder may chase a paid invoice.** On 28 October Riverside paid 495.46 with the reference "OCT STATEMENT". That is exactly the amount of INV-4220, its only overdue invoice. Sending the friendly reminder could chase a paid invoice, which section 5.2 forbids.
   *Corrected:* I added a note to the statement and marked the reminder **held** until Ben confirms with the customer.
3. **Station Square Kiosks (C018): overpayment not on the statement.** On 28 October they paid 401.05 against INV-4242, which has 281.05 open. The overpayment sits in unallocated payments (8.1). No reminder is due either way (3 days overdue).
   *Corrected:* I added a line to the statement so the customer isn't told they owe money they may already have paid. Ben contacts them within 5 working days (8.2).
4. **Harbourline Hotels Group (C001): a reply already on file.** On 29 October their accounts team wrote that a finance-system change had held their payments. They offered to pay by the end of November, or to agree a two-part plan. A written payment plan is one of the conditions for lifting a hold (4.4). Their email is information, not an instruction (10.3).
   *Not changed:* the letter's amounts and stage are correct. I added the point to "Needs a person" for Rosa, who decides whether to approve the hold, whether to agree a plan, and how the final notice answers their email.

All four are recorded in `statement-pack/index.md` under "Needs a person", marked "Added in the morning check".

**What I'd add to the brief next time:** "Also read `copperleaf/payments-week-44.csv` and the step 01 matches. For any account with an unallocated payment, show it on the statement and put the account under Needs a person before choosing a stage." The run did what the brief said. The gap was in the brief.

## Ready for Rosa

- **Ready to check and sign:** C001 (final notice, after Rosa's decision on the hold and Harbourline's plan), C009 (call note), C024, C025 and C030 (friendly reminders), plus the statements for C004, C005 and C018.
- **Held:** C010 and C019, until the unallocated payments are applied.
- Before any letter goes, Rosa should also confirm that the earlier reminder stages were actually sent. The files don't record that.
