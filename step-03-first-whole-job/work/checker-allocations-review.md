# Claude's review: the allocations

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** two exceptions. Nothing is applied to either row.

- [ ] **"INV-4256 INV-4197 isn't in the invoices file".** This is PAY-9038, one payment for two invoices, written in one cell. The checker reads the cell as one number. Check: look for each number in `copperleaf/invoices.csv`.
- [ ] **"INV-9999 isn't in the invoices file".** This is PAY-9042. Check: look for INV-9999 in the ledger.

**Read with care:** the report says "Payments with something applied: 42". It counts the rows, also those with 0.00.
