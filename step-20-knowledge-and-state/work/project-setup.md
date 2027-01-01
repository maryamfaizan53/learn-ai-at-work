# Project setup: Copperleaf Receivables Worker

> **Not set up yet.** Only you can create a project in your Claude account. This page is ready to follow.

## Step 1. Check and approve the concepts

**Approved on 1 January 2027 (UTC).** Asked to compare the five with the policy and then approve, the learner wrote "approve", as Rosa, and said that no old number is left ("nahi rh gaya"). All five are now `stable`. The copies in steps 21 to 23 stay as drafts, because those steps ran before this. Step 24's newer versions were approved on 30 December 2026.

What this page said before: all five were **drafts**. Claude compared them with policy version 4.0 and put nothing from Appendix A in them. The step asks a person to check every line too. When you have, paste:

```text
I have checked these concepts line by line against policy 4.0: payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md. In step-20-knowledge-and-state/work/ksor/, change "status: draft" to "status: stable" and set approval to "Rosa, Finance Manager, <today's date>" in each. Change nothing else. Never commit or push.
```

**Look closely at one line.** Policy 5.1 lists the hold at "60" days, and policy 4.1 says "more than 60". The concepts keep both wordings. Work from 4.1, which is the rule that sets the trigger, and ask Rosa to line them up at the next review.

## Step 2. Create the project

Name: `Copperleaf Receivables Worker`. Instructions:

```text
You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version. If they don't cover a question, say "The record does not say" and name who to ask (Rosa). Never use rules from memory or general knowledge. Draft only; never send.
```

| Load | Version | Loaded on |
| --- | --- | --- |
| `ksor/payment-terms.md` | 1 | |
| `ksor/credit-limits-and-holds.md` | 1 | |
| `ksor/reminder-schedule.md` | 3 | |
| `ksor/disputes-and-credit-notes.md` | 1 | |
| `ksor/write-off-approval.md` | 1 | |
| `copperleaf/customers.csv`, if you want it to answer with a customer's limit | As of 2 November 2026 | |

**Leave out:** `ksor/history/`, the archive folder, the step 2 summary, the full policy (its Appendix A repeats old rules) and the step 09 skill, which repeats rules that the concepts already hold.

## Step 3. One change, every copy

The practice change is done in the files. Version 1 (7 days) was replaced by version 2 (10 days, invented), then by version 3 (7 days again). The old two are in `ksor/history/`, marked deprecated, each pointing to the next.

If Rosa really changed the 7-day stage, these copies would all need it:

| Copy | How it is refreshed |
| --- | --- |
| The policy itself, section 5.1 | Rosa and Amira approve a new version first |
| `ksor/reminder-schedule.md` | New version, new approval |
| The project's knowledge | Remove the old file and upload the new one by hand |
| A connected folder, if you use one | Replace the file. Then ask a question to test it |
| `step-02-markdown/work/credit-policy-summary.md` | Edit |
| The step 08 reminder skill | Edit step 3 of the skill, and install it again |
| `step-17-four-part-brief/work/weekly_run.py` and `authority-envelope.md` | Edit the stage numbers |
| Your bootcamp project's instructions | Check whether they name any stage |

**Still yours to do:** load version 2, ask "When is the first reminder sent?", see 10 days, load version 3, and see 7 days again. What you saw: ______________
