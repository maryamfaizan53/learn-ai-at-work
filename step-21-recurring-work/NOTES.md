# Step 21 notes: Work That Runs Without You

## How this was done

Claude prepared this in a cloud session on 28 December 2026. The job sheets, their checks and the case file are committed before the runs. **Both runs are simulated:** they were started by hand, not by a schedule or a trigger.

## What the payment check showed

PAY-9043 is the exact amount of INV-4141, which is the only reason for the hold on Harbourline. The worker still did not allocate it, because the name and reference do not match. It linked the two cases, so Rosa hears about the payment before deciding.

## To run it live

Create a scheduled task in your Claude project for Mondays at 7:00, with this instruction, then use **Run now** if your app has it:

```text
Do the job in step-21-recurring-work/work/jobs/monday-report.md, exactly as the sheet says. Read work/case-file.md first. As of Monday 2 November 2026. Save in step-21-recurring-work/work/runs/monday-report/live/. Draft only, send nothing. Never commit or push.
```

Pause the task afterwards, so that it does not run every week on old data.

## To fill in yourself

These need you, and are blank on purpose. A made-up score, screenshot or reflection fails the step.

- **Check yourself:** take the [round](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) without AI. Score in each domain, and the sections to re-read for any domain under 70 percent:
- **Hours this step took you:**
- **The prompts you wrote yourself:**
- **Reflection**, in your own words:
  - What I learned:
  - What was hard, and how I got past it:
  - What I will learn next on my own:
