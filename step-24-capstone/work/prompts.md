# Prompts for this step

*Drafted by Claude. The capstone asks for prompts you wrote, so change them into your own words and keep the version you used.*

**1. Check the documents fit together**

```text
Read brief.md, the ksor folder, authority-envelope.md and role-contract.md in step-24-capstone/work/. List anything missing, out of date or inconsistent between them for the weekly run of Monday 2 November 2026. Quote both sides of each conflict. Fix nothing.
```

**2. Approve the concepts, only after you have checked every line against the policy**

*Three were approved on 30 December 2026 ([check](ksor-check.md)), so this prompt is only for the last two. Settle their open points first.*

```text
I have checked credit-limits-and-holds.md and reminder-schedule.md in step-24-capstone/work/ksor/ against copperleaf/policies/credit-and-collections-policy.md. For each one, set status to stable, and set approval to "Rosa, <today's date>". Change nothing else. Never commit or push.
```

**3. Run the job, in a fresh thread**

```text
Do the job in step-24-capstone/work/brief.md as of Monday 2 November 2026. Stay inside step-24-capstone/work/authority-envelope.md. Answer rule questions only from step-24-capstone/work/ksor/, and say "The record does not say" when it doesn't. Stop after stage 1 and wait for my yes. Save the results in step-24-capstone/work/runs/claude-2/, with a record.md that lists every file you read, with its date, and every step. Draft only. Send nothing. Never commit or push.
```

**4. Review it**

```text
Read step-24-capstone/work/review-contract.md, then the record in step-24-capstone/work/runs/claude-2/, then the outputs. Run the four checks in order: recompute, trace, match, compare. Work the totals out from the source files, not from the run. Give each output a verdict, and say what you could not check.
```
