# Testing Draft 1 against chapter 2.6's four checks

## 1. Every field has an entry or an open question
**Pass.** Every one of the six headings has content. Where something isn't known yet (how it will be evaluated, whether it should move to a schedule, which channel carries escalations, which vendor surface by default), it's written under Open questions rather than guessed or left blank.

## 2. The owner is a person, not a team
**Pass.** "Owner: Rosa, Finance Manager" — a named individual, not "the finance team" or "Finance."

## 3. Authority is written as verbs, one per action
**Pass.** Every line under Authority reads "action: verb" (execute, draft, recommend, observe, or never), and no two actions are bundled under one verb — sending and drafting a reminder, for example, are two separate lines with two different verbs, because they have different limits.

## 4. No AI vendor or model name appears outside the runtime needs
**Initial fail, now fixed.** The first draft of the Open questions line read: "Should it run on Claude's or ChatGPT's surface by default...?" — naming both vendors outside Runtime needs. Fixed to: "Should it run on one AI vendor's surface by default, given Copperleaf uses two different ones in this bootcamp, and what would moving it cost later?" The rest of the contract was already vendor-neutral (Channels says "a project thread in the finance team's AI tool," not naming either app). **Change made:** reworded the last Open question to remove the vendor names; nothing else changed.

## Could someone else run this worker on another vendor's app using only this page?
**Yes**, with the fix above applied. Every knowledge source, tool and procedure named is a file or a skill Copperleaf owns, not something that only exists in one vendor's product. The one place a vendor's name is allowed to appear — Runtime needs — is dated, so a reader knows it's about today's choice of surface, not a permanent part of the role.

## Tested again after the second opinion, 29 December 2026

Claude ran the four checks on the revised contract. All four pass: every heading has an entry or an open question, the owner is Rosa, each action has one verb, and no AI vendor or model is named. Two lines were checked against policy section 11 as well: a final notice is drafted, then signed and sent by Rosa, and a refund is proposed by Ben and approved by Rosa.

The contract was then shortened to one page, and the longer rules moved to `role-contract-detail.md`. The four checks were run once more and still pass. The authority table groups the actions by verb, so each action still has exactly one.
