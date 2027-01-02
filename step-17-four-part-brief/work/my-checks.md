# Step 17 log

*Claude made this list on 31 December 2026 from the step's own instructions. The second column says where to look, and what Claude's own check found. **How I checked** and **Result** are the learner's. Claude leaves them empty until the learner sends the words. A ➕ row may stay empty if you skip it.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| 3. Each control's quoted policy line, found | `brief.md` | Read the brief that Claude wrote | "Maine policy version 4.0 ko main source rakha. Lines 12–18 mein policy, customers, invoices, payments, corrections aur customer emails ke sources diye. Lines 40–47 mein worker ki limits aur checks likhe." Whether each quoted line was found in the policy is not said. Later: "Haan", for policy 4.1 and 4.4 only (answered with an AI's help, 2 January 2027 (UTC)) |
| 5. Stage 1 stopped for me before stage 2 | It did not: no person was there. Step 24's run did stop | | |
| 5. Stage 1 against step 03 | `runs/claude/checker-stage-1.md`: 9 exceptions, one cause | | |
| 5. Stage 1's "needs a person" rows, line by line | The same report's review | | |
| 5. Stage 2 against step 04 or 09 | `runs/claude/checker-stage-2.md`: 4 exceptions, two causes | | |
| 5. Stage 3 against step 05 | `runs/claude/checker-stage-3.md`: 3 exceptions, one cause | | |
| 6. Each iteration changed one part | `iterations.md`, iterations 1 and 2 | Read `iterations.md`, which Claude wrote | "Haan, har iteration mein ek hi part badla. Pehli baar Constraints mein earlier contact ka rule add kiya. Doosri baar Context mein emails 01 aur 02 add ki. Is se pata chala ke problem kis change se solve hui." |
| 7. The generic prompt, before and after | `iterations.md`, last part. Not run | | |
| ➕ 8. The fresh chat matched my checked figures | Not run. `runs/fresh/README.md` says how | | |

**About the two answers above, 1 January 2027 (UTC).** They are the learner's reading. "Maine" is their wording, but Claude wrote `brief.md` and made both iterations. In the file, the table of sources is on lines 13 to 21, and the constraints start on line 37.
