# Claude's review: the statement pack

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

Two reports: [`checker-customers.md`](checker-customers.md) (invoices one or more days overdue) and [`checker-balances.md`](checker-balances.md) (everything open).

**What the code found:** no exceptions. 15 overdue invoices, 17,765.64, for eight customers. The pack has those eight, and Brickyard Bistro, whose only overdue invoice is in dispute.

- [ ] Compare each balance in `statement-pack/index.md` with `checker-balances.md`.

**Not checked by code:** the invoice lines inside each letter. The index lists customers and not invoices, so the code could not compare it invoice by invoice.
