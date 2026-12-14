---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/"
---

# Shaping the Build: Product Sense and Delivery Practice

Decide what to build before building it: discover, specify, test the riskiest assumption, cost it and hand it over

Participants practise the engineer's part in deciding what to build. In a role-played engagement with a fictional regional water utility that asks for an AI assistant for leak reports, they interview call-centre and field staff about what happened last week, map the workflow and its exceptions, choose and reject use cases, write the specification as the main deliverable with acceptance criteria as evaluation cases, test the riskiest assumption with a thin prototype built with a coding agent, cost the value case, brief the utility's leadership and hand over a system the utility's own team can run.

- **Audience:** Practitioners. Engineers who have completed the level 200 set or can show equivalent work: a deployed model or language model application they built and can explain.
- **Prerequisites:** AE-203 Building Applications on Language Models; AE-204 Software Engineering with Coding Agents; Has built and demonstrated a working language model application; Writes a short technical document for a non-technical reader
- **Case study:** Salsabil Water Utility: Salsabil Water Utility is a fictional regional water utility whose director asks for Balagh, an AI chatbot for leak reports. Participants work the engagement as its AI engineer on a request memo, two staff with scripted histories of last week, 1,200 synthetic leak reports in Arabic and English, a workflow with exceptions, three candidate use cases, a specification with evaluation cases, a thin prototype, a value case with ranges and a hand-over pack. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Analyse a requested AI use case through interviews about past behaviour and a workflow map, and restate the problem where the evidence differs from the request, given the utility's request memo and two role-played staff interviews
- LO2 (Applied): Draft a specification with users, non-goals, constraints, data classification and acceptance criteria written as evaluation cases, given the chosen use case
- LO3 (Applied): Test the riskiest assumption with a thin prototype and role-played user sessions, given a coding agent, a free model and the evaluation cases
- LO4 (Performance): Build a value case with cost per successful task, ranges for uncertain inputs and a break-even point, and decide whether to proceed, given the utility's report volumes, staff costs and model prices
- LO5 (Performance): Deliver a recommendation and a hand-over package to non-technical leadership and the receiving team, given a ten-minute slot before a role-played leadership panel

## Day 1: Discover

From a request to a problem worth solving, on evidence

#### [day1#title] Discover

*SDAIA Academy · Shaping the Build: Product Sense and Delivery Practice*

Day 1: From a request to a problem worth solving, on evidence

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-311

#### [day1#three-days-one-engagement] Three days, one engagement, and a recommendation to a panel

*The course at a glance*

- **Day 1 · Discover.** A request memo, two interviews about last week, a workflow with its exceptions, one use case chosen and one rejected.
- **Day 2 · Specify and test.** The specification, acceptance criteria as evaluation cases, data classification, a thin prototype of the riskiest assumption.
- **Day 3 · Decide and hand over.** Decision records, a value case with ranges, one page for the director, a runbook with owners and exit criteria.

> **Day 4 · Capstone.** A specification, a prototype, a value model and a hand-over pack, recommended in ten minutes to a panel playing the director, the finance lead and the data owner.

#### [day1#how-we-work] Evidence before opinion, documents before code

*How this course works*

- **You play the engineer.** The AI engineer, sent to a utility that already knows what it wants.
- **Every lab leaves a document.** An assumption list, notes, a map, a specification, cases, a value model, a runbook. They are the deliverables.
- **Each lab starts fresh.** Every lab loads a supplied file. Nobody is stuck because an earlier lab was not finished.

> **AI policy.** Day 1 is AI-off. Day 2: an assistant may question your specification, not write it; a coding agent builds the prototype and you defend it. Day 3: an assistant may review; you own every number.

#### [day1#salsabil-water-utility] Salsabil Water Utility wants Balagh, an AI assistant for leak reports

*One case study for the whole course*

A fictional regional utility in three cities. Its director asks for **Balagh** (بلاغ), a chatbot. You are sent to build it.

- **A request memo.** Twelve sentences from the director. It reads like a requirement.
- **People with a last week.** A call-centre agent and a field supervisor, each with a scripted history you can ask about.
- **1,200 leak reports.** Four weeks, four channels, Arabic in dialect and standard form, English and mixed text.

#### [day1#setup-check] Open the labs and run the setup check

*Lab environment*

1. Open `00_setup_check.ipynb` from the course page in Colab, or locally with the commands beside this list.
2. The labs use the **Python standard library** only: nothing to install beyond the notebook.
3. A model key is **optional**. Two labs on Day 2 call a free hosted model and fall back to a scripted stand-in without one.

```bash
# file: terminal (local option)
git clone https://github.com/SDAIAAcademy/ae-311
cd ae-311/labs
uv sync
uv run jupyter lab
```

#### [day1#agenda] Discover

*Today*

- **Session 1 · The engineer's job before code**: A request is a solution in disguise: separate what is asked, what is claimed and what is assumed
- **Session 2 · Interviews about past behaviour**: People describe wishes politely and the past accurately: ask about last week
- **Session 3 · Workflows and their exceptions**: The happy path hides the cost: map the steps, the hand-offs and the exceptions, with counts
- **Session 4 · Choosing the problem**: Score candidates on evidence, reject one in writing and state the problem in a paragraph

### Session 1: The engineer's job before code

#### [day1#s1] The engineer's job before code

*Session 1*

- Separate the request, the claims and the assumptions in a memo
- Name the four risks of a product idea
- Choose which assumption to test first and who can test it

#### [day1#request-is-a-solution] A request arrives as a solution; your job starts at the problem behind it

*What arrives on your desk*

- **What the memo says.** "We want an AI chatbot that answers customers who report a leak, decides how severe the leak is and opens the work order by itself."
- **What you do not know yet.** What goes wrong today, for whom, how often, what it costs, and whether a chatbot touches any of it.

> **What goes wrong.** You build exactly what was asked, on time, and it changes nothing, because the problem was somewhere else.

#### [day1#four-ways-to-fail] A build can fail in four ways, and only one of them is technical

*Four questions before any code*

- **Value.** Does it remove a cost somebody really pays?
- **Use.** Will the people in the workflow use it, in the minute they have?
- **Feasibility.** Can it be built with the data, the model and the systems that exist?
- **Viability.** May the organisation run it: the law, the budget, the team that owns it?

> **The engineer's part.** You are the one who can answer the third honestly, and who notices when nobody has asked the other three.

#### [day1#late-discovery-costs] The same fact costs an afternoon now and a quarter later

*Why before code*

1. **Today** An interview and a count of reports: hours
2. **After the specification** A paragraph to rewrite: a day
3. **After the build** A system to rework: weeks
4. **After launch** A promise to customers to take back: months, and trust

> **Takeaway.** Discovery is the cheapest engineering you will do on this project. It is still engineering: it ends in a tested claim.

#### [day1#ask-claim-solution] Every sentence of a request is an ask, a claim or a solution

*Reading a request*

| Kind | What it is | In the memo | What you do with it |
| --- | --- | --- | --- |
| **Ask** | What the sender wants from you | S12 "Please send a plan and a price" | Answer it, later |
| **Claim** | A belief about the world | S5 "Every report is a leak that needs a crew" | Find the assumption and test it |
| **Solution** | A design already chosen | S4 "decide how severe the leak is and open the work order by itself" | Ask which problem it solves |

> **A sign.** "So", "because" and "will" join a claim to a conclusion. The claim before the comma is where the assumption hides.

#### [day1#assumption-test-source] An assumption is useful once it has a test and somebody who can settle it

*From a claim to something you can do this week*

1. **Assumption** The wait for a repair is caused in the call centre
2. **Test, about the past** Where did last month's tickets spend their hours?
3. **Who can tell us** The field supervisor, and the reports

- The test asks about something that **already happened**, not about what people expect
- The source is **one** named person or dataset, and rarely the author of the request

#### [day1#rank-by-risk] Test first the assumption that would sink the most and is known the least

*Which one first*

- **High damage, little evidence.** "The wait is caused in the call centre." If false, the project aims at the wrong place. Nobody has measured it.
- **Shaky, but one count away.** "Customers prefer chat." Uncertain, and settled this afternoon by counting reports by channel. Do it; it is not the riskiest.

> **What goes wrong.** Teams test what is easy to test. The riskiest assumption is usually the one that needs a conversation with somebody who was not invited.

#### [day1#engineer-not-order-taker] The engineer is neither an order-taker nor the one who decides

*Your role in the room*

- **You bring.** What a model can and cannot do, what the data really holds, what a system costs to run.
- **You find out.** What happened last week, where the work waits, who pays for an error.
- **They decide.** What to build and whether to proceed. Your recommendation makes that decision an informed one.

#### [day1#check-first-assumption] Which sentence does the engineer test first?

*Checkpoint*

**Question:** The engineer has one day at Salsabil before she must answer the memo. Which sentence holds the assumption to test first?

- A. S3: customers prefer chat to phone calls
- B. S11: launch before the summer peak
- C. S1: customers wait because the call centre is overwhelmed
- D. S12: please send a plan and a price

#### [day1#lab-1-1] Hidden assumptions in the request memo

Lab 1.1 · 25 min

Read the utility's request memo and list the assumptions it hides: for each, the sentence it comes from, a test and the person or data that can settle it. AI-off.

[D1_1_request_memo.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_1_request_memo.ipynb)

- [ ] Read the memo: request, claims, assumptions (5 min)
- [ ] List at least six hidden assumptions (8 min)
- [ ] A test and a source for each (6 min)
- [ ] Rank the three riskiest (4 min)
- [ ] Save the assumption list (2 min)
- [ ] ✱ Stretch: Write the two questions you would send back to the director today

### Session 2: Interviews about past behaviour

#### [day1#s2] Interviews about past behaviour

*Session 2*

- Ask about a specific past event instead of a wish
- Recognise a leading question and a pitch
- Record facts, numbers and quotes that contradict the request

#### [day1#wishes-and-last-week] Ask about a wish and you get politeness; ask about last week and you get facts

*Two questions, one person*

**You:** Would you like a chatbot for leak reports?

**The agent (weak example):** A chatbot? Sure, that would be nice. I suppose customers would like it.

**You:** What happened on Tuesday with the burst?

**The agent (good example):** The burst in Al-Rawdah. We took 31 reports for that one leak and every one became its own ticket. I can search by account number, not by street.

#### [day1#three-interview-rules] Three rules make an interview produce evidence

*The rules*

- **Their work, not your idea.** Do not describe Balagh. The moment you pitch, they start being helpful to you.
- **A specific time in the past.** "Last Tuesday", "the last report where". Not "usually", not "would".
- **Talk less.** Ask, then wait. The useful sentence often comes after a silence.

> **Compliments, ideas and "I would" are not data.** A date, a count, a screen you were shown and a workaround they built are.

#### [day1#rewrite-the-question] Every question about a wish has a twin about the past

*The same curiosity, asked properly*

| Asks for a wish or an opinion | Asks what happened |
| --- | --- |
| Would a duplicate detector help you? | Tell me about the last time two tickets were the same leak. |
| Do you think severity is set correctly? | Last week, how did you choose the severity? |
| How do you usually handle voice notes? | What did you do with the voice notes last week? |
| Don't you lose time on bad addresses? | When did a crew last fail to find the address? |

> **What goes wrong.** "Usually" invites a tidy summary of how the work is supposed to go. The exceptions you came for are in one real day.

#### [day1#follow-the-number] Ask how many, ask to see it, and ask what they do instead

*Going one step further*

- **How many, how long:** "we get duplicates" becomes "31 reports for one leak"
- **Show me:** the two screens, the free-text box, the paper form. A workaround on a screen is a requirement nobody wrote
- **What did you do about it:** the supervisor's 90 minutes of call-backs every morning is the current solution, and your competition
- **Who else:** each answer names the next person to interview

> **A number from an interview is a lead, not a result.** You check it against the reports in the next lab.

#### [day1#notes-are-facts] Notes hold what was said and done, kept apart from what you think it means

*What you write down*

- **In the notes.** "M3 · A burst main marked medium waited 6.5 hours; a dripping meter marked high got a crew in 1.5." Who said it, the number, the day.
- **Not in the notes.** "Severity is broken, they need AI triage." That is a conclusion. It goes in a separate line, tied to the fact.

> **Then set each fact against the request.** Where what people did contradicts what the memo assumes, you have a finding.

#### [day1#two-sides-of-a-handoff] Interview both sides of a hand-off: each sees what the other cannot

*Whom to interview*

- **Call-centre agent.** Sees the caller, the form and the end of her shift. "The calls are not the hard part."
- **Field supervisor.** Sees the tickets the next morning and the crews' day. "84 of 243 trips last week fixed nothing."

> **The person who wrote the request sees neither.** The director reads monthly totals. Interview her too, about what made her write the memo now.

#### [day1#scripted-interviewee] The interviewee is a script: the same question always earns the same answer

*How lab 1.2 works*

```python
# file: D1_2_interviews.ipynb
U.ask("supervisor", "Would you trust an assistant to set the severity?")
# [future]  "It could help, I suppose."

U.ask("supervisor", "Has a system ever closed a ticket by itself?")
# [past · M6]  "Two years ago the work-order system was set to close
#  tickets with no update after ten days. It closed a slow leak under
#  a road, and the road sank. ..."
```

- At most **ten questions** per person; nine facts each are there to find
- Name the thing you ask about: a day, a call, a trip, a field, a voice note

#### [day1#check-which-question] Which question earns a fact?

*Checkpoint*

**Question:** The engineer wants to know whether crews are sent to leaks that are not the utility's to repair. Which question to the field supervisor is best?

- A. Walk me through the last trip where the crew found nothing to repair.
- B. Would it help if tickets said which side of the meter the leak is on?
- C. Don't your crews waste a lot of trips on leaks inside houses?
- D. How do your crews usually deal with leaks on the owner's side?

#### [day1#lab-1-2] Two interviews about last week

Lab 1.2 · 25 min

Interview a role-played call-centre agent and field supervisor about last week's reports, keep notes of facts and numbers, and name where they contradict the memo. AI-off.

[D1_2_interviews.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_2_interviews.ipynb)

- [ ] Plan the questions for both people (4 min)
- [ ] Interview the call-centre agent (7 min)
- [ ] Interview the field supervisor (7 min)
- [ ] Notes: facts, and three contradictions with the memo (5 min)
- [ ] Save the interview notes (2 min)
- [ ] ✱ Stretch: Ask each of them one question about a wish and compare what you learn

### Session 3: Workflows and their exceptions

#### [day1#s3] Workflows and their exceptions

*Session 3*

- Map a workflow as steps, actors, systems and hand-offs
- Measure how often each exception happens
- Mark where AI could help or harm, and who is harmed

#### [day1#happy-path] The happy path has five steps and describes two crew trips in three

*The story everybody tells*

1. **Report** A customer reports a leak
2. **Ticket** An agent opens a ticket
3. **Dispatch** The supervisor sends a crew
4. **Repair** The crew repairs the leak
5. **Close** The ticket is closed

> **In four weeks:** 861 crew trips, of which 272 (31.6%) fixed nothing. None of those trips is on this picture.

#### [day1#map-elements] A map is steps, actors, systems and the places where work changes hands

*What goes on a workflow map*

| Step | Actor | Action | System | Hands over to |
| --- | --- | --- | --- | --- |
| W3 | agent | opens a ticket: category, severity, free-text location | work-order system | supervisor |
| W4 | agent | types up voice notes at the end of the shift | work-order system | supervisor |
| W5 | supervisor | calls customers back, drops duplicates and non-leaks | work-order system |  |
| W6 | supervisor | sends crews by severity, then by age | work-order system | crew |

> **Write what people do, not what the procedure says.** W5 is in no procedure. It is where bad tickets are caught before a crew leaves.

#### [day1#handoffs-are-waits] Work waits at hand-offs, and some reports wait much longer than others

*Where the time goes*

| Item | Value |
| --- | --- |
| Voice notes | 21.4 h |
| All other reports | 12.4 h |

- Median hours from report to a crew being sent
- Voice notes are typed up at the end of the shift, then wait for the morning
- **78%** of voice notes are in dialect

> **The call itself takes two to seven minutes.** The hours are between the steps, not inside them.

#### [day1#exceptions-with-counts] An exception without a count is an anecdote; with a count it is a design input

*Off the happy path*

| Item | Value |
| --- | --- |
| Landmark or no location | 63.2% |
| Repeats an open leak | 26.3% |
| No location at all | 12.2% |
| Not a leak | 9.2% |
| Owner's side of the meter | 8.8% |

Share of 1,200 reports in four weeks. A report can be in more than one row.

#### [day1#invisible-control] Find the unofficial step that keeps the workflow from failing

*What no system records*

**90 min** of call-backs by the field supervisor, every morning

- He calls customers to ask what they see
- Last week it stopped **123** trips before they left
- It is in no procedure and no system
- At night nobody does it

> **What goes wrong.** A new system routes around a step nobody documented, and removes the only control that worked.

#### [day1#help-or-harm] At every step ask what a right output saves and what a wrong one costs

*Marking the map*

- **Could help.** W3: show the agent an open ticket for the same leak. A wrong suggestion costs a glance; the agent is there and decides.
- **Could harm.** W6: send crews with no person involved. A wrong decision is a severe leak that waits, and nobody is placed to notice.

- If it is **right**: what is saved, and for whom?
- If it is **wrong**: who pays, would anybody notice, and can it be undone?

#### [day1#who-is-harmed] A wrong triage does not fall evenly: name who it falls on

*Responsible use starts in discovery*

**63.4%** of truly severe leaks are not marked high today

- They wait a median of **15.2 hours** for a crew, against **4.8** when marked high
- An assistant will read dialect and typed-up voice notes worst
- Those households already wait longest, so one more late crew looks normal

> **Write it on the map.** "Harmed: households that report in dialect or by voice note, mostly older people in the southern districts."

#### [day1#check-where-harm] Where does a wrong proposal harm most?

*Checkpoint*

**Question:** Suppose Balagh proposes a severity for every report. On which reports would a wrong proposal do the most harm and be noticed last?

- A. App-form reports in standard Arabic with a short address
- B. Phone reports, while the agent is still talking to the caller
- C. Reports that turn out not to be leaks at all
- D. Typed-up voice notes in dialect that arrive during the night

#### [day1#lab-1-3] The leak-report workflow and its exceptions

Lab 1.3 · 25 min

Map the leak-report workflow with hand-offs and exceptions, measure five exceptions in the reports and mark where AI could help or harm, naming who is harmed by a wrong triage. AI-off.

[D1_3_workflow_map.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_3_workflow_map.ipynb)

- [ ] Read the observation notes (4 min)
- [ ] List the steps, actors and hand-offs (7 min)
- [ ] Measure five exceptions in the reports (6 min)
- [ ] Mark help and harm, and who is harmed (6 min)
- [ ] Save the map (2 min)
- [ ] ✱ Stretch: Draw the map in a diagram tool and add the night shift

### Session 4: Choosing the problem

#### [day1#s4] Choosing the problem

*Session 4*

- Score use cases on value, feasibility, data and risk
- Reject a use case in writing, with evidence
- State the problem in one paragraph that differs from the request where the evidence does

#### [day1#three-candidates] The evidence suggests three candidates, and the request is only one of them

*What could be built*

- **C1 · Customer chatbot.** Answers customers in chat, decides the severity, opens the work order by itself. The request.
- **C2 · Triage assist.** Proposes location, category, severity and a matching open ticket. The agent confirms; doubtful reports go to the supervisor.
- **C3 · Voice-note transcription.** Transcribes voice notes as they arrive, so that they stop waiting for the end of the shift.

> **Keep the request on the list.** It is scored like the others, on the same evidence.

#### [day1#four-criteria] Score each candidate on value, feasibility, data and risk

*How to compare*

| Criterion | The question | Evidence to use |
| --- | --- | --- |
| **Value** | How much of the measured cost does it remove? | Reports it touches; wasted trips it can see |
| **Feasibility** | Can it be built and run with what exists? | Systems, interfaces, the team that would own it |
| **Data** | Is there data to build and test it, and may it be used? | Labels you can trust; classification |
| **Risk** | If it is wrong, who pays, and does a person catch it? | The harm marks on the map |

> **What goes wrong.** Scores written before the evidence, then defended. Write the evidence in the row first, the number last.

#### [day1#reach-by-candidate] The chatbot would touch under a third of the reports

*Value starts with reach*

| Item | Value |
| --- | --- |
| C2 · Triage assist | 100% |
| C1 · Customer chatbot | 30.6% |
| C3 · Voice notes | 10.6% |

- **58.8%** of reports arrive by phone; a chat assistant never sees them
- C2 works after the agent has typed or pasted the report, whatever the channel

#### [day1#labels-you-can-trust] Two tickets in three say "medium": the severity field is not a label

*The data criterion*

**67%** of tickets are marked medium, whatever the leak

- "If I pick high the system pages the supervisor and I have to justify it."
- A system built or tested on this field learns to say medium
- Any candidate that proposes a severity needs **new labels**, made by people who know

> **Ask of every dataset:** who filled this field, and what happened to them when they chose each value?

#### [day1#reject-in-writing] A rejection is a paragraph the sponsor can check

*Saying no*

1. **The candidate,** named as the sponsor named it
2. **The evidence,** with its numbers: reach, the cost it leaves untouched, the risk
3. **What would bring it back:** a measurable condition, not "later"

> **For example.** "It can return when triage is reliable and a person confirms every severity."

#### [day1#problem-statement] The problem statement names who, what it costs, why, and how it differs from the request

*The output of Day 1*

- **Who** has the problem
- **The cost,** as a number from the data
- **The cause,** at a step of the map
- **The difference** from what was asked
- **No solution** in it

- **Opening of the reference.** "In four weeks Salsabil's crews made 861 trips for leak reports and 272 of them (31.6%) fixed nothing. The cause is at triage, not in the length of calls ..."

> **What goes wrong.** "Agents need an AI assistant" is a solution wearing the title of a problem.

#### [day1#check-which-rejected] Which candidate is rejected today?

*Checkpoint*

**Question:** On today's evidence, which candidate does the engineer reject in writing?

- A. Triage assist, because nobody at Salsabil asked for it
- B. The customer chatbot, which reaches a third of reports and decides severity alone
- C. Voice-note transcription, because it touches a tenth of reports
- D. None of them: build all three and compare the results

#### [day1#lab-1-4] Three candidates, one rejected

Lab 1.4 · 25 min

Score three candidate use cases on value, feasibility, data and risk, write why one is rejected, and write the one-paragraph problem statement. AI-off.

[D1_4_use_cases.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_4_use_cases.ipynb)

- [ ] Read the three candidates and the evidence (4 min)
- [ ] Score each on four criteria (8 min)
- [ ] Reject one in writing (5 min)
- [ ] Write the problem statement (6 min)
- [ ] Save the selection record (2 min)
- [ ] ✱ Stretch: Write the sentence that would make you reopen the rejected candidate

#### [day1#day-1-recap] From a request to a problem, on evidence

*Day 1 recap*

- **Ask about the past.** Wishes are polite. Last week has dates, counts and workarounds.
- **Count the exceptions.** The cost was off the happy path: 272 trips that fixed nothing.
- **Say what the problem is.** One paragraph, with numbers, that differs from the request where the evidence does.

#### [day1#tomorrow-specify] Specify and test: the document another engineer can build from

*Tomorrow · Day 2*

You write the specification for triage assist, turn its acceptance criteria into Arabic and English cases, classify the data it touches, and test the riskiest assumption with a thin prototype built by a coding agent.

## Day 2: Specify and test

A specification another engineer can build from, and one test of what could sink it

#### [day2#title] Specify and test

*SDAIA Academy · Shaping the Build: Product Sense and Delivery Practice*

Day 2: A specification another engineer can build from, and one test of what could sink it

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-311

#### [day2#agenda] Specify and test

*Today*

- **Session 1 · Specification as the deliverable**: The specification is what you deliver: problem, users, non-goals and constraints a builder can test
- **Session 2 · Acceptance criteria as evaluation cases**: A criterion you cannot run is a wish: write each one as cases with an expected result
- **Session 3 · Data, permissions and classification**: Classify every data item, decide what may leave the utility, and mask before anything does
- **Session 4 · Prototype the riskiest assumption**: Build only what answers the question that could stop the project, and say what you found

#### [day2#review-day-1] What did the answer tell you?

*Review of Day 1*

**Question:** The engineer asks a dispatcher: "Would a dashboard of open tickets by street help you?" He answers: "Yes, that would be great." What has she learnt?

- A. That the dashboard is the first thing to build
- B. Nothing she can build on: she should ask about the last time he needed to see tickets by street
- C. That dispatchers need tickets grouped by street every day
- D. That he does not really want it and is being polite

### Session 1: Specification as the deliverable

#### [day2#s1] Specification as the deliverable

*Session 1*

- State the problem and the users of a use case
- Write non-goals that remove work and risk
- Write constraints that can be measured

#### [day2#spec-is-the-deliverable] When code is cheap to produce, the specification is the deliverable

*What you hand over*

- A coding agent writes the prototype in minutes. It cannot know **what** to build or **what not** to build
- The specification is what a director signs, a builder builds, a tester tests and a new owner inherits
- If the code is lost, the specification rebuilds it. The reverse is not true

- **The test of a specification.** Could another engineer build from it without phoning you? Could two engineers read any line of it differently?

#### [day2#seven-sections] Each section of the specification answers one question

*The shape of the document*

| Section | The question it answers | Lab |
| --- | --- | --- |
| 1 · Problem | What goes wrong, for whom, at what cost? | 2.1 |
| 2 · Users | Who touches it, and who is touched by it? | 2.1 |
| 3 · Non-goals | What will it not do? | 2.1 |
| 4 · Constraints | Within which limits, measured how? | 2.1 |
| 5 · Data and classification | Which data, at which level, going where? | 2.3 |
| 6 · Acceptance criteria | How will we know it works? | 2.2 |
| 7 · Open questions | What do we not know, and who owns each answer? | 2.1 |

#### [day2#users-include-the-affected] The users section names people who will never see the screen

*Section 2*

| Who | Role | What they do with it, or what it does to them |
| --- | --- | --- |
| Call-centre agents | primary | See a proposal beside the ticket form; confirm or correct it |
| Field supervisor | secondary | Receives escalations at once; reads links and severities each morning |
| Households that report a leak | affected | Never see Balagh. An accepted wrong proposal decides how long they wait |
| Applications team | operates | Runs it, watches its quality, switches it off |

> **Each row produces requirements.** The affected row becomes evaluation cases; the last row becomes the hand-over.

#### [day2#non-goals-remove-risk] A non-goal says no before anybody has to ask

*Section 3*

- Does not reply to customers, in any channel
- Does not close, merge or reprioritise a ticket by itself
- Does not send or schedule a crew
- Does not transcribe audio
- Not in this version: photos, the network map, billing questions

- **Where they come from.** The use case rejected on Day 1 (the chatbot), the harm marks on the map (dispatch with no person), and everything a reasonable reader would assume is included.

> **What goes wrong.** An unwritten non-goal returns in week three as "a small addition".

#### [day2#constraints-have-limits] A constraint has a limit and a way to measure it

*Section 4*

| A wish | A constraint | Measured by |
| --- | --- | --- |
| Fast | A proposal within 5 seconds for 95% of reports | Timing the evaluation cases |
| Works in Arabic | No language below 70% of cases passed: standard Arabic, dialect, English, mixed | Pass rate per language |
| Human in the loop | 100% of proposals confirmed by an agent before a ticket is saved | The form cannot be saved without it |
| Reliable | With no proposal in 5 seconds, the form works as today | Switching the model off |

> **The limits are proposals.** Their owners (the supervisor, the data owner, the director) change the numbers. They cannot change a wish.

#### [day2#open-questions-have-owners] Write down what you do not know, with the person who owns the answer

*Section 7*

- **Data.** May masked report text be processed by a model hosted outside the Kingdom? **The data owner**
- **Integration.** Can the work-order system show a proposal beside the form without a vendor change request? **The applications team lead**
- **Labels.** Who labels severity for the cases, now that the ticket field cannot be trusted? **The field supervisor**

> **An honest gap is a strength.** A specification with no open questions has hidden them.

#### [day2#tutor-asks-not-writes] The tutor questions your draft; it does not write it

*AI-tutor*

Prompt for The tutor's instruction:

```text
You review a draft product specification.
Ask at most five short questions about what is missing or untestable.
Do not write, rewrite or complete any part of the specification.
```

- "What does the agent do when the model does not answer?"
- "May the assistant close a ticket or send a crew? Where does the specification say so?"

#### [day2#check-non-goal] Which line is a non-goal?

*Checkpoint*

**Question:** Four lines from a draft specification of Balagh. Which one belongs in the non-goals section?

- A. Balagh returns a proposal within 5 seconds for 95% of reports
- B. An agent confirms every proposal before the ticket is saved
- C. The field supervisor has not yet agreed to label the cases
- D. Balagh does not reply to customers, in any channel

#### [day2#lab-2-1] Problem, users, non-goals, constraints

Lab 2.1 · 25 min

Write the problem, users, non-goals and constraints for the chosen use case, triage assist. AI-tutor: the tutor questions the gaps and writes nothing.

[D2_1_specification.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_1_specification.ipynb)

- [ ] Read the problem statement and the template (3 min)
- [ ] Problem and users (7 min)
- [ ] Non-goals (5 min)
- [ ] Constraints with numbers (6 min)
- [ ] Answer the tutor's questions and save (4 min)
- [ ] ✱ Stretch: Add the open questions section, each with an owner

### Session 2: Acceptance criteria as evaluation cases

#### [day2#s2] Acceptance criteria as evaluation cases

*Session 2*

- Turn an acceptance criterion into cases with expected results
- Cover Arabic, English, mixed text and escalations
- Show that the case set fails a trivial baseline

#### [day2#criterion-is-a-test] An acceptance criterion nobody can run is a wish

*From words to something you can run*

1. **Wish** "It understands dialect"
2. **Criterion** AC3: proposes high for a burst, in dialect as in standard Arabic
3. **Case** This voice note, this expected record, this reason

> **The cases are the criterion.** When the director asks "does it work in dialect?", the answer is a pass rate on named cases, not an opinion.

#### [day2#anatomy-of-a-case] A case is an input, the expected record and the reason it exists

*One case*

```json
// file: eval_seed.jsonl · EC03
{"id": "EC03", "lang": "en", "channel": "phone",
 "text": "Water is leaking from the pipe on the pavement in front
          of our house by the petrol station in Al-Safa",
 "open_tickets": [{"id": "T-2231", "district": "Al-Safa",
                   "summary": "leak on the pavement by the petrol station"}],
 "expect": {"category": "service_pipe", "severity": "medium",
            "location": "landmark", "duplicate_of": "T-2231",
            "action": "suggest"},
 "criterion": "AC4",
 "why": "An open ticket in the same district with the same landmark"}
```

#### [day2#five-fields] Five fields with fixed values make every case gradable by comparison

*What Balagh returns*

| Field | Values |
| --- | --- |
| `category` | burst_main, service_pipe, meter_leak, customer_side, not_a_leak |
| `severity` | high, medium, low, none |
| `location` | address, landmark, ask |
| `duplicate_of` | the id of an open ticket, or null |
| `action` | suggest, escalate |

> **A design choice made for testing.** Free text would need a judge. Fixed values need an equals sign.

#### [day2#same-burst-four-ways] The same burst arrives in four forms, and the set needs all four

*Arabic and English cases*

| Form | The report |
| --- | --- |
| Standard Arabic | يوجد كسر في خط المياه الرئيسي والمياه تغمر الشارع |
| Dialect | الموية طالعة من الأرض بقوة والشارع غرقان |
| English | A water main has burst and the street is flooding |
| Mixed, Latin letters | fi maya ktheer tal3a mn el ard, el share3 gharqan |

> **What goes wrong.** Cases written by engineers are in standard Arabic and tidy English. About half of Salsabil's reports are in dialect.

#### [day2#escalation-cases] Some cases pass only if the system hands the report to a person

*When the right output is no proposal*

- **EC06 · must escalate.** فيه تسريب جنب عمود الكهرباء والموية واصلة للكيابل وفيه شرار Water reaching electrical cables, with sparks. Expected action: `escalate`.

- Danger: electricity, a sinking road, an injury
- A report that contradicts itself
- An answer from the model that cannot be read

> **Write these first.** They are the cases whose failure hurts somebody, and the ones a demonstration never shows.

#### [day2#baseline-must-fail] A case set that a keyword list passes tests nothing that matters

*Is the set any good?*

| Item | Value |
| --- | --- |
| English | 3 of 4 |
| Arabic | 2 of 6 |
| Mixed | 0 of 2 |

- A keyword baseline passes **5 of 12** reference cases
- It fails both escalations: it never escalates
- Keep the cases it passes: they guard the easy path

> **The check in the lab.** The baseline may pass at most 70% of your set.

#### [day2#who-labels-the-cases] The people who know leaks decide the expected record, and the set becomes an asset

*Whose judgement is in "expected"*

- **Written by.** The engineer, from real-looking reports, with the criterion each case tests.
- **Decided by.** The field supervisor: is this high? Is it the same leak? The ticket field cannot say.
- **Owned by.** The receiving team after hand-over. It is versioned, and it grows with every surprise.

#### [day2#check-which-case] Which case adds most to the test of AC4?

*Checkpoint*

**Question:** The set already has EC03, where the right open ticket must be linked. Which new case tests the duplicate criterion best?

- A. A report from a district with an open ticket for a different leak; expected link: none
- B. A report from a district with no open tickets; expected link: none
- C. EC03 again with the caller's name added to the text
- D. A report that repeats an open ticket's summary word for word

#### [day2#lab-2-2] Ten cases in Arabic and English

Lab 2.2 · 25 min

Turn the criteria into at least ten Arabic and English cases, including ones the system must escalate, and run them against a keyword baseline. AI-tutor.

[D2_2_evaluation_cases.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_2_evaluation_cases.ipynb)

- [ ] Read the criteria and the six seed cases (4 min)
- [ ] Write four cases or more (10 min)
- [ ] Check the form and the coverage (4 min)
- [ ] Run the keyword baseline on your set (5 min)
- [ ] Save the case set (2 min)
- [ ] ✱ Stretch: Write one case in which the right output is to link nothing

### Session 3: Data, permissions and classification

#### [day2#s3] Data, permissions and classification

*Session 3*

- Classify data items with the four national levels
- Record what may leave the utility for each flow
- Test a mask and state what it does not catch

#### [day2#nothing-sensitive] "The reports contain nothing sensitive" is a claim you can test by reading one

*Sentence S8 of the memo*

- **A synthetic report.** "This is Abu Fulan, water is flooding the street, account ACC-204418, short address RAWD4127, call me on 0551234567."

- A name, an account, an address and a mobile number in one sentence
- Add the voice recording and the photo of the street
- Behind the ticket: the customer record, the crew roster, the network map

> **The specification lists every data item the system touches,** not only the ones the design intends to use.

#### [day2#four-national-levels] Four levels, set by the impact of disclosure

*The national Data Classification Policy*

| Level | Impact of unauthorised disclosure | At Salsabil |
| --- | --- | --- |
| **Top Secret** | High | Nothing in this engagement |
| **Secret** | Medium | The pipe network map with valve positions |
| **Restricted** | Low | Report text, mobile numbers, accounts, open-ticket summaries |
| **Public** | None | District names, the category list, published counts |

> **Unclassified is not Public.** Data nobody has classified is handled as Restricted until somebody classifies it.

#### [day2#three-answers-per-item] For every item: its level, whether it is personal, and whether it may leave

*The data record*

| Item | Level | Personal | May leave |
| --- | --- | --- | --- |
| Report text as typed | Restricted | yes | masked |
| Voice note (audio) | Restricted | yes | no |
| Open-ticket summaries | Restricted | no | masked: three fields only |
| Pipe network map | Secret | no | no |
| District name | Public | no | yes |

> **"No" is a design input.** The task must be done without the recording, the photo and the map, and the specification says so.

#### [day2#three-flows] Record each flow, and send the model the least that does the task

*Where data goes*

1. **To the hosted model** Masked report text, district, three summary fields per open ticket
2. **To the work-order system** The confirmed record, where the ticket already lives
3. **To the log** Masked text, the proposal, the agent's correction

- The first flow leaves the utility. The third stays, and is the copy everybody forgets
- The law's condition for a transfer outside the Kingdom includes limiting it to the **minimum** personal data needed

#### [day2#guideline-for-government] The national guideline keeps Restricted data out of generative AI tools

*Generative AI in a government entity*

- **Data.** Employees do not enter data classified Restricted or higher; use is limited to Public data.
- **People.** Tell beneficiaries when content is generated, and offer a channel with a person.
- **Decisions.** Results are reviewed by a person; no critical decision about individuals is left to the tool.

> **What it means here.** In class the model sees synthetic reports only. For real reports, where the model runs is the data owner's decision, and an open question in the specification.

#### [day2#mask-is-code] Test the mask on reports, and write down what it misses

*"Masked" is a promise code must keep*

```python
# file: D2_3_data_classification.ipynb
def mask(text):
    text = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
    text = re.sub(r"(?:\+?966\s?|0)5\d(?:\s?\d){7}", "[MOBILE]", text)
    text = re.sub(r"\bACC-\d{6}\b", "[ACCOUNT]", text)
    return re.sub(r"\b[A-Z]{4}\d{4}\b", "[ADDRESS]", text)
```

- Twenty test reports: **0** numbers or addresses readable after the mask
- **4** reports still hold a person's name. A pattern cannot find names: a residual risk, written into the record

#### [day2#permissions-by-role] Each role sees what its task needs, and the specification says which

*Permissions*

| Role | Sees | Does not see |
| --- | --- | --- |
| Call-centre agent | The report, the proposal, open tickets in the district | Other customers' accounts |
| The hosted model | Masked text, district, ticket summaries | Names, numbers, audio, photos, the map |
| Applications team | The log: masked text, proposals, corrections | Unmasked reports |
| The engineer, after hand-over | Nothing | Everything |

#### [day2#check-what-leaves] What goes to the hosted model?

*Checkpoint*

**Question:** Suppose the data owner approves a pilot with a hosted model for masked text. What does Balagh send for each report?

- A. The full ticket, because the provider's terms say it will not train on it
- B. Nothing from the utility: only invented examples
- C. The masked report text, the district and three summary fields per open ticket
- D. The voice recording, since a transcript loses information

#### [day2#lab-2-3] Classify the data and record what leaves

Lab 2.3 · 25 min

Classify each data item the system touches, record what may leave the utility for three flows, and test a mask on twenty reports. AI-tutor.

[D2_3_data_classification.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_3_data_classification.ipynb)

- [ ] Read the fourteen data items (4 min)
- [ ] Classify each one (8 min)
- [ ] Record what leaves in three flows (6 min)
- [ ] Write and test the mask (5 min)
- [ ] Save the data record (2 min)
- [ ] ✱ Stretch: Say what the log of the prototype may keep, and for how long

### Session 4: Prototype the riskiest assumption

#### [day2#s4] Prototype the riskiest assumption

*Session 4*

- Name the riskiest assumption and the result that would refute it
- Brief a coding agent to build one thin path
- Report a go, change or stop finding from cases and a user session

#### [day2#riskiest-first] Build first whatever answers the question that could stop the project

*What to build first*

| The specification assumes | If false | Cheapest test |
| --- | --- | --- |
| A model reads severity from dialect and typed-up voice notes | Wrong proposals on the reports that wait longest | A thin prototype on a few such reports |
| The work-order system can show a proposal beside the form | Months of vendor work | A question to the applications team |
| Agents confirm a proposal in a few seconds | No time saved | A role-played session |
| The model returns a valid record | An escalation, by design | Already handled in code |

> **Not every assumption needs a build.** Prototype the one that only a build can test.

#### [day2#refuting-result-first] Write the result that would refute the assumption before you see any result

*Before you run anything*

- **Written before the run.** "Refuted if the dialect voice-note case gets the wrong severity, or the agent corrects 2 of the 3 proposals."
- **Decided after the run.** "Two out of three is promising for a first version." Every result looks acceptable once you have it.

> **A prototype is an experiment.** It has a question, a prediction and a result you report as it was.

#### [day2#thin-is-one-path] Thin means one path from a report to a record, and nothing else

*How thin*

1. **Report** text and open tickets
2. **Code** danger words, mask
3. **Model** one call
4. **Code** validate the answer
5. **Record** five fields

> **Left out on purpose:** a screen, a database, the link to the work-order system, logins, logging. Each answers no question today, and each is something you would be asked to keep.

#### [day2#brief-the-agent] The brief is a specification for the coding agent: read, build, leave out, stop

*AI-full*

Prompt for Coding agent:

```text
Read SPEC.md, sections 6 and 8, and cases_three.jsonl.
Build one file, mine/triage.py, with one function: triage(report, open_tickets, model) -> dict.
Out of scope: any screen, any database, any dependency outside the standard library.
Done when it returns a valid record for each of the three cases. Stop there. Do not tune the prompt to make them pass.
```

Read · Build · Leave out · Stop

#### [day2#code-for-never] What must never be missed is decided in code, before the model is called

*What the model does not decide*

```python
# file: prototype/triage.py
DANGER = ["كهرب", "شرار", "كيابل", "يهبط", "مصاب",
          "electric", "sparks", "cable", "sinking", "injured"]

def triage(report, open_tickets, model):
    text = report["text"]
    if any(word in text.lower() for word in DANGER):
        return _escalation("the report mentions danger")
    payload = {"id": report["id"], "report": mask(text), ...}
    reply = model([...])
    ...  # an answer that cannot be read also becomes an escalation
```

#### [day2#three-cases-result] Two of three cases pass, and the one that fails is the one the assumption was about

*The run*

| Case | The report | Result | Missed |
| --- | --- | --- | --- |
| P1 | Standard Arabic, app form, a short address | pass |  |
| P2 | Dialect voice note of a burst, a landmark | **FAIL** | category, severity: proposed medium |
| P3 | English, a leak that already has a ticket | pass |  |

> **Not "67% accuracy".** Three cases are not a rate. The finding is which case failed.

#### [day2#session-with-a-user] Watch what the user does with each proposal, not what she says about the idea

*A person in front of the proposals*

- P1: Confirmed the proposal in a few seconds, without checking the category.
- P2: Changed medium to high at once. "The street is flooded. That is never medium."
- P3: Accepted the link to T-3107 in about five seconds. "This is what I cannot see today."
- after: Asked what she should do when Balagh does not answer during a call.

> **Two findings no case would give you.** She trusts a proposal she does not check, and the specification must answer her last question.

#### [day2#go-change-stop] A prototype ends in one of three words, with its evidence

*What you report*

- **Go.** The assumption held. Test it wider before anyone calls it proven.
- **Change.** It held in part. Say what changes and what you test next.
- **Stop.** It failed in a way a change cannot repair. Stopping here is a result, and a cheap one.

> **Here: change.** Add dialect phrases for flooding to the instructions and the escalation rule, then run thirty dialect and voice-note cases labelled by the field supervisor.

#### [day2#check-first-prototype] Which assumption gets the prototype?

*Checkpoint*

**Question:** The engineer has one session to build something. Which assumption of the specification should the thin prototype test?

- A. The work-order system can show a proposal beside the form
- B. A model reads the severity of a burst from dialect and typed-up voice notes
- C. Agents will like working with Balagh
- D. The model returns its answer in a valid format

#### [day2#lab-2-4] A thin prototype on three cases

Lab 2.4 · 25 min

Build a thin prototype with a coding agent from the supplied specification, run it on three cases, role-play a short user session with a partner from a persona card and write a go, change or stop finding. AI-full.

[D2_4_thin_prototype.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_4_thin_prototype.ipynb)

- [ ] Name the riskiest assumption and its test (4 min)
- [ ] Brief the coding agent and build (9 min)
- [ ] Run the three cases (5 min)
- [ ] Role-play the user session with a partner (3 min)
- [ ] Write the finding and commit (4 min)
- [ ] ✱ Stretch: Run the six seed cases and report the pass rate by language

#### [day2#day-2-recap] A document to build from, and one honest experiment

*Day 2 recap*

- **The specification.** Problem, users including the affected, non-goals, constraints with limits, open questions with owners.
- **Cases and data.** Criteria as Arabic and English cases a baseline fails; every data item classified; a mask that is tested.
- **The finding.** Change: the dialect voice note of a burst was read as medium. Reported as it was.

#### [day2#tomorrow-decide] Decide, communicate and hand over

*Tomorrow · Day 3*

You sort design decisions by what they cost to reverse, cost the value case with ranges and a break-even point, write one page for the director, and draft the runbook, the owners and the exit criteria. The last lab ends with your choice of capstone engagement.

## Day 3: Decide, communicate and hand over

Decide with numbers and ranges, tell leaders plainly, and leave a system others can run

#### [day3#title] Decide, communicate and hand over

*SDAIA Academy · Shaping the Build: Product Sense and Delivery Practice*

Day 3: Decide with numbers and ranges, tell leaders plainly, and leave a system others can run

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-311

#### [day3#agenda] Decide, communicate and hand over

*Today*

- **Session 1 · Minimum viable decisions**: Decide late what is cheap to change, decide carefully what is not, and write down why
- **Session 2 · The value case**: Cost per successful task, benefit per task, ranges for what is uncertain and the volume at which it pays
- **Session 3 · Talking to leaders**: One page a director can act on: the answer first, what works, what does not, and the ask
- **Session 4 · Hand-over**: A system is handed over when its new owners can run it, check it and switch it off

#### [day3#review-day-2] What can she report?

*Review of Day 2*

**Question:** The engineer's prototype failed the dialect case. She rewrote the instructions four times while looking at the three cases. Now all three pass. What can she report?

- A. Go: the riskiest assumption held
- B. Balagh now reads dialect with full accuracy
- C. It passes three cases it was tuned on; a finding needs cases it has not seen
- D. Stop: a prototype that needed tuning has failed

### Session 1: Minimum viable decisions

#### [day3#s1] Minimum viable decisions

*Session 1*

- Tell a reversible decision from an irreversible one
- Name who decides each kind
- Write a decision record with options and a trigger to revisit

#### [day3#not-all-decisions-equal] Decisions differ in what it costs to be wrong, and deserve different care

*Deciding under uncertainty*

- **Cheap to change.** Which model the prototype calls. Decide in five minutes, write one line, change it next week if the cases say so.
- **Costly or impossible to change.** Sending unmasked reports to a service outside the Kingdom. Data that has left cannot be recalled.

> **What goes wrong, both ways.** A week of meetings about a setting; a shrug about a choice nobody can undo.

#### [day3#three-tests-of-reversibility] Three questions tell you which kind of decision you are facing

*Reversible or irreversible*

| Question | Reversible | Irreversible |
| --- | --- | --- |
| What does undoing it cost? | Hours or days of the team's work | Months, a contract, or it cannot be undone |
| Who is affected before you undo it? | Nobody outside the team | Customers, staff, another organisation |
| Would you find out that it was wrong? | Yes: a test fails | Late, or only when harm appears |

> **One "irreversible" answer is enough.** Technical ease does not make a decision reversible: a schema change is one line of code and four months of vendor work.

#### [day3#five-decisions-sorted] Two are yours to take today; three are not yours to take alone

*Balagh's five decisions*

| Decision | Kind | Cost of reversing | Who decides |
| --- | --- | --- | --- |
| Which hosted model the assistant calls | reversible | hours: one setting, rerun the cases | the engineer |
| The words that make a report escalate | reversible | hours: edit a list, rerun the cases | the field supervisor |
| Unmasked text to a model outside the Kingdom | irreversible | cannot be undone | the data owner |
| Closing duplicate tickets with no person | irreversible | a leak nobody is sent to | the director |
| Three new fields in the ticket record | irreversible | months and a vendor contract | the applications team lead |

#### [day3#buy-reversibility] Good early design turns irreversible choices into reversible ones

*Design for changing your mind*

- **One function for the model:** the provider becomes a setting, not an architecture
- **Lists and rules in files:** the escalation words are edited by the person who knows them
- **A proposal beside the form, not inside the ticket:** no vendor change until the pilot has earned it
- **A switch:** severity proposals can be turned off for one kind of report without turning Balagh off

> **The minimum viable decision** is the smallest commitment that lets you learn the next thing.

#### [day3#decide-at-the-right-time] Decide the irreversible late enough to know, and early enough to still have the choice

*When to decide*

1. **Now** What must we learn first, and how?
2. **The pilot** Eight weeks of measured results
3. **The decision** Taken by its owner, on the record

- Name the **decider** and the **evidence they will want** today, even when the decision is months away
- A decision postponed without an owner is taken by default, by whoever acts first

#### [day3#decision-record-anatomy] A decision record is half a page: why the system is the way it is

*Decision records*

1. **Context:** the facts that force the decision
2. **Options:** at least two, each with its cost and its risk
3. **Decision:** what we do, and who decided
4. **Consequences:** what gets harder, what reversing would cost
5. **Revisit when:** the measured event that reopens it

- **Revisit when.** "The mask test finds any readable number, or names remain in more than 5% of sampled reports for 2 weeks running, or an internal model passes 80% of the evaluation cases."

> **Kept as Markdown files in the repository,** numbered, never deleted: a replaced record points to its successor.

#### [day3#record-only-what-matters] Write a record for what a newcomer would otherwise undo by accident

*How many records*

- **Deserves a record.** "An agent confirms every proposal." In a year somebody will propose removing the click to save time. The record tells them what the click is for.
- **Does not.** The name of a function, the model used this week, the wording of an instruction. The repository's history already says it.

> **What goes wrong.** Forty records nobody reads. Three that matter are read.

#### [day3#check-which-record] Which decision gets a record today?

*Checkpoint*

**Question:** Four decisions are open on Balagh this morning. Which one deserves a written decision record with a named decider?

- A. Whether masked report text may go to a model hosted outside the Kingdom
- B. Which free hosted model the prototype calls this week
- C. How the instruction that asks for a severity is worded
- D. What the function in the prototype file is called

#### [day3#lab-3-1] Five decisions, one record

Lab 3.1 · 25 min

Sort five design decisions into reversible and irreversible, name who decides each, and write a decision record for one.

[D3_1_decisions.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb)

- [ ] Read the five decisions (3 min)
- [ ] Sort them and name who decides (7 min)
- [ ] Write the decision record (10 min)
- [ ] Check the record (3 min)
- [ ] Save the record (2 min)
- [ ] ✱ Stretch: Write the record of the decision you would refuse to take alone

### Session 2: The value case

#### [day3#s2] The value case

*Session 2*

- Compute the cost per successful task
- Give ranges and a break-even point instead of one number
- Decide whether to proceed, with the assumptions stated

#### [day3#what-finance-asks] "Is it worth it?" has an answer in four numbers, not in one

*The question from finance*

- **Cost per successful task.** What one useful result costs
- **Net value, with a range.** What a month returns, low to high
- **Break-even.** The volume at which it pays
- **What it depends on.** The two inputs that move the answer

> **A spreadsheet is enough.** One row per input, three columns: low, base, high. The lab does the same in a notebook.

#### [day3#cost-per-successful-task] Divide the month's cost by the tasks that succeeded, not by the reports processed

*The unit that matters*

**SAR 20.67** per successful task, base case

- Month's cost: 1,303 reports at SAR 0.303 each, plus SAR 19,000 fixed
- Successes: 72% of reports, 938 a month
- A proposal the agent has to correct costs the same and produces nothing

> **What goes wrong.** "Cost per request" flatters a system that is often wrong. Per report, Balagh costs SAR 14.88; per useful result, SAR 20.67.

#### [day3#where-the-cost-is] The model's price is the smallest cost on the page

*Reading the cost*

| Item | Value |
| --- | --- |
| Running the system (fixed) | SAR 14.58 |
| The agent's review | SAR 0.30 |
| The model's tokens | SAR 0.003 |

Cost per report in the base case. Fixed: SAR 19,000 a month over 1,303 reports. Prices are the case's own price sheet.

> **Ask what the fixed cost holds:** hosting, somebody on call, the weekly review, keeping the evaluation set alive. That is the system; the model is a part.

#### [day3#benefit-per-task] The benefit is wasted trips avoided and minutes saved, and only successes earn it

*The other side*

| Part | Per report, base case | From |
| --- | --- | --- |
| Wasted trips avoided | 0.227 wasted trips per report × 72% success × 45% addressable × SAR 280 | measured · uncertain · uncertain · uncertain |
| Agent minutes saved | 72% success × 1.0 minute × SAR 0.90 | uncertain · uncertain · measured |
| **Benefit per report** | **SAR 21.24** |  |

> **Label every input** as measured or uncertain. The uncertain ones are where the range comes from, and what a pilot is for.

#### [day3#ranges-not-points] One number hides what you do not know; three show it

*Ranges instead of point estimates*

| Case | Reports a month | Success rate | Monthly net |
| --- | --- | --- | --- |
| Low | 1,108 | 55% | SAR -23,587 |
| Base | 1,303 | 72% | SAR 8,283 |
| High | 1,694 | 85% | SAR 60,934 |

> **What goes wrong.** "It saves SAR 8,283 a month" becomes a promise. "Between a loss of 23,587 and a gain of 60,934, most likely near 8,000" is a forecast.

#### [day3#break-even-and-simulation] It breaks even at 907 reports a month, and is positive in 82% of simulated cases

*Two more readings of the same model*

- **Break-even volume:** 907 reports a month; Salsabil has 1,303
- **Payback** of the SAR 160,000 one-off cost: 19.3 months at the base case
- **Break-even success rate:** 50%; the base case assumes 72%

- **5,000 draws.** Each uncertain input drawn between its low and high. Monthly net positive in **82%** of draws; from SAR -5,072 (5th percentile) to SAR 19,674 (95th), median 6,589.

> **Break-even turns an argument into a check:** nobody can verify "it will be worth it"; anybody can count whether reports exceed 907 a month.

#### [day3#what-it-depends-on] Two inputs move the answer most, and the reviewers' time hardly moves it

*Sensitivity*

| Item | Value |
| --- | --- |
| Addressable share | 20,870 |
| Fixed monthly cost | 18,000 |
| Cost of a crew trip | 15,333 |
| Reports a month | 12,270 |
| Success rate | 11,532 |
| Minutes saved | 1,435 |
| Review seconds | 586 |

Change in monthly net (SAR) when one input moves from its low to its high value and the others stay at base.

#### [day3#proceed-pilot-stop] The value case ends in a decision with its assumptions and a stop line

*The decision*

- **Proceed.** Build and roll out. Not here: the low case loses money and payback is over a year.
- **Pilot.** Eight weeks that measure the two inputs the answer depends on. The reference decision.
- **Stop.** Not here: the base case is positive and most draws are too.

> **Stop if:** after 8 weeks agents accept fewer than 60% of proposals unchanged and right, or fewer than 35% of wasted trips had a cause Balagh flagged.

#### [day3#check-cost-per-task] What does one successful task cost?

*Checkpoint*

**Question:** An assistant handles 1,000 requests a month. 70% succeed. Each request costs SAR 0.30 in model and review time, and running the system costs SAR 13,700 a month. What is the cost per successful task?

- A. SAR 0.30
- B. SAR 14.00
- C. SAR 19.57
- D. SAR 20.00

#### [day3#lab-3-2] The value case with ranges

Lab 3.2 · 25 min

Cost the value case with cost per successful task, ranges and a break-even point, find the inputs the result depends on, and decide whether to proceed.

[D3_2_value_case.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb)

- [ ] Read the inputs: measured and uncertain (3 min)
- [ ] Cost per successful task (6 min)
- [ ] Monthly net and break-even (6 min)
- [ ] Low, base, high and the simulation (5 min)
- [ ] Decide, state assumptions, save (5 min)
- [ ] ✱ Stretch: Find the success rate at which the base case breaks even

### Session 3: Talking to leaders

#### [day3#s3] Talking to leaders

*Session 3*

- Lead with the recommendation and the ask
- Say plainly what the system cannot do
- Use only numbers a reader can trace

#### [day3#answer-first] You found it in one order; a leader needs it in the opposite one

*The order of the page*

- **The order you lived it.** The memo, the interviews, the map, the candidates, the specification, the prototype, the value case and, at the end, the recommendation.
- **The order she reads it.** The recommendation. The ask. What works. What does not. What happens next. The method only if she asks.

> **She may read two lines.** Those two lines must be enough to decide, or to know what to ask.

#### [day3#works-does-not-ask] An update says what works, what does not, and what you need

*The three parts*

- **What works.** Three points at most. Each one claim, one or two numbers, a source.
- **What does not.** The failed test and the uncertainty, in the same size of type as the successes.
- **The ask.** One decision: an amount, a duration, an owner, and the result at which you stop.

> **What goes wrong.** An update with no ask is a report. The reader thanks you and nothing happens.

#### [day3#the-ask] A good ask is a decision the reader can take today and knows how to end

*The ask*

Prompt for From the reference update:

```text
Approve SAR 60,000 and 8 weeks
for a pilot on one shift, owned by the applications team,
and agree now that we stop if agents accept fewer than 60% of proposals unchanged and right.
```

Amount and duration · Scope and owner · Stop line

> **The stop line is what makes yes easy.** The most she can lose and the day she will know are both on the page.

#### [day3#say-what-it-cannot-do] State the limits yourself, before somebody promises them away

*Saying what the system cannot do*

- "It read a burst described in dialect in a voice note as medium."
- "Balagh cannot decide alone. It does not reply to customers, close tickets or send crews."
- "It cannot run on real reports yet: where the model may run is the data owner's decision."
- "The value is uncertain: in the low case it loses SAR 23,587 a month."

> **A limit stated is a design.** A limit discovered by a customer is an incident.

#### [day3#plain-words] Write in the words of the reader's job, not of yours

*The reader's words*

| You would say | She needs to read |
| --- | --- |
| The model misclassified an out-of-distribution dialect sample | It read a burst described in dialect as a medium leak |
| 67% pass rate on the evaluation set | 2 of 3 test cases passed; the one that failed matters most |
| Human-in-the-loop with a confidence threshold | An agent confirms every proposal before a ticket is saved |
| P(net > 0) = 0.82 under triangular priors | Across the range of what we do not yet know, it pays in about four cases out of five |

> **The test:** could she repeat your sentence to the chief executive?

#### [day3#numbers-they-can-trace] Every number on the page is one the reader could trace

*Numbers*

- Take numbers from the **evidence pack**, never from memory
- Give a count with its whole: "272 of 861", not "about a third"
- One or two numbers per point; the rest stay in the appendix
- A range where there is one: low, base, high

- **What the lab does.** It lists every number in your page and looks each one up in `data/evidence.json`. A number it cannot find is a typing error, a rounding nobody approved, or an invention.

#### [day3#three-readers] Three leaders read the same page with three different questions

*The panel on capstone day*

- **The director.** What exactly am I deciding, and what do I tell people who expected a chatbot?
- **The finance lead.** What is the most we can lose, and what has to be true for it to pay?
- **The data owner.** What leaves the utility, what survives the mask, and who signed for it?

> **Write the answers before the questions are asked.** The stretch of the lab does it for finance.

#### [day3#check-opening-line] Which opening line?

*Checkpoint*

**Question:** The engineer's one-page update to the director starts with one sentence. Which should it be?

- A. Over three days we interviewed staff, mapped the workflow and built a prototype.
- B. Run an eight-week pilot of Balagh as a triage assistant for your agents, not as a chatbot for customers.
- C. Balagh reached 67% accuracy on the evaluation set with an open-weight model.
- D. Unfortunately the chatbot you asked for is not feasible.

#### [day3#lab-3-3] One page for the director

Lab 3.3 · 25 min

Write a one-page update for the utility's director stating what works, what does not and the ask, with every number traced to the evidence pack.

[D3_3_leader_update.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb)

- [ ] Read the evidence pack (3 min)
- [ ] Headline and ask (6 min)
- [ ] What works, with numbers (6 min)
- [ ] What does not, and what it cannot do (6 min)
- [ ] Trace the numbers and save (4 min)
- [ ] ✱ Stretch: Write the three questions the finance lead will ask, with your answers

### Session 4: Hand-over

#### [day3#s4] Hand-over

*Session 4*

- Write runbook entries with a trigger, a first action and an owner
- Assign owners inside the receiving team
- Write exit criteria and state when a person must review

#### [day3#handed-over-means] A system is handed over when its new owners can run it, check it and switch it off without you

*What hand-over means*

- **Run it.** A runbook: what to do when something goes wrong, and who does it.
- **Check it.** The evaluation set and a weekly review: is it still good enough?
- **Switch it off.** Exit criteria agreed in advance, and a form that works without it.

> **What goes wrong.** A demonstration, a repository link and a phone number. Six months later nobody dares to touch it and nobody dares to stop it.

#### [day3#planned-from-the-start] Most of the hand-over pack was written on Day 1 and Day 2

*Hand-over starts on the first day*

| In the pack | Where it came from |
| --- | --- |
| Who operates it | The "operates" row of the users section (lab 2.1) |
| The evaluation set | The acceptance criteria as cases (lab 2.2) |
| What may leave, and the mask test | The data record (lab 2.3) |
| What it never does | The non-goals (lab 2.1) and the harm marks (lab 1.3) |
| Why it is built this way | The decision records (lab 3.1) |
| Runbook, owners, exit criteria | Today |

#### [day3#runbook-entry] A runbook entry is read during a shift, by somebody who did not build the system

*Runbooks*

| When this happens | First action | Owner | Escalate to | A person reviews |
| --- | --- | --- | --- | --- |
| Agents correct the severity on more than a third of dialect reports in a week | Switch severity proposals off for dialect and voice-note reports; keep location and duplicate proposals on | Call-centre agent | Field supervisor | yes |
| The model key appears in a screenshot in a chat group | Revoke the key and issue a new one within the hour; the form works without Balagh meanwhile | Applications team lead | Data owner | no |

> **The first action is something to do,** not something to study. "Investigate the cause" comes after the system is safe.

#### [day3#evaluation-set-is-an-asset] The evaluation set is run on every change and grows with every surprise

*The evaluation set after hand-over*

1. **A change** A new model version, a new instruction, a new escalation word
2. **Run the set** Every escalation passes; 80% overall; no language below 70%
3. **A surprise** A wrong proposal in the pilot becomes a new case, with its reason

> **The provider will change the model.** When it does, the team that owns the set knows within an hour whether Balagh still works. The team without one finds out from customers.

#### [day3#owners-in-the-receiving-team] Every asset has one named owner who stays

*Ownership*

| Asset | Owner |
| --- | --- |
| Evaluation set | Field supervisor: he decides the expected records |
| Instructions, escalation list, runbook, model key, link to the work-order system | Applications team lead |
| Weekly quality review | Call-centre agent |
| Classification register entry | Data owner |

> **Not owners:** "the vendor", "the project", "IT", and the engineer who built it. An owner is a person who has said yes, in person.

#### [day3#exit-criteria] Agree on the results that pause or end the system before anybody has something to defend

*Exit criteria*

- **Pause** severity proposals if agents correct more than 33% of them on dialect or voice-note reports in any 1 week
- **Switch off** if fewer than 60% of proposals are accepted unchanged and right over 4 consecutive weeks
- **Switch off at once** if 1 wrong duplicate link leaves a severe leak without a crew
- **Retire** if the monthly net value is negative for 3 months running

> **Each has a number, a period and an owner.** Switching off is then a result of the plan, not a defeat.

#### [day3#when-a-person-reviews] Say when a person must look, in words an agent on shift can apply

*Human review*

- Every proposal, before the ticket is saved
- Every report that mentions danger: the supervisor, day and night
- Every proposed duplicate link for a report marked high
- A weekly sample of 20 accepted proposals

- **A confirmation is not a review.** In the session of lab 2.4 the agent confirmed an easy-looking proposal in seconds, without checking it. The weekly sample exists because of that.

#### [day3#train-the-receiving-team] Train on the failures, with the real form, before the first shift

*Training the receiving team*

- **10 minutes.** What Balagh does and the three things it never does.
- **25 minutes.** Twelve reports on the real form; four carry a wrong proposal to catch.
- **15 minutes.** The two runbook entries an agent owns, played once each.
- **10 minutes.** How to report a wrong proposal so that it becomes a case.

> **The applications team gets a different hour:** run the evaluation set, rotate the key, switch one kind of proposal off.

#### [day3#check-who-owns-the-set] Who owns the evaluation set?

*Checkpoint*

**Question:** The pilot is over and the engineer leaves next week. Who should own Balagh's evaluation set?

- A. The engineer, who wrote the cases and knows them best
- B. The model provider, who knows when the model changes
- C. The field supervisor, who decides what the expected record of a case is
- D. Nobody: the cases served the prototype and are finished

#### [day3#lab-3-4] Runbook, owners, exit criteria

Lab 3.4 · 25 min

Draft the runbook, owners and exit criteria for the supplied prototype, state when a person must review its output, then choose the capstone engagement.

[D3_4_handover.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb)

- [ ] Read the incidents and the team (3 min)
- [ ] Runbook entries (8 min)
- [ ] Owners (4 min)
- [ ] Exit criteria and human review (6 min)
- [ ] Choose the capstone engagement and save (4 min)
- [ ] ✱ Stretch: Plan a one-hour training session for the agents

#### [day3#day-3-recap] A decision, a number with its range, a page and a pack

*Day 3 recap*

- **Decisions.** Take the reversible ones; record the irreversible ones with their decider.
- **Value.** Cost per successful task, a range, a break-even point, the two inputs that matter.
- **Leaders.** The recommendation first; the failure and the limits stated; one ask.
- **Hand-over.** A runbook, owners who stay, exit criteria, when a person reviews.

#### [day3#capstone-kickoff] Tomorrow: ten minutes to recommend, five to answer

*Capstone kickoff*

1. The recommendation and the ask (1 minute)
2. The problem, from evidence (2 minutes)
3. What you specified and tested, as it went (3 minutes)
4. The value case and what it depends on (2 minutes)
5. Limits, owners and the stop line (2 minutes)

- **The repository.** The specification with ten cases or more, the prototype with its finding, the value model, the hand-over pack. Public, with no real personal data and no secret. The structure is in `labs/capstone/README.md`.

> **Starting points.** Your own documents from the twelve labs, or the reference versions in `labs/data/reference/` and `labs/prototype/`.

#### [day3#tomorrow-capstone] Bring a recommendation you would sign

*Tomorrow · Capstone*

Prepare the repository and the ten minutes. Rehearse once aloud with a timer. Write down the three questions you least want to be asked, and answer them.

## Capstone: Capstone project presentations

A ten-minute recommendation to the leadership panel, then five minutes of questions

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Shaping the Build: Product Sense and Delivery Practice*

Capstone: A ten-minute recommendation to the leadership panel, then five minutes of questions

AI Engineering Track · 3 teaching days + capstone day · 10 min talk and demo · 5 min Q&A · AE-311

#### [capstone#agenda] How the day runs

*Capstone*

- **Expectations and final preparation**: the rubric, the panel, one last rehearsal
- **Recommendations**: ten minutes each, then five minutes of questions from the panel
- **Review and closing**: peer feedback, the trainer's review, the follow-up task

#### [capstone#what-you-present] A recommendation, and the repository that supports it

*The deliverable*

- **Specification.** Problem, users, non-goals, constraints, data classification, and ten cases or more.
- **Prototype.** The riskiest assumption, the cases it ran on, a role-played user session, the finding as it went.
- **Value model.** Cost per successful task, ranges, a break-even point, a decision.
- **Hand-over pack.** Runbook, owners, exit criteria, when a person reviews.

> **The case** is Balagh taken further, one of the two supplied briefs, or a case of your own that the trainer approved. No real personal data and no secret in the repository.

#### [capstone#rubric] The rubric

*How recommendations are scored*

| Item | Value |
| --- | --- |
| Problem framing | 20% |
| Specification and evaluation cases | 25% |
| Prototype evidence | 15% |
| Value case | 20% |
| Hand-over | 20% |

> **A failed test reported as it went scores higher than a success nobody can check.** The panel scores the evidence and the decision, not the size of the prototype.

#### [capstone#format] Ten minutes to recommend, five to answer

*Format*

1. The recommendation and the ask (1 minute)
2. The problem, from evidence (2 minutes)
3. What you specified and tested, as it went (3 minutes)
4. The value case and what it depends on (2 minutes)
5. Limits, owners and the stop line (2 minutes)

- **No live demonstration is required.** Show the result of the prototype's cases and one moment of the session. The panel is not technical: speak to the people who decide.

> **Peer feedback.** After each recommendation, everyone writes one strength, one question and one suggestion.

#### [capstone#the-panel] Three people decide, and none of them asks about the model

*The leadership panel*

- **The director.** What exactly am I deciding today? What do I tell the people who expected something else? Who owns this when you leave?
- **The finance lead.** What is the most we can lose? What has to be true for it to pay? Which number are you least sure of?
- **The data owner.** What leaves the organisation? What survives the mask? When does a person review the output?

> **Panel members:** ask from your card, one question each, and score on the rubric sheet before the next presenter starts.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Engagement |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final preparation · 20 minutes

*Before the first presentation*

Say your first sentence and your ask aloud. Check that every number you will say is in your repository.

#### [capstone#now-presenting] Recommendation

*Now presenting*

##### Questions

#### [capstone#review] What the recommendations showed

*Trainer review*

- **Strongest patterns.** What several recommendations got right.
- **Common gaps.** What most would fix before a real panel.
- **One surprise.** A problem that turned out different from its request.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task, tracked for three weeks:** one real interview about past behaviour at your workplace, a problem statement, and exit criteria reviewed with the people who would own them (`labs/follow_up.md`)
- **Your repository stays yours:** it is a template for the next request that reaches you
- **Next Academy courses:** AE-303 for evaluation in depth; AE-312 for cost and latency; AE-402 for architecture decisions

#### [capstone#thanks] Thank you

*SDAIA Academy*

Shaping the Build: Product Sense and Delivery Practice
