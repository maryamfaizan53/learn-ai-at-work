# The final 10 percent: reviewing the reminder run

Reviewed against part 4 of `first-10.md`. This first review was made by the same AI that did the run, so it is not independent. The approval line is left for you.

| Check | Result | Evidence |
| --- | --- | --- |
| Each invoice appears once | Pass | 11 rows, 11 different invoice numbers |
| Total re-adds | Failed first, now passes | 1,414.76 + 1,115.12 + 2,583.78 + 210.07 + 129.15 + 2,852.39 + 341.14 + 1,487.44 + 3,037.99 + 941.00 + 187.61 = 14,300.45. The run had written 14,300.99 |
| Days overdue | Pass | INV-4141: 9 days left in August + 30 + 31 + 2 = 72. INV-4206: 27 + 2 = 29. INV-4234: 6 + 2 = 8 |
| Stages match policy 5.1 | Pass | 72 is past 60, 29 is past 21 but not 35, 8 is past 7 but not 21 |
| No disputed invoice | Pass | INV-4199 is only in "Left off" |
| No invoice that was paid last week | Pass | INV-4197, INV-4220 and INV-4242 are only in "Left off", each with its payment |
| Within its authority | Pass | A list and a record were written. The hold is a recommendation |

## Problems found, and where each came from

| Problem | Where it came from | Fix, in that place |
| --- | --- | --- |
| Step 05's list chased INV-4197 and INV-4220, which last week's payments had cleared | **Inputs.** Step 04's `figures.csv` leaves out payments that needed a person, and nobody went back to update it | The scope now names the ledger, the payments and the corrections as sources, not `figures.csv` |
| Nothing shows whether the 45-day notice for INV-4141 was sent | **Inputs.** There is no record of reminders sent | Keep a case file for each matter (step 21) |
| The plan did not say how to treat a part payment or an overpayment | **First 10.** The scope left it open and the worker chose | Add a rule to the weekly brief (step 17) |

The first wrong figure was a sum typed without being computed:

| Problem | Where it came from | Fix |
| --- | --- | --- |
| The list's total said 14,300.99. The 11 rows add to 14,300.45 | **The worker, in the middle.** The rows were right and the total was not worked out from them | Corrected in the list. From step 17, totals are computed by a script from the rows and then re-added a second way |

## Approval

- [ ] Approved / returned with a fix, by ______________ on ______________
