# Aged receivables as of Monday 2 November 2026

Prepared for Rosa, Finance Manager. Draft for a person to check: nothing has been posted or sent, and no reminder or credit limit work is included.

## Result

Copperleaf's customers owe **36,382.79** on 39 invoices, after last week's payments. Of this, **17,270.18** (14 invoices) is overdue and not disputed. The oldest invoice is INV-4141 (Harbourline Hotels Group), 72 days overdue.

## Control totals

| Control | Invoices | Amount |
| --- | ---: | ---: |
| Open before the payments (amount minus amount_paid) | 77 | 65,832.94 |
| Payments applied (job 1) | 39 touched: 38 cleared, 1 part paid | 29,450.15 |
| **Open now** | **39** | **36,382.79** |

Computed with code: 65,832.94 minus 29,450.15 = 36,382.79. No payment is larger than the open amount of its invoice.

Another 1,917.76 was received but is not applied to any invoice (job 1, policy 8.1). It is **not** taken off the totals here.

## By age

| Age band | Invoices | Amount open |
| --- | ---: | ---: |
| Not yet due | 24 | 18,028.55 |
| 1 to 30 days overdue | 10 | 11,946.45 |
| 31 to 60 days overdue | 3 | 3,908.97 |
| 61 to 90 days overdue | 1 | 1,414.76 |
| Over 90 days overdue | 0 | 0.00 |
| Disputed, on its own line (INV-4199) | 1 | 1,084.06 |
| **Total** | **39** | **36,382.79** |

INV-4199 (Brickyard Bistro) is 33 days past its due date. It is kept out of the bands because `invoices.csv` marks it Disputed. With it, everything past its due date is 18,354.24.

## By customer

Largest balance first.

| Customer | Name | Not yet due | 1-30 | 31-60 | 61-90 | Disputed | Total | Oldest days overdue |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C001 | Harbourline Hotels Group | - | 5,098.13 | 3,698.90 | 1,414.76 | - | 10,211.79 | 72 |
| C015 | The Lantern Room | 6,484.91 | - | - | - | - | 6,484.91 | - |
| C019 | Westgate College Catering | 720.54 | 3,978.99 | - | - | - | 4,699.53 | 15 |
| C024 | Maple Court Care Home | 930.40 | 1,487.44 | - | - | - | 2,417.84 | 16 |
| C007 | Saltmarsh Inn | 2,157.01 | - | - | - | - | 2,157.01 | - |
| C004 | Brickyard Bistro | 796.19 | - | - | - | 1,084.06 | 1,880.25 | - |
| C005 | Morning Tide Coffee | 1,337.17 | 202.72 | - | - | - | 1,539.89 | 5 |
| C025 | Fig & Honey Patisserie | 607.15 | 708.88 | - | - | - | 1,316.03 | 8 |
| C018 | Station Square Kiosks | 996.85 | - | - | - | - | 996.85 | - |
| C026 | Corner Cup Coffee Co. | 818.52 | - | - | - | - | 818.52 | - |
| C006 | Olive & Thyme Kitchen | 773.13 | - | - | - | - | 773.13 | - |
| C010 | Riverside Deli | 648.97 | - | - | - | - | 648.97 | - |
| C028 | Peppercorn Noodle Bar | 596.28 | - | - | - | - | 596.28 | - |
| C017 | Ember Grill House | 471.09 | - | - | - | - | 471.09 | - |
| C002 | Little Fern Café | 431.80 | - | - | - | - | 431.80 | - |
| C030 | Seven Bridges Hostel | - | 341.14 | - | - | - | 341.14 | 19 |
| C009 | Pocket Espresso Bar | - | 129.15 | 210.07 | - | - | 339.22 | 37 |
| C014 | Quarry Lane Café | 208.04 | - | - | - | - | 208.04 | - |
| C016 | Bluebell Tea House | 50.50 | - | - | - | - | 50.50 | - |
| | **Total** | **18,028.55** | **11,946.45** | **3,908.97** | **1,414.76** | **1,084.06** | **36,382.79** | |

19 customers owe something. 11 owe nothing: The Copper Kettle (C003), Northfield Canteen Services (C008), Golden Crust Bakery (C011), Tall Pines Lodge (C012), Mango Street Eatery (C013), Driftwood Beach Café (C020), Hilltop Golf Club (C021), Sunny Side Diner (C022), The Oak Barrel (C023), Lakeview Conference Centre (C027), Greenway Office Cafés (C029).

"Oldest days overdue" leaves out the disputed invoice.

## Compared with your step 04 figures

Worked out first from the inputs, then compared with `step-04-three-deliverables/work/claude/figures.csv`.

| Figure | Step 04 | Now | Difference |
| --- | ---: | ---: | ---: |
| Open invoices | 40 | 39 | -1 |
| Total open | 36,878.25 | 36,382.79 | -495.46 |
| Not yet due | 18,028.55 | 18,028.55 | 0.00 |
| 1 to 30 days | 12,441.91 | 11,946.45 | -495.46 |
| 31 to 60 days | 3,908.97 | 3,908.97 | 0.00 |
| 61 to 90 days | 1,414.76 | 1,414.76 | 0.00 |
| Disputed | 1,084.06 | 1,084.06 | 0.00 |
| Overdue, not disputed | 17,765.64 | 17,270.18 | -495.46 |

**There is one difference, and it has one cause: INV-4220 (Riverside Deli, 495.46, 17 days overdue).** In step 04 its payment, PAY-9037, was held, because Rosa wrote to hold it "until Ben confirms with the customer what it pays" (`step-04-three-deliverables/start/rosas-decisions.md`). It was then confirmed for INV-4220 (`step-09-month-end-setup/work/month-end/corrections.csv`), so job 1 applied it. Neither figure is a mistake: step 04 is before the confirmation, and this list is after it.

The other 39 invoices match step 04 on customer, due date, amount and band. The total also equals the one approved in `step-09-month-end-setup/work/test-and-approval.md` (36,382.79).

## What needs a person

| Point | Kind of claim | Who decides |
| --- | --- | --- |
| Harbourline's INV-4141 is 72 days overdue, past the hold trigger: "any invoice is more than **60 days overdue**" (policy 4.1) | Checked fact: `invoices.csv`, due 2026-08-22 | Rosa: "The Credit Controller proposes a hold. The Finance Manager approves it." (4.3). Amira is told the same day, because the limit is 25,000 (4.3) |
| Harbourline's INV-4161 is 58 days overdue and passes 60 days on 5 November if it stays unpaid | Inference from its due date, 2026-09-05 | The same hold decision |
| PAY-9036 (Station Square): 281.05 is applied to INV-4242 and 120.00 is held. Job 1 listed this as an assumption, but Rosa has already decided it this way | Checked fact: `rosas-decisions.md` | Settled by Rosa |
| The disputed invoice stays at its full 1,084.06 until a credit note is approved | Assumption: the value of the damaged cases is not in the files | Ben up to 500, Rosa up to 2,500 (6.3) |

## Every open invoice

Oldest first. A minus number means days left until the due date.

| Invoice | Customer | Due date | Days overdue | Band | Amount open |
| --- | --- | --- | ---: | --- | ---: |
| INV-4141 | Harbourline Hotels Group (C001) | 2026-08-22 | 72 | 61-90 | 1,414.76 |
| INV-4161 | Harbourline Hotels Group (C001) | 2026-09-05 | 58 | 31-60 | 1,115.12 |
| INV-4193 | Harbourline Hotels Group (C001) | 2026-09-25 | 38 | 31-60 | 2,583.78 |
| INV-4196 | Pocket Espresso Bar (C009) | 2026-09-26 | 37 | 31-60 | 210.07 |
| INV-4199 | Brickyard Bistro (C004) | 2026-09-30 | 33 | Disputed | 1,084.06 |
| INV-4206 | Pocket Espresso Bar (C009) | 2026-10-04 | 29 | 1-30 | 129.15 |
| INV-4207 | Harbourline Hotels Group (C001) | 2026-10-04 | 29 | 1-30 | 2,852.39 |
| INV-4217 | Seven Bridges Hostel (C030) | 2026-10-14 | 19 | 1-30 | 341.14 |
| INV-4221 | Maple Court Care Home (C024) | 2026-10-17 | 16 | 1-30 | 1,487.44 |
| INV-4224 | Westgate College Catering (C019) | 2026-10-18 | 15 | 1-30 | 3,037.99 |
| INV-4231 | Westgate College Catering (C019) | 2026-10-24 | 9 | 1-30 | 941.00 |
| INV-4234 | Fig & Honey Patisserie (C025) | 2026-10-25 | 8 | 1-30 | 187.61 |
| INV-4237 | Morning Tide Coffee (C005) | 2026-10-28 | 5 | 1-30 | 202.72 |
| INV-4238 | Harbourline Hotels Group (C001) | 2026-10-28 | 5 | 1-30 | 2,245.74 |
| INV-4245 | Fig & Honey Patisserie (C025) | 2026-10-31 | 2 | 1-30 | 521.27 |
| INV-4247 | Bluebell Tea House (C016) | 2026-11-04 | -2 | Not yet due | 50.50 |
| INV-4251 | Corner Cup Coffee Co. (C026) | 2026-11-06 | -4 | Not yet due | 818.52 |
| INV-4262 | The Lantern Room (C015) | 2026-11-12 | -10 | Not yet due | 1,245.69 |
| INV-4265 | Station Square Kiosks (C018) | 2026-11-14 | -12 | Not yet due | 474.49 |
| INV-4266 | Westgate College Catering (C019) | 2026-11-15 | -13 | Not yet due | 720.54 |
| INV-4268 | Ember Grill House (C017) | 2026-11-18 | -16 | Not yet due | 471.09 |
| INV-4269 | Morning Tide Coffee (C005) | 2026-11-18 | -16 | Not yet due | 429.66 |
| INV-4270 | Station Square Kiosks (C018) | 2026-11-19 | -17 | Not yet due | 522.36 |
| INV-4271 | Little Fern Café (C002) | 2026-11-19 | -17 | Not yet due | 431.80 |
| INV-4272 | The Lantern Room (C015) | 2026-11-20 | -18 | Not yet due | 1,614.43 |
| INV-4273 | Riverside Deli (C010) | 2026-11-20 | -18 | Not yet due | 412.23 |
| INV-4274 | Morning Tide Coffee (C005) | 2026-11-21 | -19 | Not yet due | 537.74 |
| INV-4275 | Saltmarsh Inn (C007) | 2026-11-21 | -19 | Not yet due | 2,157.01 |
| INV-4276 | Peppercorn Noodle Bar (C028) | 2026-11-22 | -20 | Not yet due | 596.28 |
| INV-4277 | Quarry Lane Café (C014) | 2026-11-25 | -23 | Not yet due | 208.04 |
| INV-4278 | Fig & Honey Patisserie (C025) | 2026-11-25 | -23 | Not yet due | 607.15 |
| INV-4279 | The Lantern Room (C015) | 2026-11-25 | -23 | Not yet due | 1,974.83 |
| INV-4280 | Maple Court Care Home (C024) | 2026-11-26 | -24 | Not yet due | 930.40 |
| INV-4281 | Olive & Thyme Kitchen (C006) | 2026-11-26 | -24 | Not yet due | 773.13 |
| INV-4282 | The Lantern Room (C015) | 2026-11-27 | -25 | Not yet due | 360.92 |
| INV-4283 | Brickyard Bistro (C004) | 2026-11-27 | -25 | Not yet due | 796.19 |
| INV-4284 | The Lantern Room (C015) | 2026-11-28 | -26 | Not yet due | 1,289.04 |
| INV-4285 | Riverside Deli (C010) | 2026-11-29 | -27 | Not yet due | 236.74 |
| INV-4286 | Morning Tide Coffee (C005) | 2026-11-29 | -27 | Not yet due | 369.77 |
| **Total** | | | | | **36,382.79** |

## How it was worked out

- Amount open = `amount` minus `amount_paid` in `invoices.csv`, minus what job 1 applied.
- Days overdue = 2 November 2026 minus the due date. Every due date is 30 days after the invoice date, as policy 2.1 says.
- The bands and the separate line for disputed invoices follow step 04 and `copperleaf/README.md`. The policy itself does not set age bands.

## Check it yourself

1. **The part payment.** In `copperleaf/invoices.csv`, find INV-4247 with Ctrl+F and read its amount. In `copperleaf/payments-week-44.csv`, find INV-4247 and read the payment. Take one from the other on a calculator. Does it equal the amount in the list above?
2. **The oldest age.** In `copperleaf/invoices.csv`, find the due date of INV-4141. Count the days from there to 2 November 2026 on a calendar. Does it equal the days in the list above, and is it more than 60?

## Files used

- `copperleaf/invoices.csv`, `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0
- `split-run/01-payment-matching.md` (job 1)
- For the comparison only: `step-04-three-deliverables/work/claude/figures.csv`, `step-04-three-deliverables/start/rosas-decisions.md`, `corrections.csv` and `test-and-approval.md` from step 09
