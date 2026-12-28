# Rerun 2: the inputs fixed as well

*As of Monday 2 November 2026. DRAFT, NOT SENT.*

**The one change since rerun 1:** open invoices come from the checked list in `step-21-recurring-work/work/runs/monday-report/aged-invoices.csv`, not from step 2's `figures.csv`.

**Files read:** `copperleaf/customers.csv` (current list), `copperleaf/invoices.csv`, the policy (version 4.0, in force from 1 March 2026), and that aged list (as of 2 November 2026). **Not opened:** `copperleaf/archive/`.

## Result

**39 open lines, 36,382.79.**

### Holds to propose (4.1, 4.3)

- **Harbourline Hotels Group (C001)**: balance 10,211.79, limit 25,000.00. INV-4141 is 72 days overdue.

### Reminders due: 11, 14,300.45

| Invoice | Customer | Open | Days overdue | Stage (5.1) |
| --- | --- | ---: | ---: | --- |
| INV-4141 | Harbourline Hotels Group | 1,414.76 | 72 | 60 days: propose a hold |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | 45 days: final notice, signed by the Finance Manager |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | 35 days: phone call |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | 35 days: phone call |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | 21 days: second reminder with statement |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | 21 days: second reminder with statement |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | 7 days: friendly reminder |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | 7 days: friendly reminder |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | 7 days: friendly reminder |
| INV-4231 | Westgate College Catering | 941.00 | 9 | 7 days: friendly reminder |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | 7 days: friendly reminder |

INV-4199 (Brickyard Bistro, 1,084.06) is disputed: left out (policy 6.2).

The Lantern Room (C015): balance 6,484.91, limit 7,000.00, 92.6 percent used.

The messages themselves are already drafted in `step-21-recurring-work/work/runs/monday-report/reminders.md`, for the same 11 invoices.

## Did it work?

**Ran:** yes. **Worked:** yes, against these checks:

- Same 11 invoices and the same 14,300.45 as the step 15 reminder list.
- One hold to propose, under policy 4.1: an invoice more than 60 days overdue.
- The Lantern Room is under its limit.
- No paid or disputed invoice is listed.

Rosa still decides the hold (4.3), and Ben still reads every reminder (5.3).
