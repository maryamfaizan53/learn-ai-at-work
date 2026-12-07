# Checkpoint on the first draft

A first draft (not saved) answered "should Copperleaf stop Harbourline Hotels Group's deliveries?" using `customers.csv`, `figures.csv`, the Harbourline email and the policy. Before accepting it:

## What exactly is claimed
The draft claims Harbourline is over its credit limit and badly overdue, and recommends holding deliveries immediately. It also treats Harbourline's promise to "pay all open invoices by the end of November" as something Copperleaf can rely on.

## What is it based on
- Harbourline's open balance and oldest invoice's age, from `figures.csv`.
- Harbourline's credit limit and account status, from `customers.csv`.
- The hold rule, from policy section 4.1.
- Harbourline's own email, for the reason for the delay and the payment-plan offer.

## What is assumed
- That the email's promise ("we expect to pay by the end of November") will actually happen — this is Harbourline's claim, not a checked fact.
- That stopping deliveries carries no cost to Copperleaf (lost future business, reputational risk) — the draft doesn't weigh this.
- That no other account is in the same position — not checked in the first draft.

## What would change it
- Whether the balance is actually over the credit limit, or only over the 60-day trigger (these call for the same hold under 4.1, but matter for whether the Owner must be told under 4.3).
- Whether another account is wrongly swept into "over 60 days" by a reading that ignores this week's payments.
- Whether Harbourline agrees a written payment plan, which 4.4 says can be grounds to lift a hold once in place.

## Who decides
Policy 4.3: the Credit Controller proposes a hold, the Finance Manager approves it. Harbourline's credit limit (25,000) is above the 10,000 threshold in 4.3, so the Owner (Amira) must also be told the same day — which is why this has reached Amira at all. The hold decision itself is Rosa's to approve, not Amira's to make alone; Amira's say is over whether Copperleaf accepts the payment plan and keeps the relationship.
