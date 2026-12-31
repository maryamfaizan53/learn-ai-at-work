# CCAO-F 1.1 Mock Exam A, Version 2

> ⏱️ **70 questions, 120 minutes.** Sit this only when [step 27](../README.md) tells you to, in one sitting: on [its own page](https://panaversity.github.io/learn-ai-at-work/practice/mock-a.html), which keeps the time and shows no answer before the end, in the practice-questions skill's mock mode (`Use the practice-questions skill to run Mock A.`), which gives no help until you finish, or here with every AI app closed. Write your answers on paper or in your own `work/mock/my-answers.md` (one line each, such as `12. B` or `31. A, C`). Don't open [`answers.md`](answers.md) until you have answered all 70.

This mock follows the CCAO-F 1.1 exam guide's blueprint: 11 questions on domain 1, 14 on domain 2, 10 on domain 3, 13 on domain 4, 10 on domain 5 and 12 on domain 6, across all 21 skills, in mixed order. Half of the questions are on eight cases, four or five on each, and the other half stand alone. A case holds for the questions under it, down to the next heading, and it often decides between two options that are both good practice: look for the fact or the constraint that settles it. Each question says how many answers to choose. The questions were written for this bootcamp. They are not the exam's own, and none is taken from the book's sample exams, from Mock B or from the practice questions.

> **Version 2, 27 December 2026.** The questions are new or rewritten. If you sat the first version, don't compare the two scores.

#### Case 1: Flour prices in print

> Haruka edits Udon Trade, a monthly magazine for noodle shops, printed in Osaka, Japan. The next main story is about flour prices. Claude drafted it from the farm ministry's price tables, a survey of 212 shops, and the transcripts of six interviews. An assistant typed these, and each speaker has read and signed the text.
>
> The ministry gives the price of flour as it leaves the mill. The survey gives the price that shops paid.
>
> The story also goes into the magazine's app. Shop owners open it for a minute between customers, to see if a bowl of noodles now costs them more. Buyers for chains get all prices in a file of their own.
>
> At the end, Claude looks for sentences that contradict each other. In a test on ten old stories, each with one such mistake, the middle model always found the same eight, also with more effort. The largest model found all ten, but took 40 minutes instead of four.
>
> **Constraints**
>
> 1. The pages go to the printer at 17:00 today. It is now 14:00.
> 2. A printed page can't be corrected.
> 3. Haruka signs the pages.

**1.** One quote in the draft sounds hard: "I'd rather close than serve cheap noodles." The same words stand in the transcript. What should Haruka do with the quote? *Choose one.*

- **A.** Listen to the recording first
- **B.** Print it as it stands
- **C.** Leave it out of the story
- **D.** Print it in softer words

**2.** At 16:00, Haruka sees that the opening sentence has no source: "A big mill will close in spring." The mill's office opens again tomorrow. What should Haruka do? *Choose one.*

- **A.** Keep it, and put any correction in the app
- **B.** Take the sentence out, and send the pages
- **C.** Write "may close" instead, and send the pages
- **D.** Hold the pages until the mill has answered

**3.** In which form should the story go into the app? *Choose one.*

- **A.** As a short text with the main point first
- **B.** As the full story with its price boxes
- **C.** As a chart that shows the last two years
- **D.** As a table with one price in each row

**4.** At 14:30 the story is ready for Claude's last search. Which setting should Haruka choose? *Choose one.*

- **A.** The middle model, run three times
- **B.** The middle model, more effort
- **C.** The middle model, normal effort
- **D.** The largest model, normal effort

**5.** Next month's story is on rice, from the same kinds of sources. The ministry and the survey will again give different prices. Which line belongs in the brief? *Choose one.*

- **A.** "Where the two prices differ, give the average and name both."
- **B.** "Where the two prices differ, the ministry's price is the right one."
- **C.** "Where the two prices differ, use the one with the later date."
- **D.** "Take mill prices from the ministry, shop prices from the survey."

#### Single questions

**6.** An insurer's office has 900 claims to check. Claude splits them between four helpers, and each helper sees only its own part. Which two checks must run on all 900 together? *Choose two.*

- **A.** Has a claim been sent in twice?
- **B.** Is each claim under its own limit?
- **C.** Does each claim have a signed form?
- **D.** Do the claims add up to the ledger's total?

**7.** An agency writes catalogues for six museums. It keeps one Claude project for each museum, with that museum's words and rules. Before delivery, each catalogue text goes through the same 14 checks, in the same order. The checks change about four times a year. Where should they be kept? *Choose one.*

- **A.** In one skill, which all six projects can use
- **B.** In a seventh project, to which each text is moved
- **C.** In the instructions of each of the six projects
- **D.** In the organization's instructions, for all chats

**8.** Claude has drafted a notice on new parking rules for a block of flats, from the minutes of the owners' meeting. The reviewer finds four problems. Which one must NOT go back to Claude? *Choose one.*

- **A.** It gives the start as 1 May, but the minutes say 1 June.
- **B.** It gives a fine of 30 euros, but the owners haven't set one yet.
- **C.** It says "owners" everywhere, but most of its readers are tenants.
- **D.** It leaves out the rule for guests, which is in the minutes.

**9.** The HR lead of a brewery sets up a project where all staff can ask about leave. Its knowledge holds the leave policy, and a table with the days that each person has left. What should they change before staff get access? *Choose one.*

- **A.** Take the table out, and send staff to the HR system for it
- **B.** Upload a new table each week, so the days are up to date
- **C.** Tell Claude to give each person only their own number of days
- **D.** Replace the names in the table with the staff numbers

#### Case 2: Thirty-eight pay runs

> Planillas Tunari in Cochabamba, Bolivia, runs the pay of 38 small companies. Each month a client sends the hours of its staff. Claude compares them with the work contracts and lists the odd lines. A clerk checks the list, and the payroll program works out the pay.
>
> Ivan, Nilda and Edgar are the three clerks. Each writes their own request to Claude, so the lists differ. Renata, who leads the office, wants one shared setup. An archive holds the checked list of every month since January, with the files that it came from.
>
> In January, Ivan and Edgar had a morning of training on the clients' rules. Nilda started in April, and got only a login.
>
> **Constraints**
>
> 1. Clients' contracts keep names and ID numbers out of AI tools. Staff codes may go in. Each client gave its own codes, and works with them every day.
> 2. Only a client may change the hours of its staff.
> 3. Ivan leaves before the June run, and nobody takes their place. The old way ends with the May run, which is done. Today is 14 May.

**10.** Some odd lines are plain typing mistakes, such as 88 hours for 8. The office wants to lose less time on them. Who should correct such a line? *Choose one.*

- **A.** Claude, with a clerk who checks each change
- **B.** The client, after a question that Claude drafts
- **C.** A clerk, after a proposal that Claude makes
- **D.** A clerk, with a note to the client afterwards

**11.** Ivan has written a first version of the shared setup. Which two steps should Renata take now? *Choose two.*

- **A.** Run it beside the old way until August
- **B.** Run it on past months, and compare the lists
- **C.** Make Nilda or Edgar its owner from now on
- **D.** Make Ivan its owner, as they know it best

**12.** The list of odd lines for a bakery is checked, and the bakery's manager wants it today. In which form should it go out? *Choose one.*

- **A.** With the job title of each person, not the code
- **B.** With names that a clerk adds outside Claude
- **C.** With names that Claude adds from the code list
- **D.** With the codes, exactly as Claude made it

**13.** Renata wants to know if names have gone into Claude since January. There is time to open 12 of the old uploads. Which ones should be opened first? *Choose one.*

- **A.** Files from the clients with the most staff
- **B.** Four files from each of the three clerks
- **C.** Files that Ivan uploaded, before Ivan leaves
- **D.** Files that Nilda has uploaded since April

#### Single questions

**14.** A library's director must decide tomorrow on this plan, which Claude drafted from checked figures.

```text
Decision: open on Sundays from 1 March? We advise yes.
1. Hire two people. Owner: Mei. By 10 Feb. 1,900 a month. Risk: too few apply.
2. Tell the members. Owner: the team. By 20 Feb. 300 once. Risk: mail unread.
3. Extend the cleaning contract. Owner: Paulo. By 25 Feb.
   Cost: 400 to 500 a month, exact price by 12 Feb. Risk: price too high.
Not known: how many visitors would come on a Sunday.
```

Which two changes does the plan need before it goes to the director? *Choose two.*

- **A.** Move the advice to the end, after the three actions
- **B.** Put one exact cost for the cleaning in the third action
- **C.** Add a first action that tests the number of visitors
- **D.** Name one person who owns the second action

**15.** Claude copies a scanned list of 300 machine parts into a table. Ten rows are missing. The user makes the brief clearer twice, and each time ten or so other rows are missing. What should they do next? *Choose one.*

- **A.** Add the number 300 to the brief, and ask for the full table once more
- **B.** Run the brief three times, and put the three tables together
- **C.** Have the list copied page by page, and count the rows of each page
- **D.** Start a new chat with the clearer brief, and copy the list again

**16.** Ilona plans tours for schools in one Claude project. Today they read through the project's memory. It holds these four lines, and all of them are true today.

```text
1. Schools get 12 percent off from 30 pupils.
2. The bus for the tour on 9 May is booked.
3. Ilona wants the price first, then the program.
4. Ilona reads the drafts before ten each morning.
```

Which two lines should Ilona take out of memory, and keep in a better place? *Choose two.*

- **A.** The line on the price first
- **B.** The line on the drafts
- **C.** The line on the bus
- **D.** The line on the 12 percent

**17.** Claude has written a guide to the new till, for sales staff on their first day. All its steps are correct. Which two findings show that it isn't fit for its purpose? *Choose two.*

- **A.** It doesn't say what to do when a customer's card fails.
- **B.** It doesn't say how the manager sets up the till at night.
- **C.** It takes 40 minutes to read, and the shop opens in 15.
- **D.** Its headings differ from those in the other shop guides.

**18.** Three travel advisers use the same saved prompt for trip plans. The plans look alike, but the hotels and dates in them are often wrong or missing. The last runs show this.

```text
Adviser 1: saved prompt + the client's bookings
Adviser 2: saved prompt + own notes from a phone call
Adviser 3: saved prompt + bookings + own notes
```

What will make the plans reliable? *Choose one.*

- **A.** Fix what each run is given, and stop if a part is missing
- **B.** Add a finished plan to the prompt, as an example to follow
- **C.** Add a rule to the prompt that hotels and dates must be right
- **D.** Give all the trip plans to the adviser with the best results

#### Case 3: Offers for 140 items

> Selam buys supplies for a city hospital in Hawassa, Ethiopia. The hospital needs 140 items for next year, from gloves to bandages. Suppliers sent 58 offers on paper, and Selam has scanned them.
>
> Claude reads the scans into a table, which goes straight into the hospital's own program. This program takes five columns and refuses a file with any other: supplier, item, price of a box, pieces in it, and days to delivery. It works out the price of one piece by itself. Some suppliers sell gloves in boxes of 50, others in boxes of 200.
>
> The offers also differ in quality. So Claude writes a short comparison in words for the committee.
>
> The committee has five members. They meet on Thursday in a room without computers.
>
> **Constraints**
>
> 1. The committee chooses a supplier for each item, and every member signs next to each choice.
> 2. Offers closed last Monday. Since then, nobody may ask a supplier for a missing fact.
> 3. An offer without a delivery time isn't compared. It goes on a separate list.

**19.** Claude splits the comparison in words among four helpers. Each helper sees only its own part. How should the work be shared out? *Choose one.*

- **A.** By item: each helper gets all the offers for 35 items
- **B.** By kind: two helpers take quality, two take delivery
- **C.** By page: each helper gets a quarter of the scans
- **D.** By supplier: each helper gets 14 or 15 whole offers

**20.** In Claude's table, one offer has a delivery time of five days. On the scan, that line is empty. What should Selam do with the offer? *Choose one.*

- **A.** Move it out of the comparison, to the other list
- **B.** Keep the five days, and mark them as a guess
- **C.** Write "not stated", and leave it in the table
- **D.** Send the supplier a question about the missing time

**21.** What should the five members have in front of them on Thursday? *Choose one.*

- **A.** A printed list with one row for each item
- **B.** A spreadsheet that each member can filter
- **C.** A set of slides with a chart for each supplier
- **D.** A two-page memo that opens with the decision

**22.** Selam tells Claude how to read the scans. Each row will hold one product from one offer. Which two lines belong in the brief? *Choose two.*

- **A.** "Give one price for each piece, worked out with code."
- **B.** "List the scan and the page of each row in a second file."
- **C.** "Name the scan and its page at the end of each row."
- **D.** "Give box price and box size in two columns, as written."

#### Single questions

**23.** Since Monday, a design studio's drafts end with a long legal text, though the project's instructions say, "No closing text." The project's files, instructions and skills are unchanged. The company's Claude plan is managed by one person, its Owner. Which two steps should the project's lead take? *Choose two.*

- **A.** Agree with the Owner which of the two rules should give way
- **B.** Move the work into a new project that has the same line
- **C.** Ask the Owner if the company's instructions changed
- **D.** Write the project's line again, in stronger words and at the top

**24.** A consultant has researched four questions for a client's market report, and has checked the sources. Before the analysis starts, the client writes, "Please look at profit in question two, not at sales." What should happen next? *Choose one.*

- **A.** Research question two again right away, as the analysis waits
- **B.** Finish the report as agreed, and add a chapter about profit
- **C.** Agree the new question in writing, and redo what rests on it
- **D.** Start the four questions afresh, so that the report is consistent

**25.** A caterer dropped a supplier in March. Claude still suggests this supplier, also in new chats of the same project. The project's files and instructions don't name the supplier. What should the caterer do? *Choose one.*

- **A.** Choose a stronger model, which keeps closer to the files
- **B.** Write in the instructions that the supplier must not be named
- **C.** Start the next chat with a list of the present suppliers
- **D.** Delete the note about the supplier in the project's memory

**26.** A checked analysis says: "Sales fell by 4 percent. Nearly all of the fall comes from the Lyon shop, which was closed for repairs." All shop managers will see one line on a screen. Which line should go up? *Choose one.*

- **A.** "Sales down 4 percent, nearly all from Lyon's closed shop"
- **B.** "Sales down 4 percent across the whole company"
- **C.** "Sales slightly down, as Lyon's shop was closed for repairs"
- **D.** "Sales down 4 percent. We need a stronger month in every shop"

#### Case 4: Messages from fourteen towns

> Mulembe Water serves 14 towns in eastern Uganda. Customers send some 900 text messages a month. Claude sorts them into leaks, bills and other matters, and drafts an answer to each from the billing system. An agent checks the label and the draft, and sends the answer. In two months the agents changed 4 of 1,800 labels, and one draft in nine. A message with a wrong label comes back to the desk within the hour.
>
> Akello leads the desk, with four agents. The bills show how much water each town bought. Only two towns have a main meter, which shows how much went in. Such a meter can be hired by the week.
>
> **Constraints**
>
> 1. Under the AI policy, customers' messages and data may go into the company's Claude workspace, and into no other AI tool. Okot, the director, owns the policy.
> 2. Only Okot signs when a customer's water is cut off.
> 3. One customer in five pays at a village shop. These payments reach the billing system up to three weeks late.

**27.** The four agents can't keep up with the checking. What should Akello change? *Choose one.*

- **A.** Check both in full, and let the wait grow
- **B.** Check a sample of the labels, and every draft
- **C.** Check every label, and a sample of the drafts
- **D.** Check both in full, but only for leaks

**28.** The village shops will put up a sign about the answers that the desk sends on bills. Which sentence should stand on it? *Choose one.*

- **A.** "The answers include what you paid here the day before."
- **B.** "The answers are read by an agent, so you can rely on them."
- **C.** "The answers can be wrong, as an AI writes the first draft."
- **D.** "The answers may leave out what you paid here this month."

**29.** Okot wants a plan that says in which three towns new pipes would save the most water. Claude has counted the messages about leaks in each town, and Akello has checked the count. What comes next? *Choose one.*

- **A.** Count the messages again by hand in three towns
- **B.** Write "not known yet", and propose meters for a test
- **C.** Write the plan for the towns with the most messages
- **D.** Compare water in and water sold, town by town

**30.** The billing team wants Claude to read the payment history of customers who owe money, and to suggest for each a payment plan or a cut-off. Which two safeguards does this use need most? *Choose two.*

- **A.** Claude explains to each customer why it chose them
- **B.** Okot can see the reasons, and refuse any name
- **C.** A manager compares each name with the billing system
- **D.** Staff ask the village shops about each name first

**31.** Some messages are in Swahili, which the agent on duty can't read. A colleague shows them a free translation app that uses AI. What should the agent do? *Choose one.*

- **A.** Have Claude translate them in the workspace
- **B.** Ask Okot whether the app may be used, and wait
- **C.** Use the app for leaks, and wait with the bills
- **D.** Use the app, after taking out names and numbers

#### Single questions

**32.** A gym collected its members' heart rates to plan their training. The company's Claude workspace is approved for health data. Marketing now wants Claude to find in it which kinds of members might buy vitamins. What comes first? *Choose one.*

- **A.** Replace the members' names with codes in the file
- **B.** Ask the data's owner whether this use is allowed
- **C.** Make sure that marketing uses only the workspace
- **D.** Cut the file down to the columns that are needed

**33.** A transport firm has four jobs for Claude. For which two should it have Claude write and run code? *Choose two.*

- **A.** Finding the price of diesel at the border this morning
- **B.** Finding order numbers that are in both of two long lists
- **C.** Working out the fuel cost per lorry from 2,300 receipts
- **D.** Sorting 40 letters by how angry the customers sound

**34.** Twenty agents of a phone company answer customers all day with one Claude project. The lead wants to rewrite its instructions for complaints, and isn't sure how the answers will change. What is the best way to do it? *Choose one.*

- **A.** Change it in the evening, and ask the agents to report odd answers
- **B.** Change a copy of the project first, and try old complaints on it
- **C.** Change one line each day, so that the cause of a fault is clear
- **D.** Change it for complaints about bills first, and for the rest later

**35.** Claude has drafted 25 letters for a notary's office. Just before sending the third one, an assistant sees another client's tax number in it, and takes it out. No letter has left the office. Which two steps come next? *Choose two.*

- **A.** Watch for it in later runs, and report a second case
- **B.** Look for the same fault in the other 24 letters
- **C.** Tell the other client that their number was at risk
- **D.** Report it today to the person who owns the risk

#### Case 5: Shoes that come back

> Giulia leads customer care at Passolungo, an online shoe shop in Verona, Italy. Last season, customers sent back 6,200 pairs. Each came with a note that names the model and the reason. Half of the notes are about size. The shop sold 60 pairs of every model.
>
> Today is Wednesday. The owner, Marco, orders the spring shoes on Friday. Marco wants to drop about a third of the models: those that came back most, whatever the reason.
>
> Claude will also write a line of size advice for 400 web pages, one for each model, such as "Runs small. Take one size up." In a trial, Claude's count for a model was never wrong by more than one. Giulia can check about 50 counts or lines in one sitting.
>
> With Claude, Giulia agreed on nine reasons for a return, and on rules for unclear notes. Both are written down in a file in the project.
>
> **Constraints**
>
> 1. A person approves every text before it goes out.
> 2. The page of a dropped model leaves the website on Saturday.
> 3. A model gets size advice only if five or more notes are about its size.

**36.** Claude's list for Marco gives every model with its number of returns, the highest first. A colleague says that a bare count isn't fair to a model. What should Giulia do with the list? *Choose one.*

- **A.** Compare each count with the notes first
- **B.** Add the reasons to each count
- **C.** Give it to Marco, just as it is
- **D.** Divide each count by the pairs sold

**37.** When should Claude write the lines of size advice? *Choose one.*

- **A.** Today, in batches of 50 with a check each
- **B.** Today, for the models that come back most
- **C.** After Friday, for the models that stay
- **D.** Today, for all the models in one run

**38.** Claude has picked the models that get size advice. Giulia has one sitting to compare its counts with the notes. Which models should come first? *Choose one.*

- **A.** Those with four or five notes on size
- **B.** A sample of 50, drawn by chance
- **C.** Those with the most notes on size
- **D.** Those with the highest price

**39.** Next season there may be 9,000 notes, so Claude will sort them in batches. How should Giulia arrange the chats? *Choose one.*

- **A.** One chat in the project for all the batches
- **B.** A new project for each batch, with one chat
- **C.** A new chat in the project for each batch
- **D.** A new chat for each batch, with a handover note

#### Single questions

**40.** A tenants' union has a project with the line, "Keep answers under 100 words." Advisers read the answers out on the phone, and have no time to ask Claude again. They like short answers. But callers act on what they hear, and twice a caller lost money through an exception that Claude had cut. Which line should replace it? *Choose one.*

- **A.** "Give a complete answer, however long it is."
- **B.** "Under 100 words, unless the adviser asks for more."
- **C.** "Under 100 words. Say so if you left out exceptions."
- **D.** "Give a short answer first, then every exception."

**41.** A physiotherapy practice lets Claude write to patients whose visit has to move. The brief says, "Don't write 'cancelled'." Now the letters say "called off" or "won't take place", and patients still don't book again. Which line should replace it? *Choose one.*

- **A.** "Say that the visit is moving, as patients who think it is off don't book again."
- **B.** "Don't write 'cancelled', 'called off', 'dropped', 'ended' or 'won't take place'."
- **C.** "NEVER write 'cancelled', 'called off' or any other word with the same meaning."
- **D.** "Write to patients in warm and positive words, and thank them for their patience."

**42.** At a parcel depot, Claude compares 300 deliveries a day with the promised times, by fixed rules, and marks the doubtful ones. The depot's head was told, "It only makes a draft." Now they compare all 300 by hand again. What should the planner tell them? *Choose one.*

- **A.** That the list has been right for two months, so it can be used
- **B.** That Claude now does the whole list by itself, day after day
- **C.** What Claude compares on each line, and what's left to check
- **D.** That a full check is wise, because any AI can make mistakes

**43.** A personnel officer gives Claude the full description of a job, and asks for an advert for a night supervisor. The draft is correct about the job, but it could be for anyone, and it invites questions about pay. Which two lines should they add? *Choose two.*

- **A.** "Name every task from the attached description of the job."
- **B.** "You are a recruiter with twenty years of experience."
- **C.** "Leave out the pay, because it hasn't been agreed yet."
- **D.** "It is for packers who already work here and know the building."

**44.** The rule says that Petra checks and signs every wage file before it goes to the bank. Today is pay day, and Petra is ill at home. The rule names no deputy. The file has to leave by 16:00. What should the wage office do? *Choose one.*

- **A.** Ask the rule's owner to name another signer in writing, now
- **B.** Wait for Petra, and tell the staff that wages will come later
- **C.** Have the clerk who made the file check it twice, and then sign it
- **D.** Send the file, and let Petra check it when they are back

#### Case 6: The front desk project

> Tallbacken is a language school in Uppsala, Sweden. Four people work at its front desk. Their Claude project drafts answers to students, and one of the four checks and sends each answer. The project's knowledge holds one course guide for all seven languages, Swedish among them. Students often ask about two languages in one mail.
>
> When a student wants to change to another course, the desk uses a skill, a saved set of steps for that mail. All other mails follow only the project's instructions.
>
> The 22 teachers use the same company plan, in projects of their own. They too send mails in Swedish to their students, about homework and tests.
>
> Elin, the head of the school, approves the course guide and the timetable, and publishes them. A new timetable comes out each Monday.
>
> **Constraints**
>
> 1. The drive connector shows Claude all that the connected account can open. The desk's account opens the whole school drive, with drafts and staff files.
> 2. A price or a rule may stand in one place only, the course guide. All else points to it.

**45.** A colleague wants to split the project into seven, one for each language, so that each stays small. What should the desk do? *Choose one.*

- **A.** Split it, so that each holds only what it needs
- **B.** Let each of the four set up a project of their own
- **C.** Keep one project for all the languages
- **D.** Split off the two languages with most students

**46.** The desk wants Claude to answer questions about rooms and times. How should the timetable reach the project? *Choose one.*

- **A.** Connect the drive, so that Claude reads it fresh
- **B.** Connect the drive, and tell Claude to skip drafts
- **C.** Copy the times into the project's instructions
- **D.** Replace the uploaded file every Monday

**47.** Elin writes a new line: "Use easy words with students who are new to Swedish." Where does this line belong? *Choose one.*

- **A.** In each request, as the student's level varies
- **B.** In the account instructions of the four
- **C.** In the instructions of the desk's project
- **D.** In the organization's instructions for all

**48.** The fee for changing to another course went up last month, and Elin put it in the guide. Drafts now give the new fee, except those that confirm a change of course. What is the lasting repair? *Choose one.*

- **A.** Write the new fee wherever the old one still stands
- **B.** Make the skill point to the guide for the fee
- **C.** Put the new fee at the top of the guide, in bold
- **D.** Make the instructions point to the guide for the fee

#### Single questions

**49.** A trade union's office has time to turn one job into a saved setup that Claude repeats. All four jobs may go into the tool. Which one should it choose? *Choose one.*

- **A.** The yearly report: always in the same form, four working days
- **B.** The table of new members: weekly, from one form, 40 minutes
- **C.** The chair's speeches: two a week, all different, three hours each
- **D.** The room list: every day, from one calendar, about one minute

**50.** A museum orders labels from a translation office. It has heard that the office uses Claude, and asks, "Can you promise that there are no mistakes?" Which answer is best? *Choose one.*

- **A.** "No. A translator checks every line, and we correct what still slips through."
- **B.** "Nearly. A second AI reads every line, and a translator reads where the two differ."
- **C.** "Claude writes only the first draft. Our own translators finish it, as they always have."
- **D.** "No. AI makes mistakes, so please read all of the labels before you print them."

**51.** In an approved workspace, Claude made a list of 12 staff with long sick leave. The connector saved it in the folder "Management", which 30 people can open. Only two people need it. Which two steps put this right? *Choose two.*

- **A.** Move it to a folder that only the two can open
- **B.** Replace the names with staff numbers, and leave it there
- **C.** Have one of the other 28 try to open the old link
- **D.** Write "confidential" in its title, and tell the 30

**52.** Each month, in a new chat, Claude sorts a charity's expenses. One month a bus ticket is under "Travel", the next under "Transport", then under "Trips". The totals can't be compared. What should change in the brief? *Choose one.*

- **A.** A closed list of labels, with one for "none of these"
- **B.** A line that asks for the same labels every month
- **C.** Ten expenses from last month, each with the right label
- **D.** A higher effort setting for the monthly sorting

#### Case 7: The Friday farm note

> Lucía heads the research desk of a bank in Asunción, Paraguay. Every Friday the desk sends a two-page note to 40 loan officers, who lend money to farms. Claude drafts it in a project, in a new chat each week.
>
> Page one gives the week's prices and the river level. Its title names the product that moved most, and a table shows the averages of past years. Page two describes one region. A draft takes Claude five minutes, and Lucía needs 45 minutes to check it.
>
> The branches also want a poster for farmers with the main prices. It will hang there from Monday at 8:00, and Lucía would need 20 minutes to check it.
>
> The prices are in the desk's sheet on the shared drive. Colleagues correct it until 11:00 on Friday.
>
> The brief asks for "prices, stocks and the outlook for soy and beef". The project's instructions say: "Give no forecast." The project's files hold the notes of the past five years.
>
> **Constraints**
>
> 1. The note goes out on Friday at noon, signed by Lucía.
> 2. The bank has turned off all connectors in Claude.
> 3. Officers and branches may use only figures that the desk has published.

**53.** How should the desk's prices reach Claude? *Choose one.*

- **A.** By a connector that reads the drive
- **B.** By a new upload of the sheet each Friday
- **C.** By a web search for the day's prices
- **D.** By one copy in the project's files, for the whole season

**54.** The last two drafts said that soy "will get dearer". Everything else was right. What should Lucía change? *Choose one.*

- **A.** The model: use a stronger one for the draft
- **B.** The brief: say again that forecasts aren't allowed
- **C.** The chat: start a new one from the same brief
- **D.** The brief: take the word "outlook" out

**55.** At 11:50 the check is done. Then Lucía sees that the soy price is Thursday's. Claude puts in the right one, and changes nothing else. Which two places should Lucía read again before the note leaves? *Choose two.*

- **A.** The table with the yearly averages
- **B.** The title at the top of page one
- **C.** The line about the river level
- **D.** The sentence on how far soy moved

**56.** When should Claude make the poster, and from what? *Choose one.*

- **A.** On Monday at 7:00, from the sheet as it is then
- **B.** On Thursday, from the sheet as it is that day
- **C.** On Friday at 11:00, from the sheet, with the note
- **D.** On Friday afternoon, from the note that went out

**57.** An officer has to decide on a loan. They ask how the soy price moved in a dry year, three years ago. What should the desk use to answer? *Choose one.*

- **A.** The Research feature, with a list of the sources
- **B.** A web search, limited to official price pages
- **C.** Code, run on this week's sheet of prices
- **D.** The project, with the old notes as the source

#### Single questions

**58.** A travel insurer has this plan for customers' claims. Claude's usage policy counts insurance decisions about people as high-risk.

```text
1. Claude reads each claim and recommends to pay or to refuse.
2. A clerk passes the recommendation on, and looks closely at a few.
3. The head of claims signs the letter with the decision.
4. After a refusal, a customer can ask a manager to look again.
```

Which two changes must the insurer make before the first claim? *Choose two.*

- **A.** In step 3, the letter tells the customer that AI was used
- **B.** In step 2, a claims expert reviews each one, and can overrule it
- **C.** In step 1, Claude gives its reasons with each recommendation
- **D.** In step 4, a manager looks at every refusal without being asked

**59.** Claude's summary of a lease says that the notice period is 60 days, under clause 14. The office manager opens clause 14, and it says exactly this. The notice letter goes out today. Which check is still worth the time? *Choose one.*

- **A.** Whether other leases in the same street say 60 days
- **B.** Whether a later change to the lease replaces clause 14
- **C.** Whether the rest of the summary has the right clauses
- **D.** Whether a second AI also gives 60 days for this lease

**60.** A furniture shop tested three models on 100 real complaints. The small one sorted 99 of them correctly, so the shop uses it every day. Which two changes are a reason to run the test again? *Choose two.*

- **A.** Another person now reads the sorted complaints
- **B.** The number of complaints a day has doubled
- **C.** Customers now send most complaints as photos
- **D.** The vendor replaces the model with a new version

**61.** A foundation lets Claude read grant applications, with the strongest model at the highest effort. This setting got all 30 test cases right. But the plan's limit is used up every Wednesday. What should the foundation do first? *Choose one.*

- **A.** Buy a larger plan, as this is the only setting that has passed
- **B.** Change to the small model now, and look out for complaints
- **C.** Shorten the brief, and leave the model and the effort as they are
- **D.** Run the 30 cases with less effort, and keep it if all are right

**62.** Claude drafts a hotel's answers to guests' reviews. By the plan, the shift leader reads each one before it is posted. The leaders are at the reception desk until their shift ends. The log shows 60 answers approved in the last minute of each evening. No mistake has been found so far. What should the hotel change first? *Choose one.*

- **A.** Let a second AI read the answers beforehand
- **B.** Drop the reading, as no mistake has come up
- **C.** Remind the shift leaders why the reading matters
- **D.** Give a named person set time for the reading

#### Case 8: Glasses made twice

> Byeolbit is a chain of 11 opticians' shops around Daejeon, South Korea. Last year it sold 6,200 pairs of glasses, and made 434 of them again, because the customer couldn't see well with them. Ji-ho, the quality manager, wants to know why. One idea is that a few customers have had several pairs made again.
>
> The shops' system has a line for each of the 434 pairs: customer number, date of birth, shop, type of lens, and a reason picked from a short list. The number leads to the customer's name. The company has a Claude workspace.
>
> Each shop has one optometrist, who tests eyes. After each test, they write the date of the customer's next test in the system.
>
> **Constraints**
>
> 1. Data about customers' eyes may go into the workspace only if nothing in it leads to a person.
> 2. The chain promises on every receipt: "We tell you whenever AI has helped us to write to you."
> 3. Staff may read the lens maker's handbook on the maker's website. Its licence forbids any copy.

**63.** Claude will test Ji-ho's idea on the 434 lines. What should happen to the customer number and the date of birth first? *Choose one.*

- **A.** Both columns come out, and all the others stay
- **B.** The date of birth comes out, and the number stays
- **C.** The number comes out, and the date of birth stays
- **D.** One random code per customer replaces both, with no key

**64.** Customers write to ask when their next eye test is due. Staff would give Claude the question and the date, without a name, and it would draft the answer. Which rule fits this use? *Choose one.*

- **A.** A shop assistant checks the date, and sends the answer
- **B.** Claude sends the answer, and a manager reads some
- **C.** The optometrist reads and approves each answer first
- **D.** A person writes them all, as eyes are a health matter

**65.** A customer asks how to clean new glasses. Claude drafts an answer, and an assistant changes nearly every sentence before they send it. Should the answer mention AI? *Choose one.*

- **A.** Only if the customer asks who wrote it
- **B.** No, as the words are now the assistant's own
- **C.** Only if the text gives advice about health
- **D.** Yes, as Claude helped with the first draft

**66.** Shop staff ask Claude about lens types, and it often guesses. The facts are in the maker's handbook. Which two steps should Ji-ho take? *Choose two.*

- **A.** Upload a summary that Claude makes of each chapter
- **B.** Upload the chapters that staff ask about most
- **C.** Have Claude point staff to the maker's website
- **D.** Ask the maker for the right to load the text

#### Single questions

**67.** A trade association asked its members about their plans. Claude's draft report says: "75 percent of our members plan to hire staff."

```text
Members asked: 640
Members who answered: 212
Plan to hire: 159
Don't plan to hire: 53
```

What should the reviewer say about the sentence? *Choose one.*

- **A.** It is right as it stands, because 159 of 212 is 75 percent.
- **B.** A share from 212 answers is too weak to be in a report.
- **C.** It speaks for all the members, but only a third of them answered.
- **D.** The share is wrong. With 640 members asked, it must be 25 percent.

**68.** At an insurance broker, Claude marks unusual claims, and a manager reads the file behind each one. That takes two hours a day. The insurer's contract asks for a person's approval of every unusual claim. What saves time and keeps to the contract? *Choose one.*

- **A.** Claude groups them by rule, with the proof beside each
- **B.** Claude approves small ones, and lists them every Friday
- **C.** Claude approves those that are like earlier approved ones
- **D.** Claude writes a summary, and the manager approves that

**69.** A theatre wants Claude to draft short lives of its living actors for a printed programme. An editor would check them. The theatre writes down why this use needs a review. Which reason is the most useful? *Choose one.*

- **A.** "Texts that the public reads always carry some kind of risk."
- **B.** "AI is known to invent facts, so its texts need a human eye."
- **C.** "A wrong claim about a person can't be taken back once printed."
- **D.** "The editor has long experience, and will notice any mistake."

**70.** This morning, the owner of a price list replaced the old file in the shared folder. Project A holds an upload of the list. Project B gets the file from the folder by a connector, each time it needs it. What is left to do? *Choose one.*

- **A.** Replace the upload in A, as B needs no attention now
- **B.** Upload the new list in both, so that they are the same
- **C.** Replace the upload in A, and test which list B names
- **D.** Upload it in A beside the old one, and test which it uses
