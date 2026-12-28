# Standing instructions: Copperleaf month-end receivables report

**Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`, and `work/month-end/corrections.csv`.

**Rules:**

1. Apply a payment to an invoice only when the payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms a match a person has checked by hand (policy 8.1). A part payment or an overpayment that names an open invoice of the same payer is applied up to the open amount and listed for Ben to confirm; any excess is unallocated. Hold everything else as unallocated.
2. Age every open invoice as of the run date given to the script.
3. Keep disputed invoices out of the age bands; show their total separately.
4. This is a draft report only. Send nothing, contact nobody.
5. Every run says at the top which files and which policy version it used.
