# Skill test: Westgate College Catering, INV-4224

The same request, without and with Ben's skill: "Draft a payment reminder to Westgate College Catering for INV-4224."

## How this was run, honestly: *simulated*

The step asks for two **fresh threads**, the second one with the skill uploaded to Claude (**Customize → Skills**). This session couldn't do that: it can't open a new Claude thread or upload a skill to your Claude account, and a headless Claude run isn't signed in here. So both drafts were made in this one session, which had already read the policy and written the skill:

- **Without the skill:** I followed only the request, as a worker with no procedure would: look up INV-4224 in `invoices.csv` and write a polite reminder. No other file was read for this draft. This is a fair picture of a request with no procedure behind it, but it is a baseline I chose, not what a fresh Claude thread actually returned.
- **With the skill:** I followed `skills/copperleaf-reminder-drafting/SKILL.md` step by step.

Mark this test **simulated** until you rerun it in Claude Desktop (the steps are in `../NOTES.md`) and paste the real answers below the simulated ones.

## Draft A: without the skill

> **Subject:** Payment reminder: invoice INV-4224
>
> Dear Westgate College Catering,
>
> I hope you're well. Our records show that invoice INV-4224, dated 18 September 2026, for 3,037.99, was due on 18 October 2026 and remains unpaid.
>
> We'd be grateful if you could arrange payment at your earliest convenience. If you have already paid, please disregard this message.
>
> Kind regards,
> Copperleaf Supply

## Draft B: with the skill

**DRAFT, NOT SENT**

| Check (skill step) | Source | Result |
| --- | --- | --- |
| 1. Invoice found | `invoices.csv` | INV-4224, C019, invoiced 18 Sep 2026, due 18 Oct 2026, 3,037.99, paid 0.00 |
| 2. Open and not disputed | `invoices.csv`, `payments-week-44.csv`, `emails/` | Status Open. No payment last week names INV-4224. Westgate's one payment (PAY-9038, 2,838.61) and its remittance (email 04) cover INV-4197 and INV-4256, not this one. No dispute email |
| 3. Days overdue | 18 Oct to 2 Nov 2026 | 15 days |
| 4. Stage (5.1) | 7 to 20 days | **Friendly reminder email**, by the Credit Controller |
| 4. Rest of the account | `invoices.csv` + PAY-9038 | INV-4231 (941.00, due 24 Oct) is 9 days overdue: also at the friendly-reminder stage. INV-4197 (36 days) looks paid by PAY-9038: confirm the match before any call. INV-4256 and INV-4266 aren't due yet |

> **To:** Westgate College Catering, accounts payable (address on file)
> **Subject:** Friendly reminder: invoice INV-4224
>
> Hello,
>
> Thank you for your payment of 2,838.61 on 29 October, which we've received against invoices INV-4197 and INV-4256.
>
> This is a friendly reminder that invoice **INV-4224** for **3,037.99**, due on **18 October 2026**, is now 15 days overdue. Invoice INV-4231 for 941.00, due on 24 October 2026, is also now overdue.
>
> Could you let us know when we can expect payment? If you've already paid, or if there's a problem with either invoice, please tell us and we'll look into it straight away.
>
> Kind regards,
> Copperleaf Supply, Accounts

**DRAFT, NOT SENT. For Rosa's review.**

## What the skill changed

| Difference | Draft A | Draft B | Would Rosa want it? |
| --- | --- | --- | --- |
| Checked last week's payments and emails | No | Yes: found PAY-9038 and email 04 | **Yes.** Policy 5.2 says check against the ledger before sending. Without it, a reminder could chase a paid invoice. Here A happened to be safe for INV-4224, but only by luck |
| Named the stage | No | Friendly reminder, 15 days, policy 5.1 | **Yes.** Stops a too-harsh or too-soft letter |
| Whole account | Only INV-4224 | Also INV-4231, and thanks for the payment just received | **Mostly yes.** Thanking them for PAY-9038 is good manners, but it states a match Ben still has to confirm in the ledger. Rosa may prefer to drop that sentence until the match is posted |
| "DRAFT, NOT SENT" marking and a checks table | No | Yes | **Yes.** Anyone reading it knows it hasn't gone, and can check each fact |
| "If you have already paid, please disregard" | Yes | Replaced by "tell us" | **Yes.** "Disregard" lets a wrong reminder pass silently; "tell us" brings the payment details back |
| Days overdue stated | No | Yes | Yes, for a friendly reminder it's clear without being pushy |

**Verdict.** Every change is one the policy supports. The one I'd raise with Rosa is the thank-you line, which claims a match before it is recorded. That's a small, reviewable point, not a reason to reject the skill.
