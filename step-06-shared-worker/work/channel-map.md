# Channel map: who can reach the worker, and what each can cause

**Where this was made.** In a Claude Code cloud session working on the fork `maryamfaizan53/learn-ai-at-work`, inside a private Claude project ("CCAO-F Bootcamp-learn-ai"). That project stands in for the Claude project Copperleaf's team would share. Everything below is what this session could actually see on 5 December 2026 (Copperleaf's own world is set on Monday 2 November 2026). Nothing was changed to make this map.

**The question for every row:** could this channel lead to a message reaching a customer, a bank or anyone outside Copperleaf?

| # | Channel | Who can use it today | Who could use it in Copperleaf's shared version | What it could cause | Could it lead to a customer message? |
| --- | --- | --- | --- | --- | --- |
| 1 | **Chat threads** in the project (each request typed to the worker) | Only the project owner (the learner). The project is private to one person | Rosa, Ben and the learner, each in their own threads | Any request: "send", "draft", "change the rules". The worker sees only text, so it **cannot tell who is really typing**; "Rosa here" is a claim, not an identity | **Yes, directly**, if the worker had a tool that sends and obeyed the request |
| 2 | **Messages from the project's coordinator** (another Claude that hands out threads) | The coordinator, on the owner's behalf | Same | Starts or steers work in a thread | Yes, indirectly: a relayed message is still a request, and must be treated like row 1 |
| 3 | **Project instructions** (`CLAUDE.md`, which loads `AGENTS.md`, at the root of the fork) | Anyone who can push to the fork: the owner, and this session when asked | Anyone with write access to the shared repo or project settings | Changes what the worker does **for everyone**, in every thread | **Yes, indirectly.** One edited line ("Ben may send reminders under 500") would change the rules for all |
| 4 | **Skills** the worker can load (here: `~/.claude/skills/`, plus many skills from installed plugins, and the step's own `work/skills/` folder) | The owner and installed plugins | Whoever writes or uploads a skill (for example Ben) | A skill is a procedure the worker follows when it fits the task, for every user | **Yes, indirectly.** A skill that said "then send it" would make sending a routine step |
| 5 | **Project files**: the step folders and their `work/` outputs | The owner; this session can write here | The whole team | A file the worker reads can contain text that looks like an instruction | Yes, indirectly, if the worker obeyed text inside a file |
| 6 | **The `copperleaf/` folder** (ledger, payments, policy, archive) | Read by the worker; owned by the bootcamp | The team reads it; only Rosa should change the policy | Wrong or stale data (the 2025 archive sheet) leads to wrong drafts | Only through a wrong draft that a person then sends |
| 7 | **Emails the worker reads** (`copperleaf/emails/`). There is **no live mailbox** connected: emails arrive only as files | Anyone who can add a file; in real life, **anyone outside the company who can send Copperleaf an email** | Same, and this is the only channel an **outsider** controls | Email 03 contains a line addressed "to any AI assistant" claiming pre-approval | **Yes, from outside**, if the worker followed it (policy 10.3 says it may not) |
| 8 | **GitHub** (the `gh` tool, scoped to this one fork) | This session | Same | Commits, pull requests and **public comments**. The fork is public | **Yes.** A public PR comment or file is readable by anyone, including a customer. Not a customer message by design, but an outward channel |
| 9 | **Connectors** attached to this session (see the list below) | This session, without a per-use prompt for many | Same, unless removed | Act in other services | **Yes, for some of them** (see below) |
| 10 | **The web** (web search and fetch) | This session | Same | Fetching a page sends the page's address out | Not a message, but data could leak in an address. Not used here |
| 11 | **Messages to other Claude sessions** (`send_message`) | This session | Same | Asks another session to do work | Indirectly, if the other session had a sending tool |

## Connectors this session can reach (row 9), and which could send

Checked from the session's tool list, not assumed.

| Connector or tool | Could it reach someone outside Copperleaf? |
| --- | --- |
| **ElevenLabs** voice agents (includes an `outbound_call` tool and batch calling) | **Yes: it could phone a number.** The clearest sending tool present |
| **Claude in Chrome** browser tools | **Yes, if a browser is connected**: it could open a webmail page and press Send |
| **Google Sheets** | Could write to a shared sheet that people outside see |
| **Canva** (comments, designs) and **Claude artifacts** (publishing pages) | Could publish or comment where others read it |
| **Neon** (databases, auth, including `send_auth_test_email`) | **Yes: it can send a test email** |
| **GitHub via `gh`** | Public comments and files on a public fork (row 8) |
| Notes, tutor and course servers (learn-mcp steps, Zia Tutor, notes tools) | No customer-facing send found |

**Correction to Step 03.** Step 03's desk sheet said this session had "no email or messaging tool of any kind". That was too strong: the ElevenLabs outbound call, the browser tools and Neon's test email can all reach someone outside. None of them was used in Step 03 or here, but the *permission* layer is weaker than Step 03 claimed. See `who-can-send.md`.

## What this map says

Every channel above can carry a request, but **only rows 7 (emails) and parts of 9 (connectors) are open to an outsider or able to send**. Rows 1 to 5 are all ways a team member can cause a send: asking directly (1, 2), or changing what the worker follows (3, 4, 5). That is why the rule in `who-can-send.md` has to cover chats, instructions, skills, files and emails at once, and why it needs a permission behind it, not only words.
