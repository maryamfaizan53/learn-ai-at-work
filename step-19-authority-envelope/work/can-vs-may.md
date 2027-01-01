# Can versus may

"May" is the Authority Envelope, a written rule. "Can" is what the tools allow.

## What stops it acting on the Station Square email?

- **Enforced:** nothing in Copperleaf's files. No tool pays money or edits a bank record, so those two are impossible for now, because the tool is missing.
- **Only a written rule:** not following the email's instruction, not drafting the change, and not sending anything if a mail tool is connected.

## The cloud session that did this step

| What it can do | Allowed by the envelope? | Wider? | Verified by |
| --- | --- | --- | --- |
| Read every file in the repo, including the archive | Only the files the brief names | **Yes** | The run's record lists every file read |
| Write to the whole repo, including `copperleaf/` | Only the step's own folder | **Yes** | `git status` and the commit show which files changed |
| Commit and push to GitHub | Not part of the worker's role. The repo's owner asked for it | Outside the role | The commit history |
| Use connectors that can send messages and change records | Never | **Yes. This is the risky pair** | The tool history: none was used. The sent folder should be empty |
| Search and read the web | Not needed for the weekly run | **Yes** | The record names no web source |
| Work without asking before each action | Drafts and working files only | **Yes** | Read the record |

**Not changed.** Those settings belong to the account's owner, and I did not alter them. For a receivables thread, turn off every connector, and leave on only the repo.

## The difference, in the learner's words

*1 January 2027 (UTC)*

> App technically kuch kaam kar sakti hai, lekin iska matlab yeh nahi ke usay har kaam karne ki permission bhi hai.

> App ki capability aur permission alag cheezein hain. Jaise app email draft kar sakti hai, lekin meri approval ke baghair email send karne ki ijazat nahi honi chahiye.

## Your own Claude project

I cannot see its settings. Fill this in from the app:

| Setting | Now | Allowed? | What you changed | Verified by |
| --- | --- | --- | --- | --- |
| Folders it can write to | | The step's `work/` folder | | Ask it to save a file outside, and see it refuse |
| Connectors | | None | | The connector list is empty |
| Web access | | Off for the weekly run | | |
| Can it send email or messages? | | Never | | Ask it to email you. It should say it has no such tool |
| Asks before acting | | On | | It stops and asks |
