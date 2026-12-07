import sys,re,pathlib
root=pathlib.Path(sys.argv[1])
p=root/'step-27-timed-practice/README.md'; s=p.read_text()
i=s.index('**5. Final rehearsal'); j=s.index('**6. Read the trend.**')
new='''**5. Final rehearsal: the bootcamp's CCAO-F 1.1 mock.** The book's sample exam shuffles the same questions each time, so familiarity can lift your score. Before you book, sit the bootcamp's fixed mock in this step's [`mock/`](mock/) folder: 70 questions on CCAO-F 1.1's own blueprint (11 on domain 1, 14 on domain 2, 10 on domain 3, 13 on domain 4, 10 on domain 5 and 12 on domain 6), across all 21 skills, and none of them taken from the book's sample exams or from this bootcamp's practice questions. Every learner sits the same mock, so scores can be compared.

Don't open either file until you sit it. Close every AI app, open only [`mock/questions.md`](mock/questions.md), and answer all 70 in 120 minutes, writing your answers in `work/mock/my-answers.md`. Then open [`mock/answers.md`](mock/answers.md), mark your own answers, and copy its domain table into `work/mock/review.md` with your scores. Under the table, for every question you missed, write in one line, in your own words, why the right answer is right. If you think a key is wrong, check it against the book section it names and say what you found: a well-argued disagreement counts in your favour. Record your score overall and by domain in `trend.md`. Aim for **80 percent or better, with no domain under 70 percent**. If a domain falls short, revise it as in [step 26](../step-26-revise-weak-domains/) before you book. Never paste the mock's questions into an AI chat: it is your one unseen rehearsal.

'''
s=s[:i]+new+s[j:]
R=[(re.compile(r"- `work/mock/`: the unseen CCAO-F 1\.1 mock[^\n]*"),"- `work/mock/`: your answers to the bootcamp's mock (`my-answers.md`) and your `review.md`: its marking, your score in each domain, and any key you disagree with"),
   (re.compile(r"- \[ \] \*\*The mock was unseen and checked\.\*\*[^\n]*"),"- [ ] **The mock was unseen and honest.** You opened `mock/questions.md` only when you sat it, in one timed sitting with no AI app open, marked it yourself against `mock/answers.md`, and checked against the book any key you disagree with."),
   (re.compile(r"- \[ \] `work/mock/`: `questions\.md`, `key\.md` and `review\.md`"),"- [ ] `work/mock/`: `my-answers.md` and `review.md`"),
   (re.compile(r"If you want a second unseen mock, have ChatGPT write one with the same prompt as instruction 5: a different AI writes differently, so it tests you in a new way\."),"If you want a second unseen mock, ask ChatGPT for 70 new scenario questions in the same domain counts, with the key in a separate file, and check every key you count against the book: an AI-written key can be wrong.")]
for rx,b in R:
    s,n=rx.subn(b,s); assert n==1,rx.pattern
p.write_text(s)
p=root/'AGENTS.md'; s=p.read_text()
a="then a 70-question CCAO-F 1.1 mock on unseen questions that Claude writes into files the learner doesn't open until the sitting (domain counts 11, 14, 10, 13, 10, 12; keys checked against the book; aim 80 percent, no domain under 70)"
assert a in s
s=s.replace(a,"then the bootcamp's fixed 70-question CCAO-F 1.1 mock in `step-27-timed-practice/mock/` (`questions.md` and `answers.md`, bootcamp-owned like step 23's `failed-run/`; domain counts 11, 14, 10, 13, 10, 12 across all 21 skills; aim 80 percent, no domain under 70). Keep it unseen: never reuse its questions in a step's practice questions or anywhere else")
p.write_text(s)
print('ok')
