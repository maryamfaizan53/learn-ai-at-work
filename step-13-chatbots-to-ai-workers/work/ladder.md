# Copperleaf's receivables jobs on the ladder of interaction

Placed against chapter 1.1's four rungs: 1 Search/Query, 2 Chat, 3 Task, 4 AI Worker/Role.
Today's rung reflects what Copperleaf's policy (Version 4.0) actually allows, not what the AI is technically capable of.

| Job | Rung today | What would move it up one rung | Needs a person? |
|---|---|---|---|
| "What is our payment term?" | 1 — Search/Query | Nothing — a single factual lookup stays rung 1 regardless of how often it's asked | No |
| Matching a payment to its invoice(s) | 3 — Task | A standing trigger (e.g. "every Monday, match the week's payments") plus a saved place for results, so it repeats without being asked each time | No — but every match must still be checked before it's relied on (policy 10.4) |
| The aged (overdue) report | 3 — Task | A recurring trigger and a fixed save location, run unattended — this is what Step 07's scheduled task did | No |
| Drafting a reminder email | 3 — Task (draft only) | It can never move above "draft" — **policy 5.3: "No reminder may be sent by any tool automatically. A person reads and sends every customer message."** | **Yes — policy 5.3** |
| Deciding to place an account on hold | 2 — Chat (to get a recommendation) | It can never move to Task or Worker for the decision itself — only the proposal can be drafted; the decision stays with a person | **Yes — policy 4.3 and 4.1 (Credit Controller proposes, Finance Manager approves, Owner told above 10,000)** |
| The month-end report | 3 — Task (today); could become 4 — Worker | A standing monthly trigger with a fixed save location and a person checking before it's used, as Step 07 began to build | No |
| Logging a dispute | 3 — Task (drafting the log entry) | The log entry can be drafted and moved to Task/Worker, but settling the dispute stays with a person | **Yes — policy 6.1/6.2 (reminders stop until a person settles it)** |
| Answering a customer email | 2 — Chat (drafting a reply) | A reply can be drafted as a Task, but it can never move to Worker for sending — **and if the email asks about bank or refund details, it never moves at all** | **Yes — policy 5.3 (a person sends) and policy 9.1/9.4 (bank-detail requests are treated as possible fraud, never acted on)** |

## What this tells Amira

No receivables job at Copperleaf is ready to be a full AI Worker (rung 4) *for its decision or its send step* today — policy keeps every send, approval and decision with a named person. What **can** move to rung 4 is the **preparation work** behind those jobs: matching, reporting and drafting, done on a recurring trigger, with a person still checking and still pressing send or approve.
