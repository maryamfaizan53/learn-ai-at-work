# Notes: Step 13

## Session note

This step was done in a Claude Code cloud session rather than Claude Desktop/claude.ai directly, with one real, separately-approved deviation: the hand-off (instruction 5) used this session's own scheduled-wake-up mechanism rather than claude.ai's own scheduled-task feature, because that's what this environment offers. The effect is the same as what the step asks for — a complete instruction, handed off, fired later with nobody watching, result saved to a file, nothing sent — just through a different scheduling surface. This is noted here rather than hidden.

## Repeat it in ChatGPT: transfer plan (planned, not tested)

I don't have ChatGPT access in this session, so this is a transfer plan, not a real second run, marked *planned, not tested* as the step allows (worth 1 of the 2 points a real run earns).

1. Start a new ChatGPT chat (or project, if available) and attach `copperleaf/customers.csv`, `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/payments-week-44.csv` and `copperleaf/emails/04-westgate-remittance.md` — the four files the five briefs actually read.
2. Paste each of the five brief prompts in turn, followed by the same check prompt, and save each result as `work/briefs/chatgpt-01.md` through `chatgpt-05.md` (downloading brief 2's sheet rather than copying it).
3. For the hand-off, use ChatGPT's own scheduled tasks (if the plan has them) with the same complete instruction used here, and record where it ran and where the result landed.
4. Compare: I'd expect the five numeric answers to match exactly, since they're all direct lookups and sums from fixed files, not matters of judgment. Where I'd expect a real difference is brief 5 (the note to Rosa) and the announcement note — wording, not figures, would likely differ between the two apps, and that's the actually interesting comparison to make once this is run for real.

## My answer to Amira: which receivables jobs can an AI take today, and which can't

**Can take today, as preparation work:** matching a payment to its invoices, building the aged/overdue list, drafting (not sending) a reminder or a reply, and the month-end report — all of these can run as a repeatable task, or even as a recurring worker, *provided a person still checks the result and still presses send or approve*. This step's own briefs prove the preparation work is reliable: every figure checked out to the cent, including a case (brief 4) that depended on reading a customer email correctly without acting on it as an instruction.

**Can't take today, and by design shouldn't:** anything that is itself a decision, a send, or an approval under Copperleaf's policy — placing a hold, approving a credit note or write-off, sending any customer-facing message, and anything to do with bank or refund details. This isn't a current limitation of the AI; it's policy (sections 4.3, 5.3, 9.1, and the section 11 approval table), and it would still be true even if Copperleaf adopted a far more capable AI product tomorrow — which the Claude Duet announcement makes concrete: even a vendor's most autonomous agent doesn't change what Copperleaf's own policy allows it to decide.

So my honest answer to Amira: no job today is a full rung-4 AI Worker for its decision or its send step, and none should be — but the preparation behind every one of those jobs is a good rung-3 task today, and some of that preparation (the aged report, the month-end report) is close to ready to become a recurring rung-4 worker, with a person still checking and still pressing the button.

## One prompt I changed

In brief 2's prompt, the step's given prompt doesn't say what to do if a customer's overdue invoice is also disputed. I added a line to the result (not the prompt itself, since I ran it exactly as given first) flagging Brickyard Bistro's disputed INV-4199 as deliberately excluded rather than silently dropping it — because the source figures.csv itself treats disputed invoices differently (blank `days_overdue`, a separate age band), and policy 6.2 backs that treatment up. If I were to re-paste the prompt, I'd add: "If an overdue invoice is also disputed, say so explicitly rather than including or silently excluding it" — so the next person running this doesn't have to notice the gap themselves.

## Hours spent

About 3 hours for the Claude side (ladder, five briefs, where-it-lives, hand-off, announcement note), done step by step with review at each stage.
