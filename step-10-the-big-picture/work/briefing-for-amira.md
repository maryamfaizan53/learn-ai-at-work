# Briefing for Amira: where Copperleaf stands with AI

## What is changing

AI work now comes in different "units," climbing a ladder: a **query** (one question, one answer), a **message** in a chat, a **task** you hand over and check once it's done, and a **role** held over time under standing rules (Preface, "the ladder of interaction"). Each rung up gets more done on its own — and needs more limits and checking, not less.

The book names this same shift the five horizons: today (2026) we are at **Horizon 1, the AI Worker era**, where individual AI Workers are managed like staff. Before this was **Horizon 0, the AI Agent era** (delegated one-off tasks). Ahead sit **Horizon 2, the AI Workforce era** (teams of AI Workers composed together), then an **AI-Native Company** stage, and a speculative **Autonomous Economy** furthest out. (*The Five Horizons*, approved 2026-11-30, outlook as of October 2026; the book itself says these dates are indicative, not fixed. This is the book's own framework for describing the shift, not a term the wider industry uses.)

## Where Copperleaf is today

Looking at the work done in Steps 3 to 9 of this bootcamp:

- Most of what we've built sits on the **task** rung: a specific job (matching payments, building a statement pack, the month-end report) handed over once, checked once, nothing repeated automatically.
- Step 08 and Step 09 took one more step toward the **role** rung by writing down a reusable skill and standing instructions — but there is still no AI Worker running on its own schedule, and nothing is allowed to send anything to a customer or finalize a hold without a named person's sign-off.
- **Where to see it:** payment matches in `step-03-first-whole-job/work/claude/`, the statement pack in `step-07-overnight-client-job/work/statement-pack/`, the month-end report in `step-09-month-end-setup/work/month-end/october-report.md`, and the skill in `step-08-shared-worker/work/skills/`.
- No job at Copperleaf today is a full Horizon-1 AI Worker for decisions or sends. Preparation work — matching, drafting, reporting — is close to that rung already, as long as a person keeps checking and approving.

## What the next rung would ask of Copperleaf

Moving any of this work from "task" to "role" would need, before anything else:
- A **named accountable owner** for the work (today that's Rosa for receivables).
- Written **limits**: exactly what it may do on its own (match, draft, flag) and what it may never do (send, approve a hold, change a bank detail) — the policy already states most of these.
- A **standing check**: who reviews its output, how often, and what happens when it flags something.
- A clear **trigger**: what starts it each week, rather than someone asking each time.

## Claims with a date

*Checked again by Claude on 31 December 2026, through a tool that reads the page and returns quotes. That is weaker than opening it. The last column is the learner's.*

| Claim | Date | Quoted line | Source | I found the line |
| --- | --- | --- | --- | --- |
| **Claude Duet** (Anthropic) keeps working on a task while you are away | Announced 21 October 2026 | "Because Claude Duet keeps working while you're away, you may reach your weekly limit sooner than with chat alone." | [Anthropic's help page](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) | "han mil gaya" |
| Claude Duet opened as a US preview with a waitlist, and is now more widely available | Read 31 December 2026 | "Claude Duet is available on Pro, Max, Ultra, and Team plans in supported countries, with no waitlist." | The same page | "han mil gaya" |
| **dots** (OpenAI) are always-on agents, each with its own cloud computer | 29 September 2026 | "Each dot runs on GPT-6 Astra, OpenAI's flagship model, and gets its own cloud computer and web browser." | [Decrypt's report](https://decrypt.co/379584/openai-ai-agents-computers-devday-2026-everything-announced), a news site | "han mil gaya" |
| Anthropic offers **four role-based Claude certifications** | 23 July 2026 | The page lists Associate Foundations, Developer Foundations, Architect Foundations and Architect Professional | [Anthropic's article](https://claude.com/resources/articles/four-role-based-claude-certifications) | "han mil gaya" |

Together, the first and third make the "task" and "role" rungs practical in both of the apps this bootcamp uses.

No other AI-product feature, price or plan claim is made in this briefing; everything else above is the book's general framework, not a specific product's current state, and will stay true even as individual products change.
