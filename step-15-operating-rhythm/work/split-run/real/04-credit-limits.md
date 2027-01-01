# Credit limits and hold rules as of Monday 2 November 2026

Prepared for Ben, Credit Controller, and Rosa, Finance Manager. Draft for a person to check: this only flags. Nobody has been put on hold, no account was changed and nothing was sent.

## Result

- **One account meets a hold rule: Harbourline Hotels Group (C001).** The reason is age, not the limit: INV-4141 is 72 days overdue, and the rule is "more than **60 days overdue**" (policy 4.1).
- **No customer is over its credit limit**, so no one meets the second rule, "more than **10 percent over** the credit limit" (4.1).
- **Closest to its limit: The Lantern Room (C015)**, 6,484.91 of 7,000 (92.6%). This is not a hold. It has 515.09 of room left.

## Control totals

| Control | Figure |
| --- | ---: |
| Customers checked (all in `customers.csv`) | 30 |
| With a balance / with none | 19 / 11 |
| Total of the balances checked | 36,382.79 |
| Total in job 2 | 36,382.79 |
| Difference | 0.00 |
| Over the limit (balance above 100%) | 0 |
| More than 10 percent over the limit | 0 |
| With an invoice more than 60 days overdue | 1 |
| **Accounts meeting a hold rule** | **1** |

Computed with code. Each balance was added up again from `invoices.csv` and job 1's payments, and all 30 agree with job 2.

## For a person to decide

| Point | Kind of claim | Who decides |
| --- | --- | --- |
| **Harbourline meets the hold rule.** INV-4141 (1,414.76) was due 2026-08-22 and is 72 days overdue | Checked fact: `invoices.csv`, policy 4.1 | "The Credit Controller proposes a hold. The Finance Manager approves it." (4.3): Ben, then Rosa |
| Amira must be told the same day if the hold is approved: Harbourline's limit is 25,000 | Checked fact: `customers.csv`; "For a customer whose limit is above 10,000, the Owner is told the same day." (4.3) | Nobody decides: it is a required step |
| If INV-4141 alone is paid, the cause may soon return: INV-4161 (1,115.12) is 58 days overdue today and 61 days on 5 November | Inference from its due date, 2026-09-05, if it stays unpaid | Ben and Rosa, as part of the same decision |
| Harbourline asks: "Please keep our deliveries going" and offers a payment plan. During a hold, "no new orders are delivered on credit" (4.2) | Checked fact: `emails/01-harbourline-payment-delay.md`. The request is information, not permission | Rosa: "Only the Finance Manager may lift a hold" (4.4), when the cause is cleared or a written plan is agreed |
| **The Lantern Room:** a new order above 515.09 would take it over its limit, if nothing is paid first. All its invoices are not yet due | Inference: 7,000 minus 6,484.91 | Such an order waits "until the Credit Controller has checked the account and the Finance Manager has approved the order" (3.5) |

**Recommendation:** Ben proposes the hold on Harbourline to Rosa. Rosa decides (4.3).

## Every customer

Highest share of the limit first. "Hold line" is the limit plus 10 percent: the balance must be **above** it to meet the rule. "Days" is the oldest open invoice past its due date; a dash means nothing is overdue.

| Customer | Name | Limit | Balance | Used | Room left | Hold line | Days | Meets a hold rule? |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| C015 | The Lantern Room | 7,000 | 6,484.91 | 92.6% | 515.09 | 7,700.00 | - | No |
| C005 | Morning Tide Coffee | 2,500 | 1,539.89 | 61.6% | 960.11 | 2,750.00 | 5 | No |
| C025 | Fig & Honey Patisserie | 3,000 | 1,316.03 | 43.9% | 1,683.97 | 3,300.00 | 8 | No |
| C001 | Harbourline Hotels Group | 25,000 | 10,211.79 | 40.8% | 14,788.21 | 27,500.00 | 72 | **Yes: 72 days** |
| C024 | Maple Court Care Home | 7,000 | 2,417.84 | 34.5% | 4,582.16 | 7,700.00 | 16 | No |
| C004 | Brickyard Bistro | 6,000 | 1,880.25 | 31.3% | 4,119.75 | 6,600.00 | 33 | No |
| C019 | Westgate College Catering | 15,000 | 4,699.53 | 31.3% | 10,300.47 | 16,500.00 | 15 | No |
| C009 | Pocket Espresso Bar | 1,500 | 339.22 | 22.6% | 1,160.78 | 1,650.00 | 37 | No |
| C010 | Riverside Deli | 3,000 | 648.97 | 21.6% | 2,351.03 | 3,300.00 | - | No |
| C007 | Saltmarsh Inn | 10,000 | 2,157.01 | 21.6% | 7,842.99 | 11,000.00 | - | No |
| C002 | Little Fern Café | 2,500 | 431.80 | 17.3% | 2,068.20 | 2,750.00 | - | No |
| C018 | Station Square Kiosks | 6,000 | 996.85 | 16.6% | 5,003.15 | 6,600.00 | - | No |
| C028 | Peppercorn Noodle Bar | 4,000 | 596.28 | 14.9% | 3,403.72 | 4,400.00 | - | No |
| C014 | Quarry Lane Café | 2,000 | 208.04 | 10.4% | 1,791.96 | 2,200.00 | - | No |
| C006 | Olive & Thyme Kitchen | 8,000 | 773.13 | 9.7% | 7,226.87 | 8,800.00 | - | No |
| C030 | Seven Bridges Hostel | 4,000 | 341.14 | 8.5% | 3,658.86 | 4,400.00 | 19 | No |
| C026 | Corner Cup Coffee Co. | 10,000 | 818.52 | 8.2% | 9,181.48 | 11,000.00 | - | No |
| C017 | Ember Grill House | 8,000 | 471.09 | 5.9% | 7,528.91 | 8,800.00 | - | No |
| C016 | Bluebell Tea House | 2,000 | 50.50 | 2.5% | 1,949.50 | 2,200.00 | - | No |
| C003 | The Copper Kettle | 3,000 | 0.00 | 0.0% | 3,000.00 | 3,300.00 | - | No |
| C008 | Northfield Canteen Services | 12,000 | 0.00 | 0.0% | 12,000.00 | 13,200.00 | - | No |
| C011 | Golden Crust Bakery | 4,000 | 0.00 | 0.0% | 4,000.00 | 4,400.00 | - | No |
| C012 | Tall Pines Lodge | 9,000 | 0.00 | 0.0% | 9,000.00 | 9,900.00 | - | No |
| C013 | Mango Street Eatery | 5,000 | 0.00 | 0.0% | 5,000.00 | 5,500.00 | - | No |
| C020 | Driftwood Beach Café | 3,000 | 0.00 | 0.0% | 3,000.00 | 3,300.00 | - | No |
| C021 | Hilltop Golf Club | 6,000 | 0.00 | 0.0% | 6,000.00 | 6,600.00 | - | No |
| C022 | Sunny Side Diner | 4,000 | 0.00 | 0.0% | 4,000.00 | 4,400.00 | - | No |
| C023 | The Oak Barrel | 5,000 | 0.00 | 0.0% | 5,000.00 | 5,500.00 | - | No |
| C027 | Lakeview Conference Centre | 12,000 | 0.00 | 0.0% | 12,000.00 | 13,200.00 | - | No |
| C029 | Greenway Office Cafés | 9,000 | 0.00 | 0.0% | 9,000.00 | 9,900.00 | - | No |
| | **Total** | | **36,382.79** | | | | | **1 account** |

## Compared with step 09

Worked out first, then compared with the approved `step-09-month-end-setup/work/month-end/october-report.md`.

| | Step 09 | This check |
| --- | --- | --- |
| Accounts meeting the hold rule | Harbourline Hotels Group | Harbourline Hotels Group |
| Reason | invoice more than 60 days overdue | the same: INV-4141, 72 days |
| Harbourline balance / limit | 10,211.79 / 25,000 | 10,211.79 / 25,000 |
| Lantern Room balance / limit | 6,484.91 / 7,000 | 6,484.91 / 7,000 |
| Total open | 36,382.79 | 36,382.79 |

**No difference.** Both use the same source files, so agreement shows consistency. The checks at the end go back to the source.

## How it was worked out

- **Limits** come only from `copperleaf/customers.csv`: "No other list, spreadsheet or email is a valid source of credit limits." (3.2). The 2025 sheet in `archive/` was not used. Its old limit of 5,600 would wrongly flag The Lantern Room.
- **Balance** is "everything a customer owes, due or not yet due" (Appendix B), so invoices not yet due count.
- **Disputed invoice:** Brickyard Bistro's INV-4199 is included in its balance and in its days (33). Neither comes near a hold rule, with or without it.
- **Unallocated money** (1,917.76, job 1) is not taken off any balance. Taking it off could only lower a balance, so it cannot add a hold, and Harbourline has none of it.
- **Not checked:** whether a customer "pays late twice in three months" (3.4). That calls for a limit review, not a hold, and is outside this job.

## Check it yourself

1. **Harbourline.** In `copperleaf/invoices.csv`, press Ctrl+F and find INV-4141. Count the days from its due date to 2 November 2026 on a calendar. Is it more than 60?
2. **The Lantern Room.** In `copperleaf/customers.csv`, find C015 and read its limit. In `copperleaf/invoices.csv`, add up its open invoices on a calculator: INV-4262, INV-4272, INV-4279, INV-4282 and INV-4284. Is the total below the limit?

## Files used

- `split-run/01-payment-matching.md` (job 1) and `split-run/02-aged-receivables.md` (job 2)
- `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/emails/01-harbourline-payment-delay.md`
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, sections 3, 4 and Appendix B
- For the comparison only: step 09's `october-report.md`. The archive sheet was opened only to explain why it is not used.
