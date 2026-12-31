# Payment matching, week 44 (26 to 30 October 2026)

Prepared for Ben, Credit Controller. Draft for a person to check: nothing has been posted, refunded or sent.

## Control totals

| Control | Figure |
| --- | ---: |
| Number of payments | 42 |
| Total received | 31,367.91 |
| Applied to invoices | 29,450.15 |
| Unallocated | 1,917.76 |

Computed with code. Applied 29,450.15 + unallocated 1,917.76 = received 31,367.91.

34 payments match one open invoice exactly by reference, payer and amount (25,784.54). The other 8 are listed next.

## Not an exact match: for Ben to decide or follow up

| Payment | Payer | Received | Applied | Unallocated | What the files show | Question for the customer |
| --- | --- | ---: | ---: | ---: | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | 0.00 | 152.91 | INV-4122 (152.91) is already Paid in full in invoices.csv, so nothing is open. | Was this paid twice by mistake, or is it for another invoice? |
| PAY-9035 | Bluebell Tea House | 50.49 | 50.49 | 0.00 | Part payment: 50.49 of 100.99, so 50.50 stays open on INV-4247. No reason given. | Is the remaining 50.50 coming, or is something wrong with the invoice? |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | 0.00 | 640.00 | KESTREL EVENTS LTD is not in customers.csv, and KESTREL 2211 is not an invoice number. | Who is the payer, and what is the payment for? |
| PAY-9036 | Station Square Kiosks | 401.05 | 281.05 | 120.00 | Overpayment: INV-4242 is 281.05, so 120.00 is over. No reason given in the files read. | What is the extra 120.00 for? |
| PAY-9042 | Little Fern Café | 212.40 | 0.00 | 212.40 | INV-9999 is not in invoices.csv, and no Little Fern Café invoice is for 212.40. | Which invoice did they mean? |
| PAY-9039 | Sunny Side Diner | 792.45 | 0.00 | 792.45 | Second payment of 792.45 quoting INV-4215. PAY-9001 (2026-10-27) already covers that invoice in full. | Was this paid twice by mistake, or is it for something else? |

## Not an exact match by reference, but settled by evidence

| Payment | Payer | Received | Applied to | Evidence |
| --- | --- | ---: | --- | --- |
| PAY-9037 | Riverside Deli | 495.46 | INV-4220: 495.46 | Reference is OCT STATEMENT, with no invoice number. Rosa confirmed INV-4220 on 2026-11-02 (corrections.csv). |
| PAY-9038 | Westgate College Catering | 2,838.61 | INV-4256: 1,442.92; INV-4197: 1,395.69 | One transfer for two invoices. The remittance email gives the same split, and both amounts equal the invoices. |

## How the policy was applied

- Section 8.1: "It is never applied to an invoice by guesswork." Money with no open invoice behind it is therefore unallocated.
- **Assumption to confirm, PAY-9036:** section 8.1 says a payment that is more than the invoice "is recorded in the unallocated payments account". It does not say whether that means the whole payment or only the excess. Here 281.05 is applied and only the extra 120.00 is unallocated. If the whole 401.05 were held, applied would be 29,169.10 and unallocated 2,198.81.
- Section 8.2: the Credit Controller contacts the customer within 5 working days.
- Section 8.3: a refund goes only to the bank account already on file, with the Finance Manager's approval.

## One row per payment

| # | Payment | Date | Payer | Received | Reference | Result | Applied to | Applied | Unallocated |
| ---: | --- | --- | --- | ---: | --- | --- | --- | ---: | ---: |
| 1 | PAY-9020 | 2026-10-26 | Golden Crust Bakery | 259.83 | INV-4240 | Exact | INV-4240: 259.83 | 259.83 | 0.00 |
| 2 | PAY-9023 | 2026-10-26 | Driftwood Beach Café | 186.25 | INV-4227 | Exact | INV-4227: 186.25 | 186.25 | 0.00 |
| 3 | PAY-9024 | 2026-10-26 | Quarry Lane Café | 174.97 | INV-4239 | Exact | INV-4239: 174.97 | 174.97 | 0.00 |
| 4 | PAY-9028 | 2026-10-26 | Brickyard Bistro | 1,318.72 | INV-4264 | Exact | INV-4264: 1,318.72 | 1,318.72 | 0.00 |
| 5 | PAY-9034 | 2026-10-26 | Riverside Deli | 221.09 | INV-4181 | Exact | INV-4181: 221.09 | 221.09 | 0.00 |
| 6 | PAY-9040 | 2026-10-26 | Quarry Lane Café | 152.91 | INV-4122 | Nothing open | None | 0.00 | 152.91 |
| 7 | PAY-9001 | 2026-10-27 | Sunny Side Diner | 792.45 | INV-4215 | Exact | INV-4215: 792.45 | 792.45 | 0.00 |
| 8 | PAY-9002 | 2026-10-27 | Bluebell Tea House | 401.77 | INV-4258 | Exact | INV-4258: 401.77 | 401.77 | 0.00 |
| 9 | PAY-9003 | 2026-10-27 | Peppercorn Noodle Bar | 520.91 | INV-4216 | Exact | INV-4216: 520.91 | 520.91 | 0.00 |
| 10 | PAY-9004 | 2026-10-27 | Greenway Office Cafés | 1,637.58 | INV-4255 | Exact | INV-4255: 1,637.58 | 1,637.58 | 0.00 |
| 11 | PAY-9006 | 2026-10-27 | Corner Cup Coffee Co. | 467.51 | INV-4260 | Exact | INV-4260: 467.51 | 467.51 | 0.00 |
| 12 | PAY-9008 | 2026-10-27 | Lakeview Conference Centre | 1,075.65 | INV-4252 | Exact | INV-4252: 1,075.65 | 1,075.65 | 0.00 |
| 13 | PAY-9014 | 2026-10-27 | Peppercorn Noodle Bar | 852.14 | INV-4243 | Exact | INV-4243: 852.14 | 852.14 | 0.00 |
| 14 | PAY-9021 | 2026-10-27 | Olive & Thyme Kitchen | 1,224.34 | INV-4257 | Exact | INV-4257: 1,224.34 | 1,224.34 | 0.00 |
| 15 | PAY-9022 | 2026-10-27 | Brickyard Bistro | 1,271.27 | INV-4200 | Exact | INV-4200: 1,271.27 | 1,271.27 | 0.00 |
| 16 | PAY-9027 | 2026-10-27 | Ember Grill House | 1,467.27 | INV-4187 | Exact | INV-4187: 1,467.27 | 1,467.27 | 0.00 |
| 17 | PAY-9029 | 2026-10-27 | Golden Crust Bakery | 615.76 | INV-4244 | Exact | INV-4244: 615.76 | 615.76 | 0.00 |
| 18 | PAY-9030 | 2026-10-27 | Hilltop Golf Club | 734.17 | INV-4254 | Exact | INV-4254: 734.17 | 734.17 | 0.00 |
| 19 | PAY-9032 | 2026-10-27 | Little Fern Café | 156.56 | INV-4228 | Exact | INV-4228: 156.56 | 156.56 | 0.00 |
| 20 | PAY-9035 | 2026-10-27 | Bluebell Tea House | 50.49 | INV-4247 | Part payment | INV-4247: 50.49 | 50.49 | 0.00 |
| 21 | PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | Unmatched | None | 0.00 | 640.00 |
| 22 | PAY-9007 | 2026-10-28 | Station Square Kiosks | 270.69 | INV-4235 | Exact | INV-4235: 270.69 | 270.69 | 0.00 |
| 23 | PAY-9013 | 2026-10-28 | Riverside Deli | 186.43 | INV-4210 | Exact | INV-4210: 186.43 | 186.43 | 0.00 |
| 24 | PAY-9015 | 2026-10-28 | Quarry Lane Café | 218.28 | INV-4232 | Exact | INV-4232: 218.28 | 218.28 | 0.00 |
| 25 | PAY-9025 | 2026-10-28 | Greenway Office Cafés | 773.06 | INV-4236 | Exact | INV-4236: 773.06 | 773.06 | 0.00 |
| 26 | PAY-9036 | 2026-10-28 | Station Square Kiosks | 401.05 | INV-4242 | Overpayment | INV-4242: 281.05 | 281.05 | 120.00 |
| 27 | PAY-9037 | 2026-10-28 | Riverside Deli | 495.46 | OCT STATEMENT | Confirmed by Rosa | INV-4220: 495.46 | 495.46 | 0.00 |
| 28 | PAY-9005 | 2026-10-29 | Tall Pines Lodge | 1,678.28 | INV-4259 | Exact | INV-4259: 1,678.28 | 1,678.28 | 0.00 |
| 29 | PAY-9010 | 2026-10-29 | Maple Court Care Home | 1,536.39 | INV-4226 | Exact | INV-4226: 1,536.39 | 1,536.39 | 0.00 |
| 30 | PAY-9011 | 2026-10-29 | Northfield Canteen Services | 1,946.95 | INV-4248 | Exact | INV-4248: 1,946.95 | 1,946.95 | 0.00 |
| 31 | PAY-9012 | 2026-10-29 | Tall Pines Lodge | 941.76 | INV-4253 | Exact | INV-4253: 941.76 | 941.76 | 0.00 |
| 32 | PAY-9016 | 2026-10-29 | Station Square Kiosks | 511.09 | INV-4118 | Exact | INV-4118: 511.09 | 511.09 | 0.00 |
| 33 | PAY-9019 | 2026-10-29 | Sunny Side Diner | 765.27 | INV-4246 | Exact | INV-4246: 765.27 | 765.27 | 0.00 |
| 34 | PAY-9031 | 2026-10-29 | Hilltop Golf Club | 566.42 | INV-4230 | Exact | INV-4230: 566.42 | 566.42 | 0.00 |
| 35 | PAY-9033 | 2026-10-29 | Mango Street Eatery | 542.52 | INV-4267 | Exact | INV-4267: 542.52 | 542.52 | 0.00 |
| 36 | PAY-9038 | 2026-10-29 | Westgate College Catering | 2,838.61 | INV-4256 INV-4197 | Combined | INV-4256: 1,442.92; INV-4197: 1,395.69 | 2,838.61 | 0.00 |
| 37 | PAY-9042 | 2026-10-29 | Little Fern Café | 212.40 | INV-9999 | Unmatched | None | 0.00 | 212.40 |
| 38 | PAY-9009 | 2026-10-30 | Hilltop Golf Club | 881.14 | INV-4241 | Exact | INV-4241: 881.14 | 881.14 | 0.00 |
| 39 | PAY-9017 | 2026-10-30 | Driftwood Beach Café | 469.86 | INV-4229 | Exact | INV-4229: 469.86 | 469.86 | 0.00 |
| 40 | PAY-9018 | 2026-10-30 | Seven Bridges Hostel | 696.54 | INV-4249 | Exact | INV-4249: 696.54 | 696.54 | 0.00 |
| 41 | PAY-9026 | 2026-10-30 | Morning Tide Coffee | 421.62 | INV-4263 | Exact | INV-4263: 421.62 | 421.62 | 0.00 |
| 42 | PAY-9039 | 2026-10-30 | Sunny Side Diner | 792.45 | INV-4215 | Nothing open | None | 0.00 | 792.45 |
| | **Total** | | | **31,367.91** | | | | **29,450.15** | **1,917.76** |

## Files used

- `copperleaf/payments-week-44.csv`
- `copperleaf/invoices.csv` (open amount = amount minus amount_paid)
- `copperleaf/customers.csv` (to check that the payer is the customer on the invoice)
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, section 8
- `copperleaf/emails/04-westgate-remittance.md`
- `step-09-month-end-setup/work/month-end/corrections.csv`
