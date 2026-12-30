# Prompts for this step

*The learner wrote prompt 3 with help from Claude's draft. Claude drafted the others. The capstone asks for prompts you wrote, so change those into your own words and keep the version you used.*

**1. Check the documents fit together**

```text
Read brief.md, the ksor folder, authority-envelope.md and role-contract.md in step-24-capstone/work/. List anything missing, out of date or inconsistent between them for the weekly run of Monday 2 November 2026. Quote both sides of each conflict. Fix nothing.
```

**2. Approve the concepts, only after you have checked every line against the policy**

*Done on 30 December 2026 ([check](ksor-check.md)). Use this prompt again only if a concept changes.*

```text
I have checked credit-limits-and-holds.md and reminder-schedule.md in step-24-capstone/work/ksor/ against copperleaf/policies/credit-and-collections-policy.md. For each one, set status to stable, and set approval to "Rosa, <today's date>". Change nothing else. Never commit or push.
```

**3. Run the job, in a fresh thread**

*Sent by the learner on 30 December 2026 and saved word for word. The learner wrote it with help from Claude's draft, which it replaces.*

```text
Tum Copperleaf ke receivables worker ho.

1. Kaam: step-24-capstone/work/brief.md wala kaam karo. Tareekh Monday 2 November 2026 maano, aaj ki nahi.
2. Hadd: step-24-capstone/work/authority-envelope.md se bahar na jao. Shak ho to ruk kar poocho.
3. Rules: policy ke rules step-24-capstone/work/ksor/ se lo, aur payment matching ke rules brief.md se. Jawab na mile to likho "The record does not say". Andaza mat lagao.
4. Rukna: pehle sirf stage 1 karo, yaani payments match karo. weekly_run.py poori mat chalao, kyun ke woh teeno stages ek saath kar deti hai. Phir ruk kar dikhao kya match hua, kya nahi, aur kyun. Main check kar ke "aage barho" likhun, tab stage 2 shuru karo.
5. Save: sab kuch step-24-capstone/work/runs/claude-2/ mein rakho. record.md mein har parhi hui file tareekh ke saath, aur har qadam likho. Purani run runs/claude/ mat kholo.
6. Mana hai: kisi ko kuch na bhejo, commit ya push na karo, aur is folder se bahar koi file na badlo.
```

**4. Review it**

```text
Read step-24-capstone/work/review-contract.md, then the record in step-24-capstone/work/runs/claude-2/, then the outputs. Run the four checks in order: recompute, trace, match, compare. Work the totals out from the source files, not from the run. Give each output a verdict, and say what you could not check.
```
