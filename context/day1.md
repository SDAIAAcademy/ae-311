---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.1.0"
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
