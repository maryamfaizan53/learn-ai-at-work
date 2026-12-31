# Claude's review: Harbourline's figures

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** one exception. The balance of 10,211.79 is not a single row in `figures.csv`.

- [ ] It is the sum of Harbourline's five open invoices: 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74. Filter `figures.csv` to C001 and add them. Step 7's `checker-balances.md` has the same balance.

**What the code can't see:** which claims are only Harbourline's own words. `claims.md` marks two of them.
