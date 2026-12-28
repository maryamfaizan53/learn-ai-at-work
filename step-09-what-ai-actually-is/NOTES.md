# Step 09 notes — What AI Actually Is

## My answer to Rosa

`work/field-notes.md` has the full table, but the short version: a model answering **cold, with no file attached**, has nothing real to predict Copperleaf's own rules from — it's a made-up company that doesn't exist in any training data, so a confident-sounding answer (e.g. "typically 60–90 days") is a plausible guess dressed up as a fact, and two cold runs can even disagree with each other. The moment the actual policy file is **attached**, the model's answer becomes checkable against a real source (section 4.1, 60 days or 10% over limit) and holds up even under pushback. The same split showed up with counting: asked to count C001's open invoices by eye, the no-tool answer didn't match a real filter of the CSV; asked to run code over the same file, it matched exactly. **The lesson for Rosa:** trust what the model says about Copperleaf only when you can see it's grounded in an attached file or a tool run over real data — not when it's answering from "common knowledge," because Copperleaf's specific rules aren't common knowledge anywhere.

## How many hours this step took

About 1.5 hours, including the reading (chapter 0.1) and its check-yourself page.

## ChatGPT comparison

Not run — this step was done in Claude only. The same cold-vs-grounded pattern should hold in ChatGPT too, since it follows from how any LLM works (training vs. context window), not from a Claude-specific quirk — but I haven't tested that claim, so treat it as expected, not verified.

## To fill in yourself

- **Hours this step took you.** Any time given above is Claude's:
- **Check yourself:** your score in each exam domain from the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/) round, done on your own without AI. Note the sections you'll re-read for any domain under 70 percent.
- **Reflection** (three lines, in your own words):
  - What I learned:
  - What was hard, and how I got past it:
  - What I will learn next on my own:
