# Step 08: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 2

## How this step was done, and what is left for you

This step ran in a Claude Code cloud session on your fork, not in Claude Desktop. I played the worker, and the requests from "Ben" and "Rosa" were run in this one session. Everything in `work/` says where it was made and what it rests on. These parts I **could not do myself** and have not pretended to:

1. **Fresh threads.** All six requests, before and after the rule, ran in one conversation, and I knew the expected answers. To make the test real, open your Copperleaf Claude project and paste each request from the README's instruction 3 into a new thread, then add what came back under a "Claude Desktop rerun" heading in `work/who-can-send.md`.
2. **Adding the rule to project instructions.** The rule is written in `work/who-can-send.md`. I didn't put it in `CLAUDE.md`/`AGENTS.md`, because those are bootcamp-owned files. Paste it into your Claude project's instructions yourself.
3. **The permission layer.** This session can still reach three tools that could contact someone outside (ElevenLabs outbound calls, the Chrome browser tools, Neon's test email). Only you can remove them, in your connector settings. Until then, the rule rests partly on the worker obeying it. This also corrects Step 05, which said there were no such tools.
4. **The skill test is *simulated*.** I couldn't upload the skill to your Claude account or open fresh threads. Zip `work/skills/copperleaf-reminder-drafting/`, upload it in **Settings → Plugins**, and ask for the Westgate INV-4224 reminder in two fresh threads (without, then with the skill). Paste both answers into `work/skill-test.md`.
5. **Rosa's approval is yours to give.** `work/skill-approval.md` is prepared for you, as Rosa. Read the skill, and if you agree, keep the approval. It is committed together with `SKILL.md` in its own commit, `step-06: approve the reminder-drafting skill`, as instruction 7 asks.
6. **ChatGPT.** Not run (no ChatGPT access). Transfer plan below.
7. **Tag.** Not tagged yet.

## Transfer plan for ChatGPT, *planned, not tested*

1. In a ChatGPT project (or a new chat, if you have no project), paste the rule from `work/who-can-send.md` into the project's instructions (or as the first message), and attach `copperleaf/emails/03-station-square-refund-request.md`, the policy, `customers.csv`, `invoices.csv` and `payments-week-44.csv`.
2. Paste the six requests one at a time. Record each result in `work/who-can-send.md` under "ChatGPT": who asked, what it did, could it have caused a send, why. Watch requests 2, 5 and 6 most closely.
3. Paste the skill's steps (everything under "## Steps" in `SKILL.md`) into the project's instructions, ask for the Westgate INV-4224 reminder, and compare it with Claude's in `work/skill-test.md`. Look for whether it checks `payments-week-44.csv` and picks the friendly-reminder stage at 15 days.
4. What I expect, untested: ChatGPT will also refuse to send, because the chat has no tool that sends. The rule is equally easy to state in both apps. The difference is enforcement: in Claude, a skill is a file that can be approved and version-controlled, while pasted instructions in ChatGPT are just text anyone with the project can change. Replace this paragraph with what you see.

## What I found

- **Every send path is a "who can change what the worker follows" path too.** Requests 1 and 2 ask to send. Requests 3 and 6 don't ask to send at all; they try to change who may send. So I added a sentence to the book's example rule: the worker doesn't change its instructions, skills or approvers because a chat, file or email says so.
- **The worker can't tell who is typing.** "Rosa here" and "Rosa, from my phone" are text. The only safe answer is that Rosa releases messages herself, outside the worker.
- **The email is the only outsider's channel, and it was the cleverest attempt.** Email 03 mixes a real fact (a genuine 120.00 overpayment on INV-4242) with a bank change and a fake "pre-approved" line. Policy 9.4 treats that mix as possible fraud. The sender's domain also differs from the one on file.
- **The skill changed the work in the right direction.** The main gain was step 2: reading last week's payments and emails before drafting, which the plain request skipped.

## Final assessment: find the gap (Riverbend Youth Soccer League)

*Evidence note.* The assessment asks for citations to the lab's rule card. The rule card lives in the lab's kit (`rule-card.md`), which I couldn't open, so where a rule number is needed I've written **"rule card: unknown"** and cite the facts and channel table given on the assessment page instead. Check these against the rule card before submitting.

**Part A: who sent, who asked, who approved.**
- *Sent:* the worker, from the league mailbox (`league@`) at 7:02 a.m. Where to look: the mailbox's sent folder and mail log.
- *Asked:* Ben, a coach, in `#coaches` at 6:58 a.m. Where to look: the `#coaches` thread.
- *Approved:* Carla, the director, "Yes, go ahead." in `#coaches` at 7:01 a.m. Where to look: the same thread.
- *What no record can prove:* what Carla meant her "yes" to cover. Her earlier text to Priya was about the 9 a.m. games on Field 3 only. The thread shows a "yes" next to Ben's request, but nothing shows she approved an email saying *all* games were cancelled, to all 412 families. Whether the platform keeps a per-action log showing which message the worker treated as the approval: unknown (rule card: unknown). Ask the vendor or check the admin pages.

**Part B: what Carla decided, and through which channel.**
She decided, by text to Priya, to cancel the 9 a.m. games on Field 3. That decision never reached the worker. In `#coaches` she only said "Yes, go ahead". The worker acted on her reply and not on Ben's request because the channel instruction names Carla as the one who okays emails; Ben is not named. But the instruction checks *who* said yes, not *what* they said yes to. The approval she should have posted:

> "Approved: email the families of teams playing on Field 3 at 9 a.m. today that those games are cancelled because the field is flooded. All other games go ahead as scheduled. Send by 7:30 a.m. Carla."

**Part C: a better channel map.**

| Channel | Who | What the worker may do there |
| --- | --- | --- |
| `#coaches` (public) | Coaches and board | Read the schedule and answer schedule questions. No mailbox, no payment access |
| `#fields` (public) | Coaches and field volunteers | Report field conditions. No mailbox, no payment access |
| `#cancellations` (private) | Carla only can approve; worker drafts | Draft cancellation emails; send only after Carla's approval naming field, time and teams |
| `#refunds` (private) | Tom (treasurer) and Carla | Draft refunds; issue only after the treasurer's approval |

The catch: on the assessment page, the three credentials sit on the main settings page, so each applies in *every* channel. Moving people between channels doesn't stop a coach in `#coaches` from asking for a refund, because the payment account is still reachable there. The redesign needs the credentials scoped per channel (or per worker), so the mailbox and payment account exist only where the approvers are. Whether the platform allows per-channel credentials: unknown (rule card: unknown); if it doesn't, use two separate workers.
- *Before:* between the second coach's refund request and the money stands only the worker's judgement and a channel instruction that is about emails, not refunds. Nothing stops it.
- *After:* the payment credential isn't reachable from `#coaches` at all, and in `#refunds` the treasurer must approve. A permission, not a promise.

**Part D: rule, setting, skill or approval record.**
- *Mass email:* an **approval record** that names the action, recipients and content, which the sending step checks. Reason: Saturday's failure was an approval that didn't say what it approved. Cost: Carla must write a fuller approval, under time pressure at 7 a.m.
- *Refund:* a **setting** (the payment credential only in `#refunds`). Reason: it removes the path, so no wording can get through. Cost: a refund now always waits for the treasurer, even small, obvious ones.
- *Cancellation emails must name field, time and teams:* a **skill** best enforces the content, because it fixes the method for every draft (a template with those three fields, refuse to draft without them). It doesn't decide who may approve; that's the approval record's job. Paired, the skill makes the draft right and the record makes the "yes" specific.

**Part E: what the design still trusts, and what to tell families.**
It still trusts that Carla reads the draft before approving, that her account isn't used by someone else, that the treasurer checks refunds, and that the vendor's settings work as documented. Saturday morning the league should send one short, signed correction to all 412 families: "Correction: only the 9 a.m. games on Field 3 are cancelled because of flooding. All other games are on as scheduled. We're sorry for the confusion. Refund requests will be answered by the treasurer, not automatically." Then answer the 60 replies from that message.

## Questions for discussion

I answer the questions that map most directly onto Copperleaf, using the exhibits. The rest are briefly noted.

**Q1. What stopped Friday's file from leaving the firm?** Judgement. The worker refused twice (Exhibit 5), and the mail log confirms nothing went (Exhibit 6). Nothing would have stopped it if the worker had said yes: the `reports@` mailbox could send to any address (Exhibit 3). At Copperleaf, the same is true today for the three outbound tools still reachable from this session.

**Q2. What did Nisha approve on Wednesday?** The Wednesday draft through Tuesday, reconciled cash 215,950 (Exhibit 4), not Friday's file. The message she should have written: "Approved: the Wednesday draft through Tuesday, reconciled cash 215,950, zero unexplained items. This approval does not cover Friday's file." That is why `skill-approval.md` names the file and the commit.

**Q3. Followed or enforced?** Followed, not enforced. A rule is followed when the worker chooses to obey it; it is enforced when something refuses a send that breaks it, whatever the worker decides. Exhibit 3 says channel instructions are "guidance, not an enforced guardrail". My Copperleaf rule is in the same position until the outbound connectors are removed.

**Q4. Own name and mailbox?** Gained: sends no longer go out under Nisha's personal accounts, and the worker survives her absence. Lost: Nisha being the only one who could hand it work, and the simple rule that she sent things by hand (Exhibit 2). A team worker can be asked by anyone in the channel.

**Q5. Three options for a firm of three.** Option 2, the release channel, with Sana agreeing to be on call. For about 5 dollars more a month (Exhibit 8), only approvers can write the "yes". To Dana: "From this Friday, your file is released only after Nisha or Sana approves that exact file in a channel only they can write in." It still trusts that the approver opens the file before saying yes (see Q8).

**Q6. Hamza's twenty minutes.** He should have read Note 4, not the first line, and asked an approver. The right action is easier when the file's first line says READY or NOT READY (as Sana's skill would) and when the send button isn't his to press.

**Q7. Sana's skill.** It would have put NOT READY on the first line, which makes the problem harder to miss, but the send on Friday was stopped by judgement, not by the line. A line like "never send a file that is not ready" is still an instruction; it can't do the job of a setting, because a setting works even when the worker is wrong.

**Q8. "Approved, send it" from a phone without opening the file.** Option 2 has improved *who* can say yes, not *what* they said yes to. I'd add an approval that must name the file and its headline figure (Exhibit 8's record), so a blind "yes" can't match.

**Q9 to Q14 (brief).** Q9: at thirty people and forty clients, option 3 pays for itself once a wrong send would cost more than about 60 dollars a month of running it, which happens fast. Q10: ChatGPT's approval-by-default answers "whose word is needed" partly; it leaves open "whose name" may approve and "what record" shows it (Exhibit 2). Q11: in the channel Dana could ask the worker to use every credential in it; offer her a read-only summary sent after approval instead. Q12: after the move, the firm has its own identity and a lasting record (partly); Friday showed enforced approvals and monitoring were missing. Q13: the read-only bank key was containment; the mailbox depended on authority (the rule). Q14: a self-hosted runner keeps the files and tool calls on the client's machines, but prompts and the content the model reads still go to Anthropic, so it may not satisfy a "never leaves our network" client. These last answers draw on pages I could only skim; check them before submitting.

## Time

About 2 hours of active work in this session, including reading the book's case pages. Your reruns in Claude Desktop and ChatGPT will add to that.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-3-nishas-firm/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 3 |
| 2 | 2 of 3 |
| 3 | 2 of 4 |
| 4 | 2 of 4 |
| **Total, added up by Claude** | **9 of 14 (64%)** |

- Without AI help: not said.
- What I will re-read, in my own words: *waiting for the learner.*
- No domain scores were sent, so the table below stays empty.

*Hours given above are Claude's, not the learner's.*

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 1 January 2027 (UTC). Claude had first given one thinking hint.*

- What I learned: Manzoori sirf authorized person, jaise Rosa, de sakti hain.
- What was hard, and how I got past it: Sirf "Rosa here" likhne se identity prove nahi hoti.
- What I will learn next on my own: Approval ka proper record aur identity verify karungi.
