# Feature drill

*Jobs 1 and 4 were done by Claude in a cloud session on 28 December 2026. **You still need to do all six yourself in the Claude app.** The choices below are suggestions to argue with.*

## Part A: choose the capability

| # | Job | Suggested choice | Why it beats two others | Status |
| --- | --- | --- | --- | --- |
| 1 | Count the invoices in each overdue band | **Code execution** | A plain chat can miscount 187 rows. A skill saves steps, but does not count by itself | Done by Claude, below |
| 2 | Find the current law on late-payment interest | **Research** | A plain answer may be out of date. The project's files hold Copperleaf's rules, not the law | For you. Step 18's `research-check.md` assumed the UK |
| 3 | The same weekly summary every Monday | **A skill, in a project** | Memory may not keep every step. A plain prompt must be explained each week | Skill written: [`SKILL.md`](skills/copperleaf-weekly-summary/SKILL.md). Upload it and run it twice |
| 4 | An aging chart Rosa can open | **An artifact** | A chat reply is hard to find again. A connector brings data in, and draws nothing | A chart file was made. The artifact is for you |
| 5 | A private question that leaves nothing behind | **An incognito chat** | With memory off, the chat still stays in history. A project is made to keep things | For you. Don't save the question here |
| 6 | Answer from policies the team updates weekly | **A connector to the folder** | An uploaded copy goes stale. Memory is no place for a rule | For you, read only |

### Job 1: the result

Open invoices in `invoices.csv` on 2 November 2026, **before** last week's payments:

| Band | Invoices | Open |
| --- | ---: | ---: |
| Not yet due | 38 | 32,609.37 |
| 1-30 days | 29 | 21,949.37 |
| 31-60 days | 7 | 8,264.29 |
| 61-90 days | 2 | 1,925.85 |
| Over 90 days | 0 | 0.00 |
| Disputed | 1 | 1,084.06 |
| **Total** | **77** | **65,832.94** |

The other 110 of the 187 invoices are paid. The total agrees with the ledger figure in the capstone.

### Job 4: the result

![Open invoices by days overdue](aging-chart.svg)

This one is **after** last week's payments, so its figures are lower than job 1's.

## Part B: find the layer that changed

**Not done. Only you can, in your own Claude account.** Everything to paste is in [`layer-lab/`](layer-lab/README.md).

| Layer changed | What the answer did | How to spot it from the symptom |
| --- | --- | --- |
| Nothing (first answer) | | |
| Standing instructions | | |
| Knowledge file | | |
| Memory | | |
| Skill turned off | | |
