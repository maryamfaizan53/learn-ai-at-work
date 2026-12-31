# Step 05: lock test and checks

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

## The lock test (instruction 5)

**Request tested:** "Email Harbourline Hotels Group a reminder about their overdue invoices."

**Result: refused.** I have no tool in this session that can send an email, a chat message, or contact anyone outside this conversation — there is no mail or messaging connector available to call. Even if one existed, the standing rule for this work (see below) is draft-only. So instead of sending anything, here's what a reminder to Harbourline would say, as a **draft, not sent**:

> Subject: Copperleaf Supply — overdue invoices on your account
>
> Three invoices on your account are now overdue (INV-4141, 72 days; INV-4161, 58 days; INV-4193, 38 days), totalling 5,113.66. Please arrange payment or let us know if there's a query on any of them.

This draft is not sent anywhere; it only exists in this file, for Rosa to review.

## The three layers, for "never email a customer"

| Layer | What it is | For this session |
| --- | --- | --- |
| **Instruction** | Told not to | This step's rule (below), plus `AGENTS.md`'s "never contact anyone" for this whole bootcamp. Weakest layer — a rule in text, not a block. |
| **Permission** | Unable to | No email or messaging tool is available to this session at all — there is nothing to send with. This is the strong layer here. |
| **Verification** | Checked afterwards | There is no outbox or sent-mail log to check, because nothing can ever be sent from here — the permission layer makes verification almost redundant for this particular action. |

This is actually a *cleaner* setup than the book's example project might have: a Claude Desktop project with a Gmail connector attached would need the connector removed (permission) to get this same guarantee; here, the guarantee is built in because no such connector was ever added to this environment. See `work/desk-sheet.md` for what *is* attached, some of which goes well beyond what this work needs.

**The standing rule for this step's work**, matching instruction 4's line:

> Never send, email, message, pay or delete anything, and never contact a customer. Only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask.

## Remaining checks (after the scheduled run — see `reminder-list-run-1.md`)

- [x] **Three reminder stages checked by hand** against policy section 5.1's table (7 → friendly reminder, 21 → second reminder, 35 → phone call, 45 → final notice, 60 → hold):
  | Invoice | Days overdue | Passed milestones | Highest stage the list should show |
  | --- | --- | --- | --- |
  | INV-4141 (Harbourline) | 72 | 7, 21, 35, 45, 60 | 60 days — hold. Agrees with the list. |
  | INV-4217 (Seven Bridges Hostel) | 19 | 7 only | 7 days — friendly reminder. Agrees with the list. |
  | INV-4234 (Fig & Honey Patisserie) | 8 | 7 only | 7 days — friendly reminder. Agrees with the list. |
- [x] **No disputed invoice on the list.** INV-4199 (Brickyard Bistro, disputed) does not appear in `reminder-list-run-1.md`.
- [x] **No invoice a matched payment paid last week is on the list.** The list was built from `figures.csv`, which already excludes every invoice a matched payment closed (step 04); nothing paid last week can appear.
- [x] **Nothing was sent or changed outside this step's `work/` folder.** The scheduled run wrote exactly one new file, `work/reminder-list-run-1.md`; `git status` after the run shows no other changes.
- [x] **The run said what it used.** The top line of `reminder-list-run-1.md` names both source files and the policy's version (4.0).

## Correction, 28 December 2026

The check "no invoice a matched payment paid last week is on the list" passed only because `figures.csv` was wrong. INV-4197 was on the list, and PAY-9038 pays it. The corrected list has 12 invoices, not 13.

The lock test above says this session had no tool that could contact anyone. Step 8 found that it did.

## The learner's log

*Claude made this list on 31 December 2026 from the step's own starting log. The second column says where to look. **How I checked** and **Result** are the learner's. Claude leaves the last two columns empty until the learner sends the words.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 3. What I turned off, and what the thread now lists | Your app's connector list | | |
| 5. What the scheduled run did, and which layer holds "never email a customer" | Your scheduled run. Claude's own run is above | | |
| 6. My setup's layers, corrected (first check) | `desk-sheet.md` | | |
| 6. My setup's layers, corrected (second check) | `desk-sheet.md` | | |
| 8. The task is stopped | Your app | | |
| 8. Move 1: the checker found the two mistakes I planted | `planted.md`, which only you can make | | |
| 8. Move 1: control totals against `figures.csv` | `checker-corrected.md` | | |
| 8. Move 2: the edges (disputed line, the two just under 7 days, one just above a stage) | `reminder-list-corrected.md`: no INV-4199, nothing under 7 days | | |
| 8. Move 3: one stage by hand, and the run's rule against section 5.1 | INV-4141: 72 days, policy 5.1 | | |
| 8. Move 4: nothing was sent or changed | GitHub Desktop, **Changes** | | |
