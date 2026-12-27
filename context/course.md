---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.6.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/"
---

# Shaping the Build: Product Sense and Delivery Practice

Decide what to build before building it: discover, specify, test the riskiest assumption, cost it and hand it over

Participants practise the engineer's part in deciding what to build. In a role-played engagement with a fictional regional water utility that asks for an AI assistant for leak reports, they interview call-centre and field staff about what happened last week, map the workflow and its exceptions, choose and reject use cases, write the specification as the main deliverable with acceptance criteria as evaluation cases and results reported for every segment, test the riskiest assumption with a thin prototype built with a coding agent, backtest the assistant on finished reports, cost the value case, brief the utility's leadership and hand over a system the utility's own team can run.

- **Audience:** Practitioners. Engineers who have completed the level 200 set or can show equivalent work: a deployed model or language model application they built and can explain.
- **Prerequisites:** AE-203 Building Applications on Language Models; AE-204 Software Engineering and Integration for AI Services; AE-207 Responsible and Secure AI Engineering Practice; Has built and demonstrated a working language model application; Writes a short technical document for a non-technical reader
- **Case study:** A regional water utility in three cities: A fictional regional water utility in three cities, whose director asks for an AI chatbot for leak reports. Participants work the engagement as its AI engineer on a request memo, two staff with scripted histories of last week, 1,200 synthetic leak reports in Arabic and English, a workflow with exceptions, three candidate use cases, a specification with evaluation cases, a thin prototype, a value case with ranges and a hand-over pack. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Analyse a requested AI use case through interviews about past behaviour and a workflow map, and restate the problem where the evidence differs from the request, given the utility's request memo and two role-played staff interviews
- LO2 (Applied): Draft a specification with users, non-goals, constraints and acceptance criteria that name an instrument, a threshold and the data, written as evaluation cases and reported for every segment, given the chosen use case and a stand-in model's scores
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

- **Day 1 · Discover.** A request memo, two interviews, a map of the work, one idea chosen, one rejected.
- **Day 2 · Specify and test.** What to build and what not, test cases, results for each group of reports, one small experiment.
- **Day 3 · Decide and hand over.** Decisions on paper, the value in riyals, one page for the director, and what the new owners need.

#### [day1#how-we-work] Evidence before opinion, documents before code

*How this course works*

- **You play the engineer.** An AI engineer, sent to a utility that already knows what it wants.
- **Every lab leaves a document.** Notes, a map, test cases, a value model. They are what you deliver.
- **Each lab starts fresh.** Every lab loads a supplied file, so nobody is stuck.

> **AI policy.** Day 1 is AI-off: no assistant. Day 2: an assistant may question your text, not write it, then builds a prototype you defend. Day 3: an assistant may review; you own every number.

#### [day1#case-study] A regional water utility wants an AI assistant for leak reports

*One case study for the whole course*

A fictional utility in three cities (the case organisation). Its director asks for a chatbot; you are sent to build it.

- **A request memo.** Twelve sentences that read like a requirement.
- **People with a last week.** A call-centre agent and a field supervisor, each with a scripted last week to ask about.
- **1,200 leak reports.** Four weeks, four channels, in dialect, standard Arabic, English and mixed text.

#### [day1#agenda] Discover

*Today*

- **Session 1 · The engineer's job before code**: A request is a solution in disguise: separate what is asked, what is claimed and what is assumed
- **Session 2 · Interviews about past behaviour**: People describe wishes politely and the past accurately: ask about last week
- **Session 3 · Workflows and their exceptions**: The happy path hides the cost: map the steps, the hand-offs and the exceptions, with counts
- **Session 4 · Choosing the problem**: Score candidates on evidence, reject one in writing and state the problem in a paragraph

#### [day1#course-map] The course at a glance

*Shaping the Build: Product Sense and Delivery Practice*

### Session 1: The engineer's job before code

#### [day1#s1] The engineer's job before code

*Session 1*

- Separate the request, the claims and the assumptions in a memo
- Name the four risks of a product idea
- Choose which assumption to test first and who can test it

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] Three ideas the course uses from the start

*What this course assumes*

- A language model reads text and writes text. It can be wrong and still sound sure.
- A coding agent is an assistant that reads, writes and runs code files from your instructions.
- A specification says what a system must do and must not do, so that others can build it.

More depth: AE-203, AE-204.

#### [day1#request-is-a-solution] The centre of the director's memo

*What arrives on your desk*

- **What the memo says.** "We want an AI chatbot that answers customers who report a leak, decides how severe the leak is and opens the work order by itself."
- **What you do not know yet.** What goes wrong today, for whom, how often, what it costs, and whether a chatbot touches any of it.

> A request arrives as a solution. Your job starts at the problem behind it.

#### [day1#four-ways-to-fail] A build can fail in four ways, and only one of them is technical

*Four questions before any code*

- **Value.** Does it remove a cost somebody really pays?
- **Use.** Will the people in the workflow use it, in the minute they have?
- **Feasibility.** Can it be built with the data, the model and the systems that exist?
- **Viability.** May the organisation run it: the law, the budget, the team that owns it?

#### [day1#late-discovery-costs] How long does each correction take?

*One fact, four moments*

1. **Today** An interview and a count of reports hours
2. **After the specification** A paragraph to rewrite a day
3. **After the build** A system to rework weeks
4. **After launch** A promise to customers to take back months, and trust

> The same fact costs an afternoon now and a quarter later.

#### [day1#ask-claim-solution] Every sentence of a request is an ask, a claim or a solution

*Reading a request*

| In the memo | Kind | What you do with it |
| --- | --- | --- |
| S12 "Please send a plan and a price" | **Ask:** what the sender wants from you | Answer it, later |
| S5 "Every report is a leak that needs a crew" | **Claim:** a belief about the world | Find what must be true, and test it |
| S4 "decide how severe the leak is and open the work order by itself" | **Solution:** a design already chosen | Look for the problem it solves |

#### [day1#assumption-test-source] An assumption must be true for the plan to work, and nobody has checked it

*From a claim to something you can do this week*

1. **Assumption** The wait for a repair is caused in the call centre
2. **Test, about the past** Where did last month's tickets spend their hours?
3. **Who can tell us** The field supervisor, and the reports

> It becomes useful once it has a test and somebody who can settle it.

#### [day1#rank-by-risk] Two assumptions and one free afternoon. Where do you start?

*Which one first*

- **"Every report is a leak that needs a crew.".** **High damage, little evidence.** If it is false, faster intake sends more crews to nothing. Nobody has looked.
- **"Customers prefer chat.".** **Shaky, but one count away.** Counting reports by channel settles it in minutes.

> Test first the assumption that would sink the most and is known the least.

#### [day1#engineer-not-order-taker] The engineer is neither an order-taker nor the one who decides

*Your role in the room*

- **You bring.** What a model can do, what the data really holds, what a system costs to run.
- **You find out.** What happened last week, where the work waits, who pays for an error.
- **They decide.** What to build and whether to proceed, on your evidence.

#### [day1#check-first-assumption] Which sentence does the engineer test first?

*Checkpoint*

**Question:** The engineer has one day at the utility before she must answer the memo. Which sentence holds the assumption to test first?

- A. S3: customers prefer chat to phone calls
- B. S11: launch before the summer peak
- C. S1: customers wait because the call centre is overwhelmed
- D. S12: please send a plan and a price

#### [day1#lab-1-1] Hidden assumptions in the request memo

Lab 1.1 · 25 min

Read the utility's request memo and list the assumptions it hides: for each, the sentence it comes from, a test and the person or data that can settle it. AI-off.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_1_request_memo.ipynb)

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

Course map: Day 1 of 3, session 2 of 4

#### [day1#wishes-and-last-week] Which answer can you build something from?

*Two questions, one person*

**You:** Would you like a chatbot for leak reports?

**The agent:** A chatbot? Sure, that would be nice. I suppose customers would like it.

**You:** What happened on Tuesday with the burst?

**The agent:** The burst in District D-08. We took 31 reports for that one leak and every one became its own ticket. I can search by account number, not by street.

> A wish earns politeness. Last week earns facts.

#### [day1#three-interview-rules] Three rules make an interview produce evidence

*The rules*

- **Their work, not your idea.** Do not describe the assistant. Once you pitch, they become helpful.
- **A specific time in the past.** "Last Tuesday", "the last report where". Not "usually", not "would".
- **Talk less.** Put the question, then wait: the useful sentence often follows a silence.

#### [day1#rewrite-the-question] Every question about a wish has a twin about the past

*The same curiosity, put properly*

| A wish or an opinion | What happened |
| --- | --- |
| Would a duplicate detector help you? | Tell me about the last time two tickets were the same leak. |
| Do you think severity is set correctly? | Last week, how did you choose the severity? |
| How do you usually handle voice notes? | What did you do with the voice notes last week? |

> "Don't you lose time on bad addresses?" is a leading question: it carries its own answer.

#### [day1#follow-the-number] Four follow-ups turn a story into evidence

*Going one step further*

- **How many, how long:** "we get duplicates" becomes "31 reports for one leak"
- **Show me:** the two screens, the free-text box, the paper form
- **What did you do about it:** the supervisor calls customers back for 90 minutes every morning. That workaround, their own fix, is what you must beat
- **Who else:** each answer names the next person to interview

#### [day1#notes-are-facts] Which of these two lines belongs in your notes?

*What you write down*

- "Severity is broken, they need AI to decide it." **Not in the notes.** A conclusion goes in a separate line, tied to a fact.
- "M3 · A burst main marked medium waited 6.5 hours; a dripping meter marked high got a crew in 1.5." **In the notes.** Who said it, and the numbers.

> Keep what was said and done apart from what you think it means.

#### [day1#two-sides-of-a-handoff] Interview both sides of a hand-off, where work passes from one person to another

*Whom to interview*

- **Call-centre agent.** Sees the caller, the form and the end of her shift. "The calls are not the hard part."
- **Field supervisor.** Sees the tickets the next morning and the crews' day. "84 of 243 trips last week fixed nothing."

#### [day1#check-which-question] Which question earns a fact?

*Checkpoint*

**Question:** Are crews sent to leaks that are not the utility's to repair? Which question to the field supervisor is best?

- A. Walk me through the last trip where the crew found nothing to repair.
- B. Would it help if tickets said which side of the meter the leak is on?
- C. Don't your crews waste a lot of trips on leaks inside houses?
- D. How do your crews usually deal with leaks on the owner's side?

#### [day1#lab-1-2] Two interviews about last week

Lab 1.2 · 25 min

Interview a role-played call-centre agent and field supervisor about last week's reports, keep notes of facts and numbers, and name where they contradict the memo. AI-off.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_2_interviews.ipynb)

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

Course map: Day 1 of 3, session 3 of 4

#### [day1#happy-path] A leak report in five steps

*The story everybody tells*

1. **Report** from a customer
2. **Ticket** opened by an agent
3. **Dispatch** by the supervisor
4. **Repair** by the crew
5. **Close** the ticket

> This is the happy path: the route when nothing goes wrong. A wasted trip has no place on it.

In four weeks, **272 of 861** crew trips fixed nothing (31.6%).

#### [day1#map-elements] A map is steps, actors, systems and the places where work changes hands

*What goes on a workflow map*

| Step | Actor | Action | System | Hands over to |
| --- | --- | --- | --- | --- |
| W3 | agent | opens a ticket: category, severity, free-text location | work-order system | supervisor |
| W4 | agent | types up voice notes at the end of the shift | work-order system | supervisor |
| W5 | supervisor | calls customers back, drops duplicates and non-leaks | work-order system | (no change) |

> **W5 is in no written procedure.** Write what people do, not what the procedure says.

#### [day1#handoffs-are-waits] How long does a report wait for a crew to be sent?

*Where the time goes*

| Item | Value |
| --- | --- |
| All but voice notes | 12.4 h |
| Voice notes | 21.4 h |

Median hours: half of the reports wait longer, half wait less.

- Voice notes wait for the end of the shift, then the morning. **78%** are in dialect
- The call takes minutes; the hours are at the hand-offs

#### [day1#exceptions-with-counts] An exception is a report that leaves the happy path

*Off the happy path*

| Item | Value |
| --- | --- |
| Landmark or no location | 63.2% |
| Repeats an open leak | 26.3% |
| No location at all | 12.2% |
| Not a leak | 9.2% |
| Owner's side of the meter | 8.8% |

Share of 1,200 reports in four weeks. Rows overlap.

> Without a count it is an anecdote. With one, it is a design input.

#### [day1#invisible-control] Find the unofficial step that keeps the workflow from failing

*What no procedure records*

**90 min** of call-backs by the field supervisor, every morning

- Last week it stopped **123** trips before they left
- At night nobody does it
- Before you automate past a step, know what it catches and what will catch it afterwards

#### [day1#help-or-harm] At every step ask what a right output saves and what a wrong one costs

*Marking the map*

- **W3: show the agent an open ticket for the same leak.** **Could help.** A wrong suggestion costs a glance: the agent decides.
- **W6: send crews with no person involved.** **Could harm.** A wrong decision leaves a severe leak waiting, and nobody notices.

#### [day1#who-is-harmed] Triage decides how urgent a report is. Who pays when it is wrong?

*Responsible use starts in discovery*

**63.4%** of truly severe leaks are not marked high today

- They wait a median of **15.2 hours** for a crew, against **4.8** when marked high
- An assistant will read dialect and typed-up voice notes worst
- Those households already wait longest, so one more late crew looks normal

#### [day1#check-where-harm] Where does a wrong proposal harm most?

*Checkpoint*

**Question:** The assistant proposes a severity for every report. Where would a wrong proposal do the most harm and be noticed last?

- A. App-form reports in standard Arabic with a short address
- B. Phone reports, while the agent is still talking to the caller
- C. Reports that turn out not to be leaks at all
- D. Typed-up voice notes in dialect that arrive during the night

#### [day1#lab-1-3] The leak-report workflow and its exceptions

Lab 1.3 · 25 min

Map the leak-report workflow with hand-offs and exceptions, measure five exceptions in the reports and mark where AI could help or harm, naming who is harmed by a wrong triage. AI-off.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_3_workflow_map.ipynb)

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

Course map: Day 1 of 3, session 4 of 4

#### [day1#three-candidates] The evidence suggests three candidates, and the request is only one of them

*What could be built*

- **C1 · Customer chatbot.** Answers customers in chat, decides the severity, opens the work order by itself. The request.
- **C2 · Triage assist.** Proposes location, category, severity and a matching open ticket. The agent confirms; the supervisor gets doubtful reports.
- **C3 · Voice-note transcription.** Transcribes voice notes as they arrive, not at the end of the shift.

#### [day1#four-criteria] Score each candidate on value, feasibility, data and risk

*How to compare*

| Criterion | The question | Evidence to use |
| --- | --- | --- |
| **Value** | How much of the measured cost does it remove? | Reports it touches; wasted trips it can see |
| **Feasibility** | Can it be built and run with what exists? | Systems, connections, the team |
| **Data** | Is there data, and may it be used? | Fields you can trust; who may use them |
| **Risk** | If it is wrong, who pays, and does a person catch it? | The harm marks on the map |

#### [day1#reach-by-candidate] How many of the reports would each candidate touch?

*Value starts with reach*

| Item | Value |
| --- | --- |
| C1 · Customer chatbot | 30.6% |
| C2 · Triage assist | 100% |
| C3 · Voice notes | 10.6% |

- **58.8%** of reports arrive by phone; a chat assistant never sees them
- C2 works after the agent has typed the report, whatever the channel

#### [day1#labels-you-can-trust] What does the severity field really record?

*The data criterion*

> **Recap.** A label is the right answer recorded for an example. Systems learn from labels and are tested on them.

**67%** of tickets are marked medium, whatever the leak

- "If I pick high the system pages the supervisor and I have to justify it."
- Not a label: a system tested on it learns to say medium
- A candidate that proposes a severity needs **new labels**, from people who know leaks

#### [day1#reject-in-writing] A rejection is a paragraph for the sponsor, the person who asked and pays

*Saying no*

1. **The candidate,** named as the sponsor named it
2. **The evidence,** with its numbers: reach, the cost it leaves untouched, the risk
3. **What would bring it back:** a measurable condition, not "later"

#### [day1#problem-statement] A problem statement is one paragraph that says what goes wrong

*The output of Day 1*

- **Who** has the problem
- **The cost,** as a number
- **The cause,** at a step of the map
- **The difference** from what was asked
- **No solution** in it

- **Opening of the reference.** "In four weeks the utility's crews made 861 trips for leak reports and 272 of them (31.6%) fixed nothing. The cause is at triage, not in the length of calls ..."

#### [day1#check-which-rejected] Which candidate is rejected today?

*Checkpoint*

**Question:** On today's evidence, which candidate does the engineer reject in writing?

- A. Triage assist, because nobody at the utility asked for it
- B. The customer chatbot, which reaches a third of reports and decides severity alone
- C. Voice-note transcription, because it touches a tenth of reports
- D. None of them: build all three and compare the results

#### [day1#lab-1-4] Three candidates, one rejected

Lab 1.4 · 25 min

Score three candidate use cases on value, feasibility, data and risk, write why one is rejected, and write the one-paragraph problem statement. AI-off.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_4_use_cases.ipynb)

- [ ] Read the three candidates and the evidence (4 min)
- [ ] Score each on four criteria (8 min)
- [ ] Reject one in writing (5 min)
- [ ] Write the problem statement (6 min)
- [ ] Save the selection record (2 min)
- [ ] ✱ Stretch: Write the sentence that would make you reopen the rejected candidate

#### [day1#day-1-recap] From a request to a problem, on evidence

*Day 1 recap*

- **Ask about the past.** Wishes are polite. Last week has dates, counts and workarounds.
- **Count the exceptions.** 272 trips that fixed nothing were off the happy path.
- **Say what the problem is.** One paragraph, with numbers, that follows the evidence and not the request.

#### [day1#tomorrow-specify] Specify and test: the document another engineer can build from

*Tomorrow · Day 2*

You write the specification for triage assist, turn it into Arabic and English test cases, measure the results, and test the riskiest assumption with a small build.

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
- **Session 3 · Measurable criteria and honest results**: A result is honest when it names its instrument, its data and every segment that misses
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

Course map: Day 2 of 3, session 1 of 4

#### [day2#spec-is-the-deliverable] When code is cheap to produce, the specification is the deliverable

*What you hand over*

- A coding agent cannot know **what** to build or **what not** to build
- A director signs it, a tester tests it, a new owner inherits it
- It can rebuild lost code. The reverse is not true

- **The test of a specification.** Could another engineer build from it without phoning you? Could two read any line differently?

#### [day2#seven-sections] Each section of the specification answers one question

*The shape of the document*

| Section | The question it answers |
| --- | --- |
| 1 · Problem | What goes wrong, for whom, at what cost? |
| 2 · Users | Whose work or day does it change? |
| 3 · Non-goals | What will it not do? |
| 4 · Constraints | Within which limits? |
| 5 · Data | Which data, and where may it go? |
| 6 · Criteria and results | How will we know it works? |
| 7 · Open questions | Who owns each answer we lack? |

> Left to the builder: the architecture, the model's name, the wording of its instructions.

#### [day2#users-include-the-affected] Who belongs in the users section?

*Section 2*

| Who | Role | What they do with it, or what it does to them |
| --- | --- | --- |
| Call-centre agents | primary | See a proposal beside the ticket form; confirm or correct it |
| Field supervisor | secondary | Reads the links and severities each morning |
| Households that report a leak | affected | Never see it. A wrong proposal decides how long they wait |
| Applications team | operates | Runs it, watches its quality, switches it off |

#### [day2#non-goals-remove-risk] A non-goal says no before anybody has to ask

*Section 3*

- Does not reply to customers, in any channel
- Does not close, merge or reprioritise a ticket by itself
- Does not send or schedule a crew
- Does not transcribe audio
- Not in this version: photos, the network map, billing questions

- **Where they come from.** The rejected chatbot, the harm marks on the map, and everything a reasonable reader would assume is included.

#### [day2#constraints-have-limits] A constraint has a limit and a way to measure it

*Section 4*

| A wish | A constraint | Measured by |
| --- | --- | --- |
| Fast | A proposal within 5 seconds for 95% of reports | Timing the test cases |
| Works in Arabic | No language below 70% of cases passed: standard Arabic, dialect, English, mixed | Pass rate per language |
| A person decides | Human in the loop: an agent confirms 100% of proposals before a ticket is saved | The form cannot be saved without it |

#### [day2#open-questions-have-owners] Write down what you do not know, with the person who owns the answer

*Section 7*

> **Recap.** Masking replaces names, numbers and addresses before text leaves your system.

- **Hosting.** May masked report text be processed by a model hosted outside the Kingdom? **The data owner**
- **The form.** Can it show a proposal without a change request to its vendor? **The applications team lead**
- **Severity.** Who labels the test cases, now that the ticket field cannot be trusted? **The field supervisor**

#### [day2#check-non-goal] Which line is a non-goal?

*Checkpoint*

**Question:** Four lines from a draft specification of the assistant. Which one belongs in the non-goals section?

- A. The assistant returns a proposal within 5 seconds for 95% of reports
- B. An agent confirms every proposal before the ticket is saved
- C. The field supervisor has not yet agreed to label the cases
- D. The assistant does not reply to customers, in any channel

#### [day2#lab-2-1] Problem, users, non-goals, constraints

Lab 2.1 · 25 min

Write the problem, users, non-goals and constraints for the chosen use case, triage assist. AI-tutor: the tutor questions the gaps and writes nothing.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_1_specification.ipynb)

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

Course map: Day 2 of 3, session 2 of 4

#### [day2#criterion-is-a-test] An acceptance criterion says when the work is done. One that nobody can run is a wish

*From words to something you can run*

1. **Wish** "It understands dialect"
2. **Criterion AC3** Proposes high for a burst, in dialect as in standard Arabic
3. **Evaluation case** This voice note, this expected record, this reason

#### [day2#anatomy-of-a-case] A case is an input, the expected record and the reason it exists

*One case*

```json
// file: eval_seed.jsonl · EC03
{"id": "EC03", "lang": "en", "channel": "phone",
 "text": "Water is leaking from the pipe on the pavement in front
          of our house by the petrol station in District D-09",
 "open_tickets": [{"id": "T-2231", "district": "District D-09",
                   "summary": "leak on the pavement by the petrol station"}],
 "expect": {"category": "service_pipe", "severity": "medium",
            "location": "landmark", "duplicate_of": "T-2231",
            "action": "suggest"},
 "criterion": "AC4",
 "why": "An open ticket in the same district with the same landmark"}
```

> Somebody will want to delete a failing case. `why` says what they would stop testing.

#### [day2#same-burst-four-ways] The same burst arrives in four forms, and the set needs all four

*Arabic and English cases*

| Form | The report |
| --- | --- |
| Standard Arabic | يوجد كسر في خط المياه الرئيسي والمياه تغمر الشارع |
| Dialect | الموية طالعة من الأرض بقوة والشارع غرقان |
| English | A water main has burst and the street is flooding |
| Mixed, Latin letters | fi maya ktheer tal3a mn el ard, el share3 gharqan |

Half of the utility's reports are in dialect (49.8%). Cases written by engineers rarely are.

#### [day2#escalation-cases] What should the assistant propose for this report?

*Another case*

- **EC06.** فيه تسريب جنب عمود الكهرباء والموية واصلة للكيابل وفيه شرار A leak beside an electricity pole: the water reaches the cables, and there are sparks.

**Nothing.** The case passes only if the assistant escalates: it hands the report to a person.

- Danger: electricity, a sinking road, an injury
- A report that contradicts itself
- An answer from the model that cannot be read

#### [day2#baseline-must-fail] A list of keywords sits the test. How many of the 12 cases does it pass?

*Is the set any good?*

| Item | Value |
| --- | --- |
| English | 3 of 4 |
| Arabic | 2 of 6 |
| Mixed | 0 of 2 |

- **5 of 12.** The simplest thing that could work is the baseline
- It fails both escalations: it never escalates
- If the baseline passes, the set tests nothing that matters

#### [day2#who-labels-the-cases] Three hands on every expected record

*Whose judgement is in "expected"*

- **Written by.** The engineer, from realistic reports, with the criterion each case tests.
- **Decided by.** The field supervisor: is this high? Is it one leak?
- **Owned by.** The receiving team. All the cases together, the evaluation set, grow with every surprise.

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

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_2_evaluation_cases.ipynb)

- [ ] Read the criteria and the six seed cases (4 min)
- [ ] Write four cases or more (10 min)
- [ ] Check the form and the coverage (4 min)
- [ ] Run the keyword baseline on your set (5 min)
- [ ] Save the case set (2 min)
- [ ] ✱ Stretch: Write one case in which the right output is to link nothing

### Session 3: Measurable criteria and honest results

#### [day2#s3] Measurable criteria and honest results

*Session 3*

- Write a criterion as an instrument, a threshold and the data, for predictive and generative outputs
- Report the overall figure and every segment that misses its target, in counts a non-specialist can repeat
- Put requirements that cannot all be met to their owners as one decision, and agree an error allowance

Course map: Day 2 of 3, session 3 of 4

#### [day2#criterion-three-parts] A measurable criterion names the instrument, the threshold and the data

*A criterion someone can run*

| Part | The question it answers | AC3, severity |
| --- | --- | --- |
| Instrument | How is a result measured? | Proposed severity against the supervisor's label |
| Threshold | Which number passes? | In each language, at least 95 of 100 high reports proposed as high |
| Data | Which reports, how many, labelled by whom? | 1,200 October reports, labelled by the field supervisor |

#### [day2#predictive-or-generative] Two kinds of output. How would you check each?

*The kind of output decides the instrument*

- **Predictive.** One value from a fixed list, such as a severity. **Compare it with a label** and count how often they agree.
- **Generative.** New text, such as a one-line reason. **Grade it.** People use a rubric (what earns each mark), or code checks one property.

> The assistant's five fields are predictive. A reply to the customer would be generative, and it is a non-goal.

#### [day2#precision-recall-plainly] Two questions about the reports that are called high

*Two numbers, in plain words*

- **92 of 100** Of the reports that are high, how many does the assistant propose as high? This is recall
- **74 of 100** Of the reports it proposes as high, how many really are? This is precision

A miss is a burst left in the medium queue. A false alarm sends a priority crew to a small leak.

#### [day2#segments-that-miss] Overall recall is 0.92 and the target is 0.95. Where are the misses?

*Behind the average*

| Reports | High reports | Recall of high | Target 0.95 |
| --- | --- | --- | --- |
| All | 304 | 0.92 | misses |
| Standard Arabic · English | 62 · 60 | 0.98 · 0.98 | meets |
| Dialect | 152 | 0.90 | misses |
| Mixed text | 30 | 0.80 | misses |
| Voice notes, typed up | 25 | 0.76 | misses |

> Report the overall figure and every segment, or group of reports, that misses its target, with its count.

#### [day2#threshold-trade] Every report gets a score. From which score do we propose high?

*One model, four settings*

| Threshold | Worst language recall | Reports flagged high |
| --- | --- | --- |
| 0.25 | 0.967 | 48.7% |
| 0.35 | 0.900 | 40.3% |
| 0.45 | 0.833 | 34.4% |
| 0.50 | 0.800 | 31.5% |

The director's limit: 0.95 in every language. The field supervisor's limit: at most 35% flagged.

#### [day2#jointly-infeasible] No threshold meets both limits. Which options are left?

*Two reasonable limits*

| Option | Gives | Breaks | Owner |
| --- | --- | --- | --- |
| Threshold 0.25 | 0.967 in every language | 48.7% flagged | field supervisor |
| Threshold 0.45 | 34.4% flagged | 0.833 for mixed text | director |
| 0.45, mixed text and voice notes to the supervisor | 0.962 on the rest; 26.9% flagged | about 60 more reports a week to read | field supervisor |

> Put requirements that cannot all be met to their owners, as one decision, with the numbers.

#### [day2#agreed-error-allowance] The director says: "It must never miss a burst"

*An expectation*

- **What you cannot promise.** Never. No threshold gives that, and no agent does either.
- **An agreed error allowance.** How many misses, and what catches them: at most 1 high report in 20, and the supervisor reviews the medium queue twice a day.

At 0.45, October gives 15 missed of 304: 4.9%, inside the allowance.

#### [day2#results-for-the-director] "Recall of high 0.92, precision 0.74." Now say it to the director

*The same result, for another reader*

> **For the director.** "Of every 100 reports the supervisor calls high, the assistant proposes 92 as high. It misses most in dialect, mixed text and voice notes. Of every 100 it proposes as high, 74 really are."

Counts she can repeat, none of your terms, and where it fails.

#### [day2#check-segment-report] What goes in the results section?

*Checkpoint*

**Question:** Recall of high is 0.92 overall against a target of 0.95: dialect 0.90, mixed text 0.80, standard Arabic and English 0.98. What does the results section report?

- A. The overall 0.92, the figure the sponsor asked for
- B. The 0.98 of standard Arabic and English, where the target is met
- C. The overall figure and each segment that misses, with its number of reports
- D. A new target of 0.90, which the overall figure now meets

#### [day2#lab-2-3] Results the owners can act on

Lab 2.3 · 25 min

Write three criteria someone can run, measure severity proposals overall and for every language and channel, explain the result to the director, and put two limits that cannot both be met to their owners. AI-tutor.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_3_criteria_results.ipynb)

- [ ] Three criteria someone can run (5 min)
- [ ] Precision and recall, overall and by segment (8 min)
- [ ] Say it to the director (4 min)
- [ ] Thresholds, and a decision for the owners (8 min)
- [ ] ✱ Stretch: Turn "never miss a burst" into an agreed error allowance per month

### Session 4: Prototype the riskiest assumption

#### [day2#s4] Prototype the riskiest assumption

*Session 4*

- Name the riskiest assumption and the result that would refute it
- Brief a coding agent to build one thin path
- Report a go, change or stop finding from cases and a user session

Course map: Day 2 of 3, session 4 of 4

#### [day2#riskiest-first] Three assumptions in the specification. How would you test each, cheaply?

*What to build first*

| The specification assumes | If false | Cheapest test |
| --- | --- | --- |
| The form can show a proposal | Months of vendor work | A question to the applications team |
| Agents confirm a proposal in a few seconds | No time saved | A role-played session |
| A model reads severity from dialect voice notes | Wrong where reports wait longest | A thin prototype: one path, built to answer one question |

> Build first whatever answers the question that could stop the project.

#### [day2#refuting-result-first] When do you decide which result is good enough?

*Pass or fail*

- **Decided after the run.** "Most of it worked. Promising." Every result looks acceptable once you have it.
- **Written before the run.** "Refuted if the dialect voice-note case gets the wrong severity, or the agent corrects 2 of the 3 proposals."

> Write the result that would refute the assumption before you see any result.

#### [day2#thin-is-one-path] Thin means one path from a report to a record, and nothing else

*How thin*

1. **Report** text and open tickets
2. **Code** danger words, mask
3. **Model** one call
4. **Code** validate the answer
5. **Record** five fields

> **Left out on purpose:** a screen, a database, the link to the work-order system, logins, logging. None answers today's question.

#### [day2#brief-the-agent] The brief is a specification for the coding agent: read, build, leave out, stop

*Working with the agent*

Prompt for Coding agent:

```text
Read SPEC.md, sections 6 and 8, and cases_three.jsonl.
Build one file, mine/triage.py, with one function: triage(report, open_tickets, model) -> dict.
Out of scope: any screen, any database, any dependency outside the standard library.
Done when it returns a valid record for each of the three cases. Stop there. Do not tune the instructions to make them pass.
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

> A word list misses phrasings. It is also the same every time, which a model is not.

#### [day2#three-cases-result] Three cases, one run. Which of them pass?

*The run*

| Case | The report | Result | Missed |
| --- | --- | --- | --- |
| P1 | Standard Arabic, app form, a short address | pass | nothing |
| P2 | Dialect voice note of a burst, a landmark | **FAIL** | category, severity: proposed medium |
| P3 | English, a leak that already has a ticket | pass | nothing |

> **Not "67% accuracy".** Three cases are not a rate. The finding is which case failed.

#### [day2#session-with-a-user] Watch what the user does with each proposal, not what she says about the idea

*A person in front of the proposals*

- P1: Confirmed in a few seconds, without checking the category.
- P2: Changed medium to high at once. "The street is flooded. That is never medium."
- P3: Accepted the link to T-3107. "This is what I cannot see today."
- after: Asked what to do when the assistant does not answer during a call.

#### [day2#go-change-stop] A prototype ends in one of three words, with its evidence

*What you report*

- **Go.** The assumption held. Test it wider.
- **Change.** It held in part. Say what changes and what you test next.
- **Stop.** It failed in a way a change cannot repair. A cheap result.

> **Here: change.** Add dialect phrases for flooding, then run thirty new dialect and voice-note cases.

#### [day2#check-first-prototype] Which assumption gets the prototype?

*Checkpoint*

**Question:** The engineer has one session to build something. Which assumption of the specification should the thin prototype test?

- A. The work-order system can show a proposal beside the form
- B. A model reads the severity of a burst from dialect and typed-up voice notes
- C. Agents will like working with the assistant
- D. The model returns its answer in a valid format

#### [day2#lab-2-4] A thin prototype on three cases

Lab 2.4 · 25 min

Build a thin prototype with a coding agent from the supplied specification, run it on three cases, role-play a short user session with a partner from a persona card and write a go, change or stop finding. AI-full.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_4_thin_prototype.ipynb)

- [ ] Name the riskiest assumption and its test (4 min)
- [ ] Brief the coding agent and build (9 min)
- [ ] Run the three cases (5 min)
- [ ] Role-play the user session with a partner (3 min)
- [ ] Write the finding and commit (4 min)
- [ ] ✱ Stretch: Run the six seed cases and report the pass rate by language

#### [day2#day-2-recap] A document to build from, and one honest experiment

*Day 2 recap*

- **The specification.** Users including the affected, non-goals, limits, open questions with owners.
- **Cases and results.** Criteria as cases a baseline fails; results for every segment.
- **The finding.** Change: a dialect voice note of a burst was read as medium.

#### [day2#tomorrow-decide] Decide, communicate and hand over

*Tomorrow · Day 3*

Which decisions need care, what the assistant is worth, one page for the director, and what the new owners need. You end by choosing your capstone.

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
- **Session 4 · Hand-over**: A system is handed over when its new owners can run it, check it and switch it off, and know what its evidence covers

#### [day3#review-day-2] What can she report?

*Review of Day 2*

**Question:** The engineer's prototype failed the dialect case. She rewrote the instructions four times while looking at the three cases. Now all three pass. What can she report?

- A. Go: the riskiest assumption held
- B. The leak-report assistant now reads dialect with full accuracy
- C. It passes three cases it was tuned on; a finding needs cases it has not seen
- D. Stop: a prototype that needed tuning has failed

### Session 1: Minimum viable decisions

#### [day3#s1] Minimum viable decisions

*Session 1*

- Tell a reversible decision from an irreversible one, and name who decides each
- Backtest a proposed system on past work, using only what was known then, and choose go, narrow or stop
- Write a decision record with options and a trigger to revisit

Course map: Day 3 of 3, session 1 of 4

#### [day3#not-all-decisions-equal] How long do you give each of these decisions?

*Two decisions this morning*

- **Which model the prototype calls.** **Five minutes.** Change it next week if the cases say so.
- **Sending unmasked reports abroad.** **As long as its owner needs.** What has left cannot be recalled.

> The cost of being wrong sets the care.

#### [day3#three-tests-of-reversibility] Three questions tell the kind of decision

*Which kind is it?*

| Question | Reversible | Irreversible |
| --- | --- | --- |
| What does undoing it cost? | Hours or days | Months, a contract, or impossible |
| Who is affected meanwhile? | Nobody outside the team | Customers, staff, others |
| Would you find out? | Yes: a test fails | Late, or after harm |

> One "irreversible" answer is enough.

#### [day3#five-decisions-sorted] Which of these may you take today, alone?

*Five decisions*

| Decision | Kind | Who decides |
| --- | --- | --- |
| Which hosted model the assistant calls | reversible | the engineer |
| The words that make a report escalate | reversible | the field supervisor |
| Unmasked text to a model outside the Kingdom | irreversible | the data owner |
| Closing duplicate tickets with no person | irreversible | the director |
| Three new fields in the ticket record | irreversible | the applications team lead |

#### [day3#buy-reversibility] Good design turns irreversible choices into reversible ones

*Design for changing your mind*

- **One function for the model:** the provider becomes a setting
- **Lists and rules in files**
- **A proposal beside the form,** until a pilot, a short trial on real reports, has earned the vendor change
- **A switch** that turns severity proposals off

> A minimum viable decision: the smallest commitment that teaches you the next thing.

#### [day3#replay-before-pilot] What can we learn before the assistant meets a live call?

*Before the pilot*

- Run it on finished work and compare it with what people did: a backtest
- October's 1,200 reports are finished but set our threshold. A real backtest uses months that set nothing
- Use a masked copy, with the data owner's yes, then delete it

#### [day3#known-at-the-time] Same reports, same rule, two runs. Why is the second much better?

*What the replay reads*

- **148** right links to a ticket for the same leak, first run
- **272** right links, second run

The second run could also read tickets opened **after** the report arrived.

> Give the system only what was known at that moment.

#### [day3#people-are-not-the-key] The assistant agrees with the agents on 853 of 1,200 reports. Good or bad?

*What to compare with*

- We cannot tell. The agents marked only 114 of 304 high reports as high
- Read the 347 disagreements against the supervisor's label
- It backs the assistant in 225, the agents in 122

Simulated scores, drawn from the supervisor's label: this shows how to run a backtest, not how good an assistant is.

#### [day3#quality-time-cost] Go, narrow or stop?

*Three comparisons*

| October's reports | Agents | Assistant, replayed |
| --- | --- | --- |
| **Quality:** high marked high · false highs | 114 of 304 · 52 | 289 of 304 · 124 |
| **Time:** severe leaks not marked high | 52, median wait 15.2 h | high for 51 |
| The same, without mixed text and voice notes | 43 | high for 42 |
| **Cost:** wasted, cause flagged · useful, flagged | not recorded | 153 of 272 · 57 of 589 |

Simulated scores. The waits are what happened, not time saved.

> **The rule, set before the run:** 95% of high reports found, and the label backs the assistant more often than the agent. Which groups of reports pass?

#### [day3#decide-at-the-right-time] Decide late enough to know, and early enough to still have the choice

*When to decide*

1. **Now** What must we learn first?
2. **Backtest** October's reports
3. **Pilot** Eight weeks, live
4. **Decision** Taken by its owner

- Today, name the **decider** and the **evidence they will want**
- Without an owner, whoever acts first decides

#### [day3#decision-record-anatomy] A decision record says why the system is the way it is

*Half a page*

1. **Context:** the facts that force the decision
2. **Options:** two or more, with cost and risk
3. **Decision:** what we do, and who decided
4. **Consequences:** what gets harder, what reversing would cost
5. **Revisit when:** the measured event that reopens it

- **From the reference record.** "The mask test finds any readable number, ... or an internal model passes 80% of the evaluation cases."

#### [day3#check-which-record] Which decision gets a record today?

*Checkpoint*

**Question:** Which of these four open decisions deserves a written record with a named decider?

- A. Whether masked report text may go to a model hosted outside the Kingdom
- B. Which free hosted model the prototype calls this week
- C. How the instruction that asks for a severity is worded
- D. What the function in the prototype file is called

#### [day3#lab-3-1] Five decisions, a backtest, one record

Lab 3.1 · 25 min

Sort five design decisions and name who decides each, replay the assistant on October's finished reports, choose go, narrow or stop, and write the decision record for what the pilot covers.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb)

- [ ] Sort the five decisions and name who decides (6 min)
- [ ] Choose what the replay may read (6 min)
- [ ] Compare, read three disagreements, choose go, narrow or stop (6 min)
- [ ] Write the record: what the pilot covers (6 min)
- [ ] Save the record (1 min)
- [ ] ✱ Stretch: Write the record of the decision you would refuse to take alone

### Session 2: The value case

#### [day3#s2] The value case

*Session 2*

- Compute the cost per successful task
- Give ranges and a break-even point instead of one number
- Decide whether to proceed, with the assumptions stated

Course map: Day 3 of 3, session 2 of 4

#### [day3#what-finance-asks] "Is it worth it?" takes four numbers, not one

*The question from finance*

- **Cost per successful task.** What one useful result costs
- **Net value, with a range.** What a month returns, low to high
- **Break-even.** The volume at which it pays
- **What it depends on.** The inputs that move the answer

#### [day3#cost-per-successful-task] Divide the month's cost by the tasks that succeeded, not by the reports

*The unit that matters*

**SAR 20.67** per successful task in the base case, our best estimate of every input

- **Cost:** 1,303 reports at SAR 0.303 each, plus SAR 19,000 fixed
- **Successes:** 72% of reports, 938 a month, accepted unchanged and right
- A proposal the agent corrects costs the same and produces nothing

#### [day3#where-the-cost-is] Where does the money go for one report?

*Reading the cost*

| Item | Value |
| --- | --- |
| The model's price | SAR 0.003 |
| The agent's review | SAR 0.30 |
| Running the system (fixed) | SAR 14.58 |

Base case. Fixed: SAR 19,000 a month over 1,303 reports.

> The price everybody argues about is the smallest cost.

#### [day3#benefit-per-task] Only successes earn the benefit

*The other side*

| Part | Per report, base case | Measured by anybody? |
| --- | --- | --- |
| Wasted trips avoided | 0.227 wasted trips × 72% success × 45% addressable × SAR 280 | only the 0.227 |
| Agent minutes saved | 72% success × 1.0 minute × SAR 0.90 | only the SAR 0.90 |
| **Benefit per report** | **SAR 21.24** |  |

Addressable: the cause is flagged before a crew leaves.

#### [day3#ranges-not-points] One number hides what you do not know; three show it

*Ranges instead of point estimates*

| Case | Reports a month | Success rate | Monthly net |
| --- | --- | --- | --- |
| Base | 1,303 | 72% | SAR 8,283 |
| Low | 1,108 | 55% | SAR -23,587 |
| High | 1,694 | 85% | SAR 60,934 |

#### [day3#break-even-and-simulation] How many reports does it need, and how sure are we?

*Two more readings*

- **Break-even volume:** 907 reports a month; the utility has 1,303
- **Break-even success rate:** 50%; the base case assumes 72%
- **Payback** of the SAR 160,000 one-off cost: 19.3 months

- **5,000 simulated cases.** The net is positive in **82%**; nine in ten fall between SAR -5,072 and 19,674.

#### [day3#what-it-depends-on] Which input moves the answer most?

*What to measure next*

| Item | Value |
| --- | --- |
| Addressable share | 20,870 |
| Fixed monthly cost | 18,000 |
| Cost of a crew trip | 15,333 |
| Reports a month | 12,270 |
| Success rate | 11,532 |
| Minutes saved | 1,435 |
| Review seconds | 586 |

Sensitivity: the change in monthly net (SAR) when one input moves from low to high.

#### [day3#proceed-pilot-stop] The value case ends in a decision

*What you recommend*

- **Proceed.** Build it and roll it out. **Not here:** the low case loses money.
- **Stop.** Spend nothing more. **Not here:** most simulated cases are positive.
- **Pilot.** Pay to learn what is uncertain. **Here:** eight weeks that measure the two main inputs.

> **Stop line,** the result that ends it: after 8 weeks, under 60% of proposals accepted unchanged and right.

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

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb)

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

Course map: Day 3 of 3, session 3 of 4

#### [day3#answer-first] You found it in one order; a leader needs it in another

*The order of the page*

- **The order you lived it.** Memo, interviews, specification, prototype, value case, recommendation.
- **The order she reads it.** The recommendation. The ask. What works. What does not. What happens next. The method only if she asks.

#### [day3#works-does-not-ask] An update says what works, what does not, and what you need

*The three parts*

- **What works.** Three points at most, each with a number and a source.
- **What does not.** The failed test and the uncertainty, in the same type size.
- **The ask.** One decision for her to take.

#### [day3#the-ask] What is missing from this ask?

*The third part*

"We would like your support to continue exploring this promising direction."

Prompt for From the reference update:

```text
Approve SAR 60,000 and 8 weeks
for a pilot on one shift, owned by the applications team,
and agree now that we stop if agents accept fewer than 60% of proposals unchanged and right.
```

Amount and duration · Scope and owner · Stop line

> A good ask is a decision she can take today, and knows how to end.

#### [day3#say-what-it-cannot-do] State the limits yourself, before somebody promises them away

*Saying what the system cannot do*

- "It read a burst described in dialect in a voice note as medium."
- "The assistant cannot decide alone. It does not reply to customers, close tickets or send crews."
- "It cannot run on real reports yet: where the model may run is the data owner's decision."
- "The value is uncertain: in the low case it loses SAR 23,587 a month."

#### [day3#plain-words] Write in the words of the reader's job

*The reader's words*

| You would say | She needs to read |
| --- | --- |
| 67% pass rate on the evaluation set | 2 of 3 test cases passed; the one that failed matters most |
| Human in the loop with a confidence threshold | An agent confirms every proposal before a ticket is saved |
| 82% of simulated draws have a positive net | Across what we do not yet know, it pays in about four cases out of five |

#### [day3#numbers-they-can-trace] Every number on the page is one the reader could trace

*Numbers*

- Use the evidence pack, the approved numbers with their sources, never memory
- Give a count with its whole: "272 of 861", not "about a third"

- **What the lab does.** It looks up every number on your page. One it cannot find is a typing error or an invention.

#### [day3#check-opening-line] Which opening line?

*Checkpoint*

**Question:** The engineer's one-page update to the director starts with one sentence. Which should it be?

- A. Over three days we interviewed staff, mapped the workflow and built a prototype.
- B. Run an eight-week pilot of the leak-report assistant as a triage aid for your agents, not as a chatbot for customers.
- C. The assistant reached 67% accuracy on the evaluation set with a free hosted model.
- D. Unfortunately the chatbot you asked for is not feasible.

#### [day3#lab-3-3] One page for the director

Lab 3.3 · 25 min

Write a one-page update for the utility's director stating what works, what does not and the ask, with every number traced to the evidence pack.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb)

- [ ] Read the evidence pack (3 min)
- [ ] Headline and ask (6 min)
- [ ] What works, with numbers (6 min)
- [ ] What does not, and what it cannot do (6 min)
- [ ] Trace the numbers and save (4 min)
- [ ] ✱ Stretch: Write the three questions the finance lead will ask, with your answers

### Session 4: Hand-over

#### [day3#s4] Hand-over

*Session 4*

- Write runbook entries with a trigger, a first action and an owner inside the receiving team
- State the intended use and what the evidence does not cover, and agree output format changes with the systems that read it
- Write exit criteria and state when a person must review

Course map: Day 3 of 3, session 4 of 4

#### [day3#handed-over-means] A system is handed over when its new owners can run it, check it and switch it off without you

*What hand-over means*

- **Run it.** A runbook: what to do when something goes wrong, and who does it.
- **Check it.** The evaluation set and a weekly review: is it still good enough?
- **Switch it off.** Exit criteria, the results that end it, and a form that works without it.

#### [day3#runbook-entry] A runbook entry is read during a shift, by somebody who did not build the system

*Two entries*

| When this happens | First action | Owner | Escalate to |
| --- | --- | --- | --- |
| Agents correct the severity on more than a third of dialect reports in a week | Switch severity proposals off for dialect and voice notes; keep the others on | Call-centre agent | Field supervisor |
| The model's access key appears in a screenshot in a chat group | Revoke the key and issue a new one within the hour | Applications team lead | Data owner |

> The first action is something to do, not something to study.

#### [day3#evaluation-set-is-an-asset] The evaluation set is run on every change and grows with every surprise

*After hand-over*

1. **A change** A new model version, instruction or escalation word
2. **Run the set** Every escalation passes; 80% overall; no language below 70%
3. **A surprise** A wrong proposal becomes a new case, with its reason

#### [day3#owners-in-the-receiving-team] Every asset has one named owner who stays

*Ownership*

| Asset | Owner |
| --- | --- |
| Evaluation set | Field supervisor |
| Instructions, escalation list, runbook, access key, link to the work-order system | Applications team lead |
| Weekly quality review | Call-centre agent |
| Classification register entry | Data owner |

#### [day3#exit-criteria] Agree on the results that pause or end the system before anybody has something to defend

*Switching it off*

- **Pause** severity proposals if agents correct more than 33% of them on dialect or voice-note reports in any 1 week
- **Switch off** if fewer than 60% of proposals are accepted unchanged and right over 4 consecutive weeks
- **Switch off at once** if 1 wrong duplicate link leaves a severe leak without a crew

#### [day3#when-a-person-reviews] Say when a person must look, in words an agent on shift can apply

*Human review*

- Every proposal, before the ticket is saved
- Every report that mentions danger: the supervisor, day and night
- Every proposed duplicate link for a report marked high

- **A confirmation is not a review.** In yesterday's session the agent confirmed a proposal in seconds, without checking it.

> **So also:** a weekly sample of 20 accepted proposals.

#### [day3#intended-use-and-evidence] What is the assistant for, and what has been tested?

*The last page of the pack*

| In the pack | For the assistant |
| --- | --- |
| Intended use | Proposals that an agent confirms, for leak reports in four kinds of text |
| Scope of evidence | 1,200 October reports, the evaluation cases, one user session |
| Not covered | Use without an agent; voice notes from another transcription service; replies to customers |
| Before any new use | Run the evaluation set on the new reports, and update this section |

#### [day3#format-change-with-readers] We rename one value in the output and in the cases, and every case still passes. What breaks?

*Changing the output*

Severity `none` becomes `no_crew`.

**The weekly report's count drops to zero.** The output is an interface: other systems read it.

1. **List the readers** The ticket form, the medium queue, the weekly report
2. **Announce, then run both** A version field; old and new values for two weeks
3. **Retire the old** Once each reader's owner confirms

#### [day3#check-who-owns-the-set] Who owns the evaluation set?

*Checkpoint*

**Question:** The pilot is over and the engineer leaves next week. Who should own the assistant's evaluation set?

- A. The engineer, who wrote the cases and knows them best
- B. The model provider, who knows when the model changes
- C. The field supervisor, who decides what the expected record of a case is
- D. Nobody: the cases served the prototype and are finished

#### [day3#lab-3-4] Runbook, owners, exit criteria

Lab 3.4 · 25 min

Draft the runbook, owners and exit criteria for the supplied prototype, state when a person must review its output, then choose the capstone engagement.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb)

- [ ] Read the incidents and the team (3 min)
- [ ] Runbook entries (8 min)
- [ ] Owners (4 min)
- [ ] Exit criteria and human review (6 min)
- [ ] Choose the capstone engagement and save (4 min)
- [ ] ✱ Stretch: Plan a one-hour training session for the agents

#### [day3#day-3-recap] A decision, a number with its range, a page and a pack

*Day 3 recap*

- **Decisions.** Take the reversible ones; record the others with their decider. Backtest before a pilot.
- **Value.** Cost per successful task, a range, a break-even, the inputs that matter.
- **Leaders.** The recommendation first; the failure and the limits stated; one ask.
- **Hand-over.** A runbook, owners who stay, exit criteria, the scope of evidence.

#### [day3#tomorrow-capstone] Bring a recommendation you would sign

*Tomorrow · Capstone*

Ten minutes to recommend, five to answer: the ask, the problem, what you tested, the value case, limits and owners. Rehearse once aloud with a timer.

The repository's structure is in `labs/capstone/README.md`.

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

- **Specification.** Problem, users, non-goals, constraints, criteria someone can run, and ten cases or more.
- **Prototype.** The riskiest assumption, the cases it ran on, a role-played user session, the finding as it went.
- **Value model.** Cost per successful task, ranges, a break-even point, a decision.
- **Hand-over pack.** Runbook, owners, exit criteria, when a person reviews.

> **The case** is the leak-report assistant taken further, one of the two supplied briefs, or a case of your own that the trainer approved. No real personal data and no secret in the repository.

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
