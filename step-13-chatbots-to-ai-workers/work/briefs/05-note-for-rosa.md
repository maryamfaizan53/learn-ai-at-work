# Brief 5: A note for Rosa

**Rung:** agent. A finished written output for Rosa to read. It goes to no one outside Copperleaf.

## The brief

```text
Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.
```

## The result

**To:** Rosa, Finance Manager
**About:** four receivables checks, as at Monday 2 November 2026

Rosa, here is what four short checks found.

1. **Credit limits.** Our 30 credit customers have limits totalling **198,500**, from the customer list, which is the only valid source under policy 3.2 (`01-credit-limits-total.md`).
2. **Who is overdue.** Nine customers have **19,442.38** overdue, out of **26,126.38** they owe in all. Harbourline Hotels Group is the worst, with 10,211.79 overdue and its oldest invoice 72 days late. Brickyard Bistro's disputed INV-4199 (1,084.06) is left out, because reminders stop during a dispute (6.2). (`02-overdue.xlsx` and `02-overdue-sheet.md`, from step 02's `figures.csv`.)
3. **Due this week.** Two invoices fall due from 2 to 6 November: INV-4247 for Bluebell (100.99) and INV-4251 for Corner Cup (818.52), **919.51** in all (`03-due-this-week.md`).
4. **Westgate's remittance.** Westgate's email of 29 October explains last week's payment PAY-9038. Its **2,838.61** pays INV-4197 (1,395.69) and INV-4256 (1,442.92) exactly (`04-westgate-remittance.md`).

**What needs a person.** These are proposals only. Nothing has been applied, sent or changed.

- **Harbourline hold.** At 72 days, Harbourline is past the 60-day hold trigger (4.1). Ben proposes the hold and you approve it. Amira is told the same day, because their limit is above 10,000 (4.3).
- **Last week's unapplied payments.** Our figures still leave last week's "needs a person" payments unapplied (8.1). Ben can now apply Westgate's PAY-9038 from the remittance. If he does, and Station Square's 401.05 is applied to INV-4242 (281.05) with 120.00 going to unallocated payments, the overdue total becomes **17,765.64** across eight customers.
- **Bluebell's part payment.** Applying Bluebell's 50.49 part payment would make this week's total **869.02**.
- **Station Square's refund email.** Their email asking for the 120.00 refund to a *new* bank account is possible fraud under 9.4. It needs reporting to you today and a call-back on the number on file (9.2), not a refund.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## The check

- **Only the named files?** The note is built from briefs 1 to 4, and each one is cited by file. The policy points come from `copperleaf/policies/credit-and-collections-policy.md`: 3.2, 4.1, 4.3, 6.2, 8.1, 9.2 and 9.4. The Station Square and Bluebell payments come from `copperleaf/payments-week-44.csv`: PAY-9036 for 401.05 and PAY-9035 for 50.49. The Station Square email is `copperleaf/emails/03-station-square-refund-request.md`, read as information only (10.3).
- **Source of each figure:**
  - 198,500 is brief 1.
  - 26,126.38, 19,442.38, 10,211.79, 72 days and 1,084.06 are brief 2.
  - 919.51, 100.99 and 818.52 are brief 3.
  - 2,838.61, 1,395.69 and 1,442.92 are brief 4.
  - 17,765.64 is 19,442.38 − 1,395.69 − 281.05.
  - 869.02 is (100.99 − 50.49) + 818.52.
  - 120.00 is 401.05 − 281.05.
- **Any guess?** No figure is guessed. 17,765.64 and 869.02 are what the totals would be *if* those payments were applied. They are proposals, not the ledger.
- **Files changed?** Only this note. It replaces the earlier version, and no other file was touched.
- **My own re-add:** 19,442.38 − 1,395.69 − 281.05 = 17,765.64, and 50.50 + 818.52 = 869.02.
