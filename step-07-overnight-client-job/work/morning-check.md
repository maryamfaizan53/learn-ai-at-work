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

## The learner's log

*Claude made this list on 31 December 2026 from the step's own starting log. The second column says where to look. **How I checked** and **Result** are the learner's. Claude leaves the last two columns empty until the learner sends the words.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 3. What the cloud project can reach, and what it can't | Your cloud project. Not set up | | |
| 7. Move 1: control totals and the number of statements | `checker-review.md`: 9 statements | | |
| 7. Move 2: every stage against step 05 | `statement-pack/index.md` against step 5's corrected list | | |
| 7. Move 3: the edges (disputed only, under 7 days only, one of each) | Brickyard (disputed), Harbourline (several stages) | | |
| 7. Move 4: Harbourline's balance against Step 00 check 1 | `checker-balances.md`: 10,211.79 | | |
| 7. Move 5: who signs the final notice and the hold | `statement-pack/C001-harbourline-hotels-group.md` | | |
| 7. Move 6: no contact name, `@` or `bank` in a letter | Ctrl+F in the letters | | |
| ➕ 8. Instructions or memory? | A fresh thread. Not run | | |
| Second opinion: what I accepted, and how I corrected it | `chatgpt-review.md`. A fresh AI reviewer wrote it, not ChatGPT | | |
