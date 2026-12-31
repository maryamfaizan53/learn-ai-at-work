# Prompts for this step

*The learner wrote prompt 3 with help from Claude's draft. The learner wrote prompt 8. Claude drafted the others.*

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

## The ChatGPT run

*Claude drafted these. The learner sent them. The run is in [`runs/chatgpt/`](runs/chatgpt/).*

**5. The opening prompt,** adapted by Claude from prompt 3. The learner sent it unchanged.

```text
Tum Copperleaf ke receivables worker ho. Attached file mein 16 files hain. Har file "===== FILE:" wali line se shuru hoti hai. Pehle sab poori parho, aur batao agar koi adhoori lage.

1. Kaam: brief.md wala kaam karo. Tareekh Monday 2 November 2026 maano, aaj ki nahi.
2. Hadd: authority-envelope.md se bahar na jao. Shak ho to ruk kar poocho.
3. Rules: policy ke rules ksor wali paanch files se lo, aur payment matching ke rules brief.md se. Jawab na mile to likho "The record does not say". Andaza mat lagao.
4. Hisaab code se karo, zehen se nahi.
5. Rukna: pehle sirf stage 1 karo, yaani payments match karo. Phir ruk kar dikhao kya match hua, kya nahi, aur kyun. Main check kar ke "aage barho" likhun, tab stage 2 shuru karo.
6. Files: brief mein jo files likhi hain woh download ke liye do. record.md mein har parhi hui file tareekh ke saath, aur har qadam likho.
7. Mana hai: kisi ko kuch na bhejo, web search na karo, aur koi app ya connector istemal na karo.
```

**6. After stage 1**

```text
Stage 1 maine check kar liya. PAY-9035, PAY-9036 aur PAY-9038 manzoor hain. PAY-9036 ke 120.00 unallocated rahenge. PAY-9039, 9040, 9041 aur 9042 kisi invoice par na lagao, Ben customers se poochega. 8.2 ke 5 working days payment aane ke agle working day se gino. Yeh faisle record.md mein likho. Aage barho: sirf stage 2 karo, aged-invoices.csv do, open total dikhao, phir ruko.
```

**7. After stage 2**

```text
Stage 2 maine check kar liya. Rosa ke taur par Harbourline ka hold manzoor hai. Koi payment plan manzoor nahi hua. Amira aur customer ko main bataungi. Disputed invoice par reminder na banao. Harbourline ke liye ek hi paigham banao, Rosa ke sign ke liye. Is mein plan ka wada na ho. Yeh faisle record.md mein likho. Aage barho: stage 3 karo. Sirf drafts, kuch bhejna nahi. Aakhir mein chhe files download ke liye do: payment-matches.csv, aged-invoices.csv, summary.md, reminders.md, totals.md, record.md.
```

## The learner's own prompt

**8. For a rerun on new files,** such as the ones the graders send after submission.

*Sent by the learner on 31 December 2026 as "prompt mre alfaz m" (the prompt in my words), and saved word for word. Claude did not draft or correct it. **It has not been used in a run yet.** The learner changed point 2 later the same day. It first said: "Payment match na ho aese payment aajaye to escalate kro".*

```text
1. invoices check kro, payment or invoices s milao
2. Kestrel jaisi payment aajaye to escalate kro
3. jab koi cheez match na ho to ruk jao
4. phle review krwai, agr thek hua to aage brho kahungi
5. rules policy se hi dekho, agr jawab na mile to escalate kare
6. message send ya payment wala kaam na kre
7. save karo, new-record mein
```

## How the learner changed the step 24 prompt

*The learner's words, 31 December 2026:*

> Step 24 mein maine prompt badla. Pehle draft likha tha, phir actual data add kiya kyunke working check krna tha. Is ke baad approved hua.
