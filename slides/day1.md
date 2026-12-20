---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.3.1"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/slides/day1.html"
---

# Shaping the Build: Product Sense and Delivery Practice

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
