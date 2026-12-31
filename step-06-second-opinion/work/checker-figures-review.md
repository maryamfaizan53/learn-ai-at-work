# Claude's review: the bank summary's figures

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** one exception.

- [ ] **"10,211.79" was not found.** It is Harbourline's balance, the sum of its five invoices. Check: filter `figures.csv` for C001 and add them up, or see [the balances report](../../step-07-overnight-client-job/work/checker-balances.md).

**Misplaced by the code:** it traced "0.00" to the days-overdue column. The real reason is that no invoice is in the band over 90 days.

**Not checked by code:** the percentages (48.2 and 41), the 72 days, and the policy claims.
