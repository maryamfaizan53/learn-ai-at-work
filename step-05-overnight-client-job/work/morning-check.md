# Morning check: statement pack

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

- **Right customers:** 8 customers with an overdue invoice are in the index, plus Brickyard Bistro (disputed, no reminder). Counted directly from `figures.csv`.
- **Amounts:** Harbourline's balance (10,211.79) re-added by hand from its 5 invoice rows — matches.
- **Stage:** INV-4141 at 72 days overdue correctly lands at the 60-day hold-proposal stage, not higher — the schedule stops at 60 (policy 5.1 has no stage past 60 besides the hold itself).
- **Disputed invoice:** INV-4199 (Brickyard Bistro) is marked "in dispute" and has no reminder — correct per policy 6.2.
- **Who signs:** the hold proposal names the Finance Manager as approver. **Corrected here:** the pack's own statement file (`C001-harbourline-hotels-group.md`) says the Owner must be told, because policy 4.3's 10,000 threshold is checked against the customer's *credit limit* (25,000, above the threshold), not the balance (10,211.79) — this morning check originally said the opposite, checking the balance instead of the limit, and has been fixed to match.
- **Payments (policy 8.1):** Riverside Deli's 495.46 names no invoice, so its reminder is held. Westgate's 2,838.61 and Station Square's 401.05 are applied, and Ben confirms both. See `index.md`, "Needs a person."
- **No personal details:** every letter addresses "the accounts team," no contact names used.
- **Needs a person used, not guessed:** the hold is explicitly marked as a proposal awaiting approval, not treated as already decided.
- **Nothing sent:** every file says "DRAFT, NOT SENT" or has no reminder at all.

**Checked again on 28 December 2026.** Harbourline, Westgate and Riverside were re-added from the corrected `figures.csv`, and the balance and stage of all nine customers agree with it. `chatgpt-review.md` reviewed the first pack, not this one.
