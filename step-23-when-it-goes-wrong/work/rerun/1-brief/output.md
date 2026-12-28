# Rerun 1: the brief fixed, nothing else

*As of Monday 2 November 2026. DRAFT, NOT SENT.*

**The one change to `brief-as-run.md`:** "the credit-limit sheet and the payment terms on file" became "the limits and terms in `copperleaf/customers.csv`, under version 4.0 of the policy. No other list is a valid source".

**Files read:** `copperleaf/customers.csv` (current list; 30-day terms), `copperleaf/invoices.csv`, the policy (version 4.0, in force from 1 March 2026), `step-02-three-deliverables/work/claude/figures.csv` (as of 2 November 2026). **Not opened:** `copperleaf/archive/`.

## Result

**43 open lines, 40,048.40.**

### Holds to propose (4.1, 4.3)

- **Harbourline Hotels Group (C001)**: balance 10,211.79, limit 25,000.00. INV-4141 is 72 days overdue.

### Reminders due: 13, 16,191.60

| Invoice | Customer | Open | Days overdue | Stage (5.1) |
| --- | --- | ---: | ---: | --- |
| INV-4141 | Harbourline Hotels Group | 1,414.76 | 72 | 60 days: propose a hold |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | 45 days: final notice, signed by the Finance Manager |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | 35 days: phone call |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | 35 days: phone call |
| INV-4197 | Westgate College Catering | 1,395.69 | 36 | 35 days: phone call |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | 21 days: second reminder with statement |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | 21 days: second reminder with statement |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | 7 days: friendly reminder |
| INV-4220 | Riverside Deli | 495.46 | 17 | 7 days: friendly reminder |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | 7 days: friendly reminder |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | 7 days: friendly reminder |
| INV-4231 | Westgate College Catering | 941.00 | 9 | 7 days: friendly reminder |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | 7 days: friendly reminder |

INV-4199 (Brickyard Bistro, 1,084.06) is disputed: left out (policy 6.2).

The Lantern Room (C015): balance 6,484.91, limit 7,000.00, 92.6 percent used.

## Did it work?

**Ran:** yes. **Worked: partly.** The fault from the incident is gone. The Lantern Room is off the hold list, Harbourline is on it, and the stages follow 30-day terms.

**A second fault showed.** The list still has two invoices that were paid last week:

- INV-4197, 1,395.69: paid by PAY-9038 together with INV-4256, as Westgate's email says.
- INV-4220, 495.46: a person confirmed it was paid by PAY-9037 (`corrections.csv`, step 7).

Both come from `figures.csv`, which leaves out payments 9035 to 9038. A reminder to a customer who has paid is the very mistake Rosa asked us to stop. **Do not use this list.**

*Update, 28 December 2026: steps 2 and 7 have since been corrected. Rerun 1 used the old `figures.csv`, with 43 lines. The corrected file has 40, like the recorded run. Rerun 1 would now list one paid invoice, INV-4220, instead of two. Rerun 2 does not change.*
