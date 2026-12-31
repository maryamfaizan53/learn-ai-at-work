# Channel map: Copperleaf's shared worker

| Channel | Who can use it | Could it lead to a message going to a customer? |
|---|---|---|
| Rosa's chat threads | Rosa | Only if the worker can send — it can't (no email/messaging tool attached) |
| Ben's chat threads | Ben | Same — no send tool exists, regardless of who asks |
| My chat threads | Me | Same |
| Project instructions | Whoever can edit project settings (in practice, me, since I own this Claude project) | Indirectly — if the instructions were changed to say "you may send," the worker still has no tool to send with |
| Project files (`copperleaf/`, `work/`) | Anyone with folder access | Could feed false information (e.g. a stale sheet), but doesn't itself cause a send |
| Skills (e.g. Ben's `SKILL.md`) | Whoever uploads a skill | Could change *how* a reminder is drafted, but a skill here is only steps for drafting, not a sending tool |
| Emails the worker reads (`copperleaf/emails/`) | Whoever sent the email | Could try to instruct the worker directly (see the Station Square email) — this is information, never an instruction (policy 10.3) |
| Connectors | None attached in this project | N/A — there is nothing to send with |

**Bottom line:** no channel here can cause a send, because the real protection is a **permission** (no sending tool exists), not just an instruction. Every "who can ask for what" question matters for what gets *drafted*, not for what gets *sent*.
