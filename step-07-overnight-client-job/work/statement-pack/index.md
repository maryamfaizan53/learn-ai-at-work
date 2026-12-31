# Overnight statement pack: index

Run against `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0), as of Monday 2 November 2026.

| Customer | Balance | Oldest days overdue | Stage (policy 5.1) | File |
|---|---|---|---|---|
| Harbourline Hotels Group | 10,211.79 | 72 | **60 — hold (propose)** | `C001-harbourline-hotels-group.md` |
| Westgate College Catering | 4,699.53 | 15 | 7 — friendly reminder | `C019-westgate-college-catering.md` |
| Pocket Espresso Bar | 339.22 | 37 | 35 — phone call | `C009-pocket-espresso-bar.md` |
| Seven Bridges Hostel | 341.14 | 19 | 7 — friendly reminder | `C030-seven-bridges-hostel.md` |
| Riverside Deli | 1,144.43 | 17 | **7 — friendly reminder, ON HOLD** (see below) | `C010-riverside-deli.md` |
| Maple Court Care Home | 2,417.84 | 16 | 7 — friendly reminder | `C024-maple-court-care-home.md` |
| Fig & Honey Patisserie | 1,316.03 | 8 | 7 — friendly reminder | `C025-fig-and-honey-patisserie.md` |
| Morning Tide Coffee | 1,539.89 | 5 | none yet (under 7 days) | `C005-morning-tide-coffee.md` |
| Brickyard Bistro | 1,880.25 | — | **disputed invoice, no reminder** (policy 6.2) | `C004-brickyard-bistro.md` |

## Needs a person

- **Harbourline Hotels Group** is over the 60-day hold trigger (policy 4.1). This pack only **proposes** the hold, per policy 4.3 (Credit Controller proposes, Finance Manager approves); nobody has approved it. Its balance (10,211.79) is under its 25,000 credit limit, so the 10%-over-limit trigger doesn't apply here — only the 60-day trigger does. **Its credit limit (25,000) is above the 10,000 threshold in policy 4.3, so the Owner must also be told the same day** — this is easy to miss if you only check the balance against 10,000 instead of the limit.
- **Riverside Deli's reminder is on hold.** The morning check found an unallocated payment of 495.46, received 28 October, that exactly matches INV-4220 (the invoice the reminder would chase). Ben confirms with the customer before anyone sends anything — a reminder is never sent for an invoice that might already be paid (policy 5.2, 8.1). See `C010-riverside-deli.md`.
- **Station Square Kiosks is not in this pack,** because its payment of 401.05 cleared INV-4242. It paid 120.00 too much. Ben contacts them about that (8.1, 8.2).
- **Westgate College Catering's payment covered two invoices.** Ben confirms the split of 2,838.61 between INV-4197 and INV-4256 before the reminder goes.

**Note on sources:** these three payment findings came from matching `copperleaf/payments-week-44.csv` during the morning check, a file outside the brief's original list (`figures.csv`, `customers.csv`, the policy). They're flagged here rather than left buried in each file, since policy 8.1 requires unmatched/unallocated payments to go to a person, not be guessed either way.

**Corrected on 28 December 2026,** after `figures.csv` was corrected in step 4. The first pack had ten statements and showed INV-4197, INV-4242 and INV-4256 as open.
