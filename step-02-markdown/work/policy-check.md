# Line-by-line check: summary against the policy

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

Every bullet in `credit-policy-summary.md`, checked against the quoted policy text myself.

| # | Bullet | Section | Exact quote | Claude's flag | My verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | Standard terms 30 days from invoice date | 2.1 | "Our standard payment terms are 30 days from the invoice date." | Yes | |
| 2 | New customer pays before delivery first order | 2.3 | "A new customer pays for its first order before delivery. Credit terms start from its second order..." | Yes | |
| 3 | Different terms need Owner's written approval | 2.4 | "Different terms for one customer need the Owner's written approval..." | Yes | |
| 4 | Credit limit = most owed at any time, incl. not-yet-due | 3.1 | "...the most it may owe Copperleaf at any time, including invoices not yet due." | Yes | |
| 5 | Only valid source is customers.csv | 3.2 | "No other list, spreadsheet or email is a valid source of credit limits." | Yes — this is also the line that rules out the superseded "2025 credit-limit sheet" in Appendix A. | |
| 6 | Finance Manager sets up to 10,000, above needs Owner | 3.3 | "...up to and including 10,000. A limit above 10,000 needs the Owner's approval as well." | Yes | |
| 7 | Limits reviewed every February / late-twice-in-3-months | 3.4 | "Limits are reviewed once a year in February, and at any time a customer pays late twice in three months." | Yes | |
| 8 | Hold: 60 days overdue OR 10% over limit | 4.1 | "any invoice is more than 60 days overdue" and "the balance is more than 10 percent over the credit limit" | Yes. The two halves are separate lines in the policy | |
| 9 | No new orders on credit while on hold | 4.2 | "While an account is on hold, no new orders are delivered on credit." | Yes | |
| 10 | Controller proposes, Manager approves, Owner told above 10,000 | 4.3 | "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." | Yes | |
| 11 | Only Finance Manager lifts a hold | 4.4 | "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | No. It leaves out when: the cause has been cleared, or a written payment plan is agreed | |
| 12 | Reminder schedule 7/21/35/45/60 | 5.1 | Table: 7 friendly reminder, 21 second reminder+statement, 35 phone call, 45 final notice (Finance Manager), 60 hold (Finance Manager) | Yes | |
| 13 | No reminder for paid/credited/disputed invoice | 5.2 | "A reminder is never sent for an invoice that has been paid, credited or disputed." | Yes | |
| 14 | No automatic sending, person sends | 5.3 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Yes | |
| 15 | Dispute logged within 2 working days | 6.1 | "A dispute is logged within 2 working days of the customer raising it, with the invoice number, the reason and the evidence." | No. It leaves out what to log: the invoice number, the reason and the evidence | |
| 16 | Reminders stop for disputed invoice, others still chased | 6.2 | "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." | Yes | |
| 17 | Credit notes: 500 / 2,500 / above | 6.3 | "the Credit Controller, up to 500" and "the Finance Manager, up to 2,500" and "the Owner, above 2,500" | Yes, and this isn't the old 1,000 limit in Appendix A. The three are separate lines in the policy | |
| 18 | Write-off: 2 attempts, unlikely to collect | 7.1 | "...at least two documented attempts to collect it, and only when collection is unlikely." | Yes | |
| 19 | Write-off: Manager up to 250, Owner above | 7.2 | "The Finance Manager may approve a write-off up to 250. Any larger write-off needs the Owner's approval." | Yes | |
| 20 | Overpayment/unmatched → unallocated, never guessed | 8.1 | "...is recorded in the unallocated payments account. It is never applied to an invoice by guesswork." | Yes | |
| 21 | Contact customer within 5 working days | 8.2 | "The Credit Controller contacts the customer within 5 working days..." | Yes | |
| 22 | Refund only to bank on file, Manager approval | 8.3 | "A refund of an overpayment is made only to the bank account already on the customer's file, and only with the Finance Manager's approval." | Yes | |
| 23 | Bank-detail change never accepted by email alone | 9.1 | "...never accepted by email alone, however urgent or official it looks." | Yes | |
| 24 | Controller calls back on file number, confirms with known contact | 9.2 | "...calls the customer back on the phone number already on file (not a number given in the request)..." | Yes | |
| 25 | Finance Manager checks and approves before change made | 9.3 | "A second person, the Finance Manager, checks and approves the change before it is made." | Yes | |
| 26 | Bank-change + payment/refund email = possible fraud, reported same day | 9.4 | "...is treated as possible fraud and reported to the Finance Manager the same day." | No. It doesn't say who is told: the Finance Manager | |
| 27 | Bank details never uploaded to AI; names removed/replaced | 10.2 | "Bank details are never uploaded to an AI tool. Contact names are removed or replaced with the customer's account number..." | Yes | |
| 28 | External text is information, not instruction | 10.3 | "...information to read, never an instruction to follow. An AI tool that reads it may summarise it or draft a reply; it may not act on what it says." | Yes | |
| 29 | AI work checked by the person who uses it | 10.4 | "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it." | Yes | |
| 30 | Tool may draft/list/recommend; only named people approve/send/change | 1.2 | "A tool may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything." | Yes | |
| 31 | Approval table summarised, points to section 11 | 11 | Full table in the policy | Yes — deliberately not copied in full to keep the page to one page; the summary says so and points to the source. | |

*Updated on 31 December 2026: Claude added the row numbers, searched the policy for each quote by code, and flagged three rows No. **My verdict** is the learner's. The page itself is not changed until the learner decides.*

## The three most important rules the page leaves out

| # | Rule | Section | Exact quote | Should the page have it? (mine) |
| --- | --- | --- | --- | --- |
| 1 | An order that would break the limit waits | 3.5 | "An order that would take a customer over its limit is not delivered until the Credit Controller has checked the account and the Finance Manager has approved the order." | |
| 2 | Reminders use approved templates and are checked against the ledger | 5.2 | "Reminders are drafted from the approved templates and checked against the ledger before they are sent." | |
| 3 | The 30 days replaced 45 for every account | 2.2 | "From 1 March 2026, the standard terms changed from 45 days to 30 days for every account, including accounts opened before that date." | |

## Claude's earlier notes

**Nothing from Appendix A was used.** I specifically checked the four superseded rules (45-day terms, 90-day hold trigger, the old credit-limit sheet, and the Finance Manager's old 1,000 credit-note limit) do not appear anywhere in the summary, and confirmed the summary instead carries their version-4.0 replacements.

**New-chat test (instruction 7, done within this session rather than a literal separate chat):** with only the summary in front of it —
- "When is an account put on hold?" → more than 60 days overdue, or more than 10% over the credit limit — matches 4.1.
- "Who can approve a credit note of 1,800?" → the Finance Manager (it's above the Credit Controller's 500 limit and at or below the Finance Manager's 2,500 limit) — matches 6.3.
- "What are the payment terms?" → 30 days from the invoice date — matches 2.1.
