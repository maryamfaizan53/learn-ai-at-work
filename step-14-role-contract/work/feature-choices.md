# Feature choices for each of the worker's jobs

Per chapter 2.4's rules: a **project** keeps files and instructions together; a **skill** is for a procedure followed the same way every time; **research** (web search) is for facts the worker doesn't already have in its own files; **code execution** is for arithmetic that must be exact; a **connector** reaches a live external system; a **scheduled task** starts a run without a person asking.

| Job | Needs | Doesn't need | Why |
|---|---|---|---|
| Weekly payment matching | Project (keeps the week's files together), code execution (exact amount-matching, catching duplicates) | Skill (the matching logic changes enough each time — new problem types — that a fixed skill isn't written yet), research (every fact is in Copperleaf's own files), connector, scheduled task (still person-started) | Matching is arithmetic against known files, not a fixed script-followable routine yet, and not a lookup. |
| Weekly aged report / due-this-week brief | Project, code execution (summing and date arithmetic) | Skill, research, connector, scheduled task | Same reasons as matching — it's arithmetic over files already in the project. |
| Weekly reminder drafting | Project, skill (`copperleaf-reminder-drafting`, Step 06 — the same steps every time: check not disputed, compute days overdue, pick the stage, draft, mark DRAFT NOT SENT) | Research, connector, code execution (no exact arithmetic beyond a day count), scheduled task | This is exactly the kind of fixed, repeatable procedure a skill is for. |
| Monthly month-end report | Project, code execution (the `build_report.py` script), skill (`copperleaf-month-end`, Step 07) | Research, connector, scheduled task | It's both arithmetic (code) and a fixed monthly procedure (skill) — this job earned both. |
| Hold recommendation | Project only | Skill (the judgment behind "recommend" isn't a fixed procedure), research, code execution beyond what the report already computed, connector, scheduled task | This is a short written recommendation from figures the other jobs already produced, not a new computation or a repeatable script. |
| Customer email summary / draft reply | Project | Skill, research, code execution, connector (today these are files given to it, not a live inbox), scheduled task | Reading and drafting from one email at a time doesn't need a fixed procedure yet; a connector would only be needed if it had to reach a real mailbox, which it doesn't today. |

No job today needs **research** — every fact the worker needs lives in Copperleaf's own files, never something to look up on the web. No job today needs a **connector** or a **scheduled task** — every run in this bootcamp has been started by a person asking, which matches what Step 13's `ladder.md` found: none of these jobs has moved to the AI Worker rung yet.

## Runtime needs (added to the contract)
Dated 2026-12-07; recheck whenever the apps change. A capable model at standard effort is enough for the matching, aging, reporting and drafting jobs above. The hold recommendation and anything read out to Amira deserve a more capable model and more thinking time, per Step 09's `model-choices.md`.
