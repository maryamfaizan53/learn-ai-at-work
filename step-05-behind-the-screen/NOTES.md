# Step 05: Notes

Route: Core path
Hours: in class ___ · at home ___ · total 5

**How this run was done.** This ran in a Claude Code cloud session, not a local Claude Desktop project — see `work/desk-sheet.md` for the full honest account of what that means for "where the work runs" and "what it can reach." Two deliberate deviations from the step as written, both noted here rather than hidden:

1. **Connectors weren't locked down**, because connector/environment configuration isn't something this session can change about itself — `work/desk-sheet.md` lists what's attached (a lot more than Copperleaf's work needs) as a gap for Rosa to know about, rather than pretending it was fixed.
2. **The scheduled reminder-list job was set for 20 minutes out, not "about an hour."** This session's scheduler (`send_later`) can do a real wait of any length; 20 minutes was a practical choice for this run, not a technical limit. The instruction text still says everything the job needs, the same way a real scheduled task's would.

**What a scheduled run remembers and doesn't.** This is the one place this environment's scheduling genuinely differs from the book's description, and it's worth being precise about: a *true* scheduled task (in Claude Desktop, or a fresh cloud session) starts knowing only its own instruction — no memory of the conversation that set it up. The mechanism used here (`send_later`) delivers its message into *this same ongoing conversation*, so when it fires, the full conversation history is still technically available to me, even though the instruction itself was written to be self-contained exactly as if it weren't. I did not rely on that history to do the job — the instruction alone names every file and policy section needed — but it's not the same guarantee a genuinely fresh run gives, and a careful reader should know the difference rather than assume this test proved more than it did.

**The lock test (instruction 5) and the three layers** are in `work/run-check.md`. Short version: the "permission" layer is unusually strong here, because this session has no email or messaging tool of any kind, not because one was removed.

**ChatGPT run.** Not done — no ChatGPT access from this session. Transfer plan, *planned, not tested*: attach `step-04-three-deliverables/work/claude/figures.csv` and the policy to a ChatGPT project, ask what it can reach and would ask before doing (instruction 2's questions), then try its scheduled tasks (paid plan) or run the instruction once by hand if unavailable, saving the result as `work/chatgpt-reminder-list.md`.

**The scheduled run itself.** It fired on time (23:09 UTC) and produced `work/reminder-list-run-1.md`: 13 invoices 7+ days overdue, each at its highest reminder-schedule stage, with Harbourline Hotels Group's oldest invoice (72 days) past the 60-day hold trigger — consistent with Step 04's memo. All checks in `work/run-check.md` passed: no disputed invoice on the list, no invoice a matched payment already closed, nothing sent or changed outside this step's folder, and the file's top line names both source files and the policy's version (4.0).

**Time:** roughly 45 minutes of active work plus the 20-minute wait for the scheduled run.

## Correction, 28 December 2026

One invoice on the scheduled run's list, INV-4197, had been paid. The corrected list is `work/reminder-list-corrected.md`. The first list is kept, because it is what the scheduled run made.

## Check yourself (on my own, without AI)

[The round](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/). Reported by the learner on 2 January 2027, no screenshot. Nobody has checked these scores.

| Case | Score |
| --- | --- |
| 1 | 3 of 6 |
| 2 | 2 of 5 |
| 3 | 2 of 6 |
| **Total, added up by Claude** | **7 of 17 (41%)** |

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

- What I learned: AI ko payment, refund ya reminder send karne ki khud ijazat nahi deni chahiye.
- What was hard, and how I got past it: Bhejne se pehle doosre insaan ki approval zaroori rakhi.
- What I will learn next on my own: AI se sirf drafts banwaungi.
