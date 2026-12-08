# Payments week 44: summary for Rosa

Copperleaf received **42 payments** last week, totaling **31,367.91**. Of these, **35 matched** an open invoice exactly (payer, invoice reference and amount all agree) and **7 need a person** before they can be applied.

## The 7 that need a person

| Payment | Payer | Amount | Reference | Issue | What to do |
|---|---|---|---|---|---|
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | Invoice is already **Paid** (open balance 0.00) | Contact the customer within 5 working days to find out what this is for (policy 8.2) — likely a duplicate payment from their side |
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | Pays only part of the invoice's open balance (100.99) | Record as a partial payment; invoice stays open for the remaining 50.50, chased on the normal schedule |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | More than the invoice's open balance (281.05) | This is an overpayment of 120.00 — record in the unallocated payments account per policy 8.1, don't guess where the extra belongs |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | **Duplicate** — PAY-9001 already paid this exact invoice, same amount | Likely a duplicate bank transfer; contact the customer (policy 8.2) before refunding anything |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | "KESTREL 2211" | Reference isn't a Copperleaf invoice number, and this payer isn't in our customer list | Record as unallocated (policy 8.1); find out which account this belongs to |
| PAY-9037 | Riverside Deli | 495.46 | "OCT STATEMENT" | Reference is a statement, not one invoice number | Likely covers several of Riverside Deli's invoices together — match by hand against their open balance |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | This invoice number doesn't exist in our ledger | Check for a typo in the reference, or treat as unallocated until confirmed |

## What stays Rosa's call every Monday

None of these 7 should be applied automatically — every one needs a judgment the policy reserves for a person: confirming what an unreferenced or wrong-amount payment is actually for (section 8), and never guessing. The 35 exact matches are the ones this kind of job can genuinely save time on.

**Source:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, and `copperleaf/policies/credit-and-collections-policy.md` section 8.
