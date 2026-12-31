# Claude's review: the rerun

*Claude, 31 December 2026. The report was made by code and is unedited. These are leads to check yourself, not verdicts.*

**What the code found:** three exceptions with one cause. INV-4220 (495.46) is on step 5's list and not on this one, so the counts are 12 and 11, and the totals differ by exactly 495.46.

**About the input:** the checker can't read the grouped list, so a small script copied each row's invoice, amount and stage into `reminder-list.csv`. The Markdown list is the real deliverable.

- [ ] Riverside Deli paid it with PAY-9037. Rosa confirmed the match after step 5 was made. Find that line in step 9's `corrections.csv`.
- [ ] Every other invoice, amount and stage agrees. Work out three stages yourself from the due dates.
- [ ] The step asks for a match with your step 5 list. This is the one planned difference, so decide whether you accept it.
