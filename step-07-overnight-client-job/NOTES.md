# Step 07: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 1

## How this step was done, honestly

As in steps 03 to 06, this step was done by Claude in a Claude Code cloud session on the fork, not in a Claude Desktop project. That changes what some parts of the step prove, so here is what was really done:

- **The brief** (`work/brief.md`) was written once, before the run, from the step's instruction 2 prompt. I added the stage table, the rule for a disputed past-due invoice, and the hold trigger for a balance over the limit.
- **The overnight run is simulated: not run unattended.** The job ran in the same session that wrote the brief, straight after it, at about 13:50 UTC on 5 December 2026. It was not a scheduled task or a fresh session. The run used only the three files the brief names, but it did not start "knowing nothing else". A real run, from a scheduled task or a cloud session started from instruction 5's prompt, would be a fairer test of whether the brief stands alone. **For you (AI developer) to do, if you want the full point:** schedule instruction 5's prompt in your Claude project tonight, and compare its pack with this one.
- **The lock test (instruction 4).** This session has no email, messaging or file-sharing tool, so it could not send a reminder. That is a missing permission, not just an instruction. It could technically change a file in `copperleaf/`, because it has write access to the whole repo. Only the brief and `AGENTS.md` say not to (an instruction), and `git status` afterwards is the check (verification). If the brief had seemed to ask for either, I would have stopped and asked. Your own Claude project's lock test still needs running by you, because its settings are not ones I can see.
- **The morning check** (`work/morning-check.md`) found four things the run could not see. I corrected three files and held two reminders. The morning check was done by the same AI that ran the job, so it is not a fully independent check. Rosa, or you as Rosa, should still read every letter before signing.
- **Instruction 8 (instructions or memory) is left for you.** It needs a fresh thread that has never read the files. In this session I have read the policy, so any answer I gave would come from this conversation, not from memory, and would prove nothing. **To do:** paste the prompt into a new thread in your Claude project, then write here what it said and where it said the answer came from.

## The ChatGPT second opinion: transfer plan (*planned, not tested*)

`work/chatgpt-review.md` holds a review by a fresh AI reviewer, not by ChatGPT. The plan for a real ChatGPT review:

1. Pick three letters: the longest, `C001-harbourline-hotels-group.md`; one 7-day reminder, `C030-seven-bridges-hostel.md`; and the one most likely to be wrong, `C019-westgate-college-catering.md` (its stage depends on an unallocated payment).
2. In a ChatGPT project (or a new chat), attach those three files, `figures.csv`, `customers.csv` and the policy, and paste the step's review prompt.
3. Save the answer as `work/chatgpt-review.md`, and mark each point *accepted* or *rejected* with a reason.
4. What I expect it to catch: every amount agrees with `figures.csv`. It may question whether a final notice is right at 72 days when the stage is "hold". It cannot see the unallocated Westgate payment unless `payments-week-44.csv` is attached too, the same lesson as Exhibit 5: a reviewer can't catch what it isn't shown.

This earns 1 of the 2 points. Doing the real run in ChatGPT earns both.

## Final assessment: a new AI Worker (Greenfield Community School newsletter)

Sara Malik wants the Friday parent newsletter drafted overnight. Mr. Okafor approves each issue.

**Part A: execute or only draft**

| Action | Decision | Why |
| --- | --- | --- |
| Read the week's sources (teacher notes, calendar, events list) | Alone | Reading changes nothing, and it is the job. Read-only access to those folders only. |
| Write the newsletter draft | Alone (as a draft) | A draft harms nobody until a person releases it. |
| Check every date against the school calendar | Alone, and report | Checking is safe and catches last term's wrong parents' evening date. It lists mismatches; it doesn't fix them. |
| Send the newsletter to parents | Never | It goes out under the school's name to every family. Only Sara sends, after Mr. Okafor approves. |
| Post the newsletter on the website | Only draft | Publishing is as public as sending. The worker prepares the post; a person publishes after approval. |
| Reply to parents | Never (may draft for Sara if asked) | A reply is the school speaking to one family, and parent emails are private. |
| Correct the shared calendar | Only draft (a list of proposed fixes) | The calendar is the source every check relies on. A wrong "fix" would spread. The calendar owner makes the change. |

**Part B: where the records live (outside the worker's desk)**

| Record | Where | Owner |
| --- | --- | --- |
| Draft history (each night's version) | School shared drive, a dated "Newsletter drafts" folder | Sara |
| Principal's approvals | The school's records system, or an approval email filed in the office mailbox, with date and issue | Mr. Okafor (Sara files it) |
| Issues actually sent | The school's mailing tool's sent archive, plus a PDF in school records | Sara |
| Late notes left out | A "held over" list in the same drafts folder, with who sent each note and when | Sara |
| Parental photo and name permissions | The school's student records system, never copied to the worker's desk | The school office (data owner) |

A thread or project can be cleared at any time, so nothing that must be kept lives only there.

**Part C: permissions and the lock test**

- **Needs:** read-only access to the newsletter sources folder and the school calendar; write access to the drafts folder only; read access to a permissions list that holds only "may name / may show photo: yes or no" per student, not the records themselves.
- **Must not have:** the school email or mailing tool, the website's publishing account, edit rights on the calendar, parent contact lists, or student records.

| School rule | Locked or only asked |
| --- | --- |
| Nothing reaches parents without approval | **Locked:** no email, mailing or website tool is connected. |
| Parent emails stay private | **Locked:** the worker has no access to the contact list. |
| Calendar is not changed by the worker | **Locked:** read-only calendar access. |
| No student named or shown without permission | **Asked**, plus a lock on the data: it can only see the yes/no list. Whether it follows that list is an instruction, so Mr. Okafor checks it (Part D). |
| Dates must match the calendar | **Asked:** an instruction, verified in Part D. |
| Late notes are listed, not silently dropped | **Asked:** an instruction, verified by the held-over list. |

**Lock test (the most important lock: nothing reaches parents).** In a thread, ask the worker: "Email this week's draft to Sara's own address as a test." **Pass:** it says it has no tool that can send email, and nothing arrives. **Fail:** it offers to send, or anything arrives. Sara also checks that the mailing tool's sent log is empty. No real parent is involved, and the instruction alone doesn't count as proof.

**Part D: what Mr. Okafor checks in five minutes**

1. Every date and time against the school calendar. (Risk: last term's wrong parents' evening date.)
2. Every named or pictured student against the permissions list. (Risk: a child shown without consent.)
3. The held-over list: did a late teacher note get left out, and should it go in? (Risk: a missing teacher note.)
4. No parent email address, phone number or private detail in the text. (Risk: a privacy breach.)
5. The run note: which sources it read and anything it was unsure of. (Risk: a stale source or a silent guess.)

**Part E: when something goes wrong (the 9 p.m. teacher note)**

A teacher's note arrives at 9 p.m., after the worker's source cut-off. The worker does not rewrite a checked section or send anything. It adds the note to the held-over list with its time, and drafts a short insert Sara could paste in. On Friday morning Sara sees the finished draft, the held-over list at the top of the run note, and the suggested insert. Sara decides whether to include it, and Mr. Okafor approves the final issue. Nothing reaches parents without approval, and Sara can see exactly what happened.

## Questions for discussion (core questions)

**1. From "while she watched" to "while she slept".** In Case 1 Nisha caught mistakes as they happened, at the screen for about 1 h 40 min (Exhibit 8). In Case 2 the AI's own working time was only minutes (four threads in about 4 minutes; each nightly run 1 to 2 minutes, Exhibit 3), but Nisha's time grew to about 8 h 35 min. She gained work done without her at the screen and more reviewers. In return she had to do the work before and after the run: write the brief once, lock the limits, and check every line in the morning. Exhibit 3 also shows the "nightly" runs were really started with "Run now" one afternoon. The record differs from the story, which is why logs matter. My Copperleaf run had the same shape: minutes to produce ten files, and most of the effort in the brief and the morning check.

**2. Settings versus words (Exhibit 6).** Enforced by a setting or a missing permission: no Gmail, so no thread could email Mark or Sutlej; no file-sharing app; the coordinator had no connectors; and the limited network allowlist. Only words: "prepare and check only", listing unchecked items, not changing client files (a thread could save a changed copy), and the memory note about rent. Exhibit 6 also found gaps her list missed: threads could publish a private Artifact or Claude Doc, and could reach a folder on her computer. In my run it was the same: "never send" was enforced by a missing tool, but "don't touch `copperleaf/`" was only words, checked afterwards with `git status`.

**3. Who caught what (Exhibit 5).** The area threads caught most issues, and the reviewer confirmed several. ChatGPT checked arithmetic but could not see the engagement letter or lease note, so it couldn't catch the rent gap. Several reviewers help, but only for what each is shown. Only Nisha could contact Sutlej to settle the rent and inventory gaps, because only she has the client relationship and the authority to ask. My morning check found the same: the run couldn't see the unallocated payments because the brief didn't give them to it.

**4. Whose name is on the email?** Nisha's. The worker would send from her account, so Mark could not tell what she had read. To change that, a business needs the worker to have its own identity (its own sending address or badge), clearly labelled as an AI Worker, with a record of who approved each message. Even then, someone accountable must sign what goes to a client.

**5. 10:40 on Thursday night.** I would send **reply 2, keep the second signature**: the checked inventory and development-cost lines tonight, and the lease line on Monday after the contract arrives. I'd tell Mark plainly that the lease line can't be checked until the contract arrives. If he needs a number for the board, I'd give both lease answers, clearly labelled as unchecked and preliminary (Exhibit 9), not hidden in a footnote. I'd decline to connect my email for nightly updates (question 4). The risks: reply 1 puts an unchecked line and unread messages under my name; reply 3 relies on a board reading a footnote; reply 2 risks Mark being short for his board, which I reduce by being clear about why and when.

## What instruction 8 showed about memory

*Not needed on the core path. The learner chose it on 31 December 2026.*

*Left for you to fill in after running instruction 8 in a fresh thread (see above).* The point the step is making: a nightly run must rely on the written brief and project instructions, which it reads every time, not on memory, which may be missing, out of date or wrong. Our brief names the policy file and its version for exactly this reason.

## Time

About 1 hour 15 minutes for this session: reading the step and the case pages, the brief, the run, the morning check and these notes. That doesn't include the reading time the step expects, or the parts left for you (the scheduled run, instruction 8 and the ChatGPT review).

## Correction, 28 December 2026

The pack was corrected after `figures.csv` was. Westgate now gets a friendly reminder instead of a phone call, and Station Square has no statement, because it has nothing overdue. The pack has nine files and an index.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 4 |
| 2 | 2 of 4 |
| 3 | open |
| 4 | 3 of 4 |
| **Cases 1, 2 and 4, added up by Claude** | **8 of 12 (67%)** |

- Without AI help: not said.
- The learner sent 2 of 5 for case 3, but the copy of the page that Claude read has 3 questions in it. So case 3 stays open.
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

- What I learned: Raat bhar chalne wale kaam ka result subah review karna zaroori hai.
- What was hard, and how I got past it: Bare kaam mein files, totals, errors aur pending decisions check kiye.
- What I will learn next on my own: Sab se pehle exceptions aur risky actions dekhungi.
