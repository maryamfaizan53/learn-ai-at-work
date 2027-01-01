# Step 14 notes — The Role Contract

Route: Core path
Hours: in class ___ · at home ___ · total 2

## Open questions I would put to Rosa

Straight from `work/role-contract.md`'s own "Open questions" section, these are the ones I'd actually bring to Rosa before treating the contract as settled:

1. How will its matching and report outputs be checked against a trusted baseline over time, once Rosa trusts it enough to check less often?
2. Should any of its weekly jobs (matching, aged reporting) move from person-started to a real schedule, and if so, who reviews each run and when?
3. Which channel should carry its escalations — the same project thread, or something Rosa checks without opening the app at all?
4. Should it run on one AI vendor's surface by default, given Copperleaf uses two different ones in this bootcamp, and what would moving it cost later?

The one I'd lead with is #2 — everything else in the contract (the "never" actions, the approval limits) only matters once the worker is actually triggered regularly instead of only when I happen to ask it to run.

## How many hours this step took

About 4.5 hours. *This is Claude's estimate for its own session. The learner's reading (chapter 2) and Check yourself round are not in it, and are still to do.* It covered the quiz in Instruction 2, drafting the Role Contract, the feature-choices table, and the final four-check test (which caught and fixed a real violation — see below).

## One prompt I changed before pasting it

I didn't change the wording of a given prompt here; instead, the thing I changed was my *own first draft* after running the test prompt in Instruction 7 (the four-checks prompt from chapter 2.6). Running it as written caught a real problem: my first draft's "Open questions" section named both "Claude's" and "ChatGPT's" surfaces by name outside the Runtime needs section, which fails check 4 (no AI vendor or model name outside runtime needs). I reworded it to "one AI vendor's surface" instead, and documented the before/after in `work/contract-test.md` rather than quietly fixing it and hiding the catch.

## ChatGPT — transfer plan (planned, not tested)

This step was run only in Claude (this cloud session), so here is the transfer plan instead of a real second run, per the README's fallback.

- **Attach:** `work/role-contract.md` and `copperleaf/policies/credit-and-collections-policy.md` to a ChatGPT project (or a single chat with both files attached, if no project).
- **Paste the review prompt** from the README's Instruction 1 ("Read this Role Contract for an AI Worker as if you had to run the worker tomorrow...").
- **Expected findings:** I'd expect ChatGPT to flag similar gaps to the ones already caught here — the "person-started, not scheduled" status under Kind, and the vendor-neutral wording in Open questions — since those are structural properties of the document, not Claude-specific blind spots. Where I'd actually want a second opinion is on anything implicit: a limit the contract states as a verb (e.g., "recommend hold") but doesn't tie to a specific policy section number, since that's the kind of gap a differently-trained model might catch that I missed.
- **Where it would run in ChatGPT:** chapter 2.5 ("Choose what runs it, in your own app") is the one to check for exact feature-name differences; the honest version I can give without testing is that the contract's "How it runs and is reached" section (file-based, project-attached, no scheduled trigger today) should transfer with no changes, since it describes the work, not a vendor's specific menu item.
- **Save as:** if actually run, the answer would go in `work/chatgpt-contract-review.md`, each point marked *accepted* or *rejected*, with accepted changes made back in `work/role-contract.md`.

A transfer plan earns 1 of the 2 points a real second run earns, per the README.

## Second opinion on the contract

The answer and the decisions are in [`work/chatgpt-contract-review.md`](work/chatgpt-contract-review.md): 31 points, 22 accepted and 9 rejected. The accepted points are fixed in `work/role-contract.md`, which prints on one A4 page at 9.5 point, and `work/role-contract-detail.md`, which holds the longer rules and the open questions. The learner gave their own reasons for points 1, 2, 8, 11 and 27. The reasons on the other 26 were drafted with Claude, and the learner read them and agreed.

The later drafts, in steps 15 to 24, were written before this review and have not been changed.

## The open questions I would put to Rosa, and why each matters

*The learner's words, 31 December 2026. The list at the top is Claude's draft.*

> Hold 60 din par lagega ya 60 ke baad? Policy 4.1 "more than 60 days" kehti hai aur 5.1 ki table 60 din, is liye worker ek din aage peechay ho sakta hai.

The learner also wants a line on who approves when Rosa is away. Nobody has decided that, so it stays an open question for Rosa.

## One prompt I changed before pasting it, and why

None. The learner's answer on 1 January 2027 (UTC): "nahi badla". The change described above is Claude's.

## Check yourself (on my own, without AI)

[The chapter 2 round](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/check-yourself/). The learner typed these scores on 1 January 2027 (UTC). No results page was sent.

| Case | Score |
| --- | --- |
| 1 | 2 of 4 |
| 2 | 3 of 4 |
| 3 | 4 of 5 |
| **Total, added up by Claude** | **9 of 13 (69%)** |

- Without AI help: "haan".
- What I will re-read, in my own words: *waiting for the learner.*
- **No domain scores were sent**, so the table below stays empty.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

*The learner's words, 31 December 2026.*

- What I learned: AI samajhdar ho tab bhi "Never" likhne se hadd saaf hoti hai, andaze par nahi chhoti.
- What was hard, and how I got past it: matching ke rules brief.md se aate hain lekin contract mein us ka zikr nahi; knowledge wali list ko brief se mila kar ye kami nazar aayi.
- What I will learn next on my own: brief.md ko knowledge mein add karna, aur ye likhna ke Rosa ki ghair maujoodgi mein manzoori kaun dega.
