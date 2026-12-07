# Step 13: Notes

**How this run was done.** As in steps 01 to 03, this ran in a Claude Code cloud session on a clone of the fork, not in a local Claude Desktop project. Copies of every file were also kept in the project's shared folder (`step-13/`). Every prompt was pasted as the step gives it, one at a time, each followed by the check prompt. Nothing was committed or pushed.

## What I made

- **`work/ladder.md`**: 12 receivables jobs placed on chapter 1.1's four rungs, each saying what would have to be true to move it up a rung. Every job that needs a person under the policy is marked 👤 with its section.
  - **No job is on the AI Worker rung yet**, because none has a written role, limits and an owner.
  - **Matching, the aged report, reminder drafts, the hold proposal list and the month-end report are agent-rung tasks.**
  - **Sending, holds, limits, credit notes, refunds, write-offs and bank-detail changes stay with people** (policy 1.2 and section 11).
- **`work/briefs/`**: the five briefs, each with its result and check:

  | Brief | Result | Step's expected answer |
  | --- | --- | --- |
  | 01 Credit limits | **198,500** | 198,500 ✅ |
  | 02 Overdue sheet (`02-overdue.xlsx`) | **19,442.38** across 9 customers | 17,765.64 across 8 ❌ |
  | 03 Due 2 to 6 November | **919.51** | 869.02 ❌ |
  | 04 Westgate remittance | PAY-9038 pays INV-4197 + INV-4256 = **2,838.61** | 2,838.61 ✅ |
  | 05 Note for Rosa | Written, citing each brief's file, with what needs a person | n/a |

- **`work/where-it-lives.md`**: where each brief ran and where its result is kept. It ran in the cloud, not on my computer. The results are in the cloud clone, the project folder and this chat. It also covers what would be lost if the thread were deleted.
- **`work/hand-off.md` and `work/hand-off-result.md`**: brief 3 handed off (details below).
- **`work/announcement-for-amira.md`**: Anthropic's "Agents for financial services" (5 May 2026), read with chapter 1.6's four questions. The announcement was found by web search, for testing only.

## Why briefs 2 and 3 don't match the expected answers

The gap is in the source, not the briefs. Step 02's `figures.csv` left last week's eight "needs a person" payments unapplied, as step 02's brief asked. Three of them account for the whole difference:

- **Brief 2:**
  - Westgate's PAY-9038 would clear INV-4197 (1,395.69).
  - Station Square's PAY-9036 would clear INV-4242 (281.05), with 120.00 going to unallocated payments (8.1).
  - 19,442.38 − 1,395.69 − 281.05 = **17,765.64**, and Station Square leaves the list.
- **Brief 3:** Bluebell's 50.49 part payment (PAY-9035) leaves 50.50 on INV-4247, so 50.50 + 818.52 = **869.02**.

Both briefs followed `figures.csv` exactly, as written. The fix, if Rosa and Ben agree to apply those payments, belongs in step 02's `figures.csv`. Brief 4 now gives the evidence to apply Westgate's.

## What the checks caught

- **Brief 1:** the check prompt caught a mistake of mine. The subtotals I showed for each row of ten limits were wrong, though the total of 198,500 was right. I fixed them.
- **Brief 3:** besides `figures.csv`, I had opened `invoices.csv`, `payments-week-44.csv` and step 01's matches, only for the explanatory note. None of them changed the list or the total. The check made me say so.
- **Brief 4:** asked again to use only the two named files, it confirms what Westgate *says*. Confirming that the invoices are open needs `invoices.csv`. The earlier brief 4 file does that check, and it matched.

## The hand-off (instruction 5)

- **How:** brief 3 went to a separate cloud thread with one instruction, complete on its own. It named the file, the dates, what to report and where to save the result, and said to send nothing and not to commit or push. Nobody watched it.
- **Where and how long:** it ran on its own fresh clone of the fork, in the cloud. It took about 14 seconds, from 22:16:47 to 22:17:01 UTC.
- **Result:** the same two invoices and **919.51**, matching my brief 3.
- **Branch to review:** none was pushed, because it was told not to. The result was copied to the project folder, and from there into this step's `work/`.

## My answer to Amira

**An AI can take these today, as tasks someone reviews:** matching payments, the aged report, reminder drafts, the list of accounts due a hold, and the month-end report. Steps 01 to 03 and these briefs did each one, and they held up when checked.

**None of them is yet a worker that runs every week with an owner.** That needs a role, limits and a lasting record, which steps 14 onwards build.

**An AI can't take decisions or anything that leaves the company**, however good it gets. That means:
- sending reminders or replies;
- approving holds, limits, credit notes, refunds and write-offs;
- anything to do with bank details.

The policy keeps these with Ben, Rosa and Amira. The announcement she keeps reading about offers templates for the month-end close, but none for receivables, and none changes who signs.

## ChatGPT run

Not done. It's optional, and this session has no ChatGPT access.

## To fill in yourself

These have to be in your own words, or from your own sitting, so I've left them for you:

- **Time:** how many hours the step took you.
- **One prompt you changed before pasting it, and why:** every prompt in this run was pasted as given. If you changed one in your own run, say which and why. If not, name one you *would* change now. For example, briefs 2 and 3 say "figures.csv" without saying whether "needs a person" payments should count.
- **Check yourself:** your score in each exam domain from the book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/) round, done on your own without AI. Add the sections you'll re-read for any domain under 70 percent.
- **Next day:** the fresh-thread test at the bottom of `work/where-it-lives.md`.
- **Reflection** (three lines):
  - What I learned:
  - What was hard, and how I got past it:
  - What I will learn next on my own:
