---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.2.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/slides/day2.html"
---

# Shaping the Build: Product Sense and Delivery Practice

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
| 5 · Data | Which data, at the level its owner set, going where? | given |
| 6 · Criteria and results | How will we know it works, and does it? | 2.2, 2.3 |
| 7 · Open questions | What do we not know, and who owns each answer? | 2.1 |

#### [day2#users-include-the-affected] The users section names people who will never see the screen

*Section 2*

| Who | Role | What they do with it, or what it does to them |
| --- | --- | --- |
| Call-centre agents | primary | See a proposal beside the ticket form; confirm or correct it |
| Field supervisor | secondary | Receives escalations at once; reads links and severities each morning |
| Households that report a leak | affected | Never see the leak-report assistant. An accepted wrong proposal decides how long they wait |
| Applications team | operates | Runs it, watches its quality, switches it off |

#### [day2#non-goals-remove-risk] A non-goal says no before anybody has to ask

*Section 3*

- Does not reply to customers, in any channel
- Does not close, merge or reprioritise a ticket by itself
- Does not send or schedule a crew
- Does not transcribe audio
- Not in this version: photos, the network map, billing questions

- **Where they come from.** The use case rejected on Day 1 (the chatbot), the harm marks on the map (dispatch with no person), and everything a reasonable reader would assume is included.

#### [day2#constraints-have-limits] A constraint has a limit and a way to measure it

*Section 4*

| A wish | A constraint | Measured by |
| --- | --- | --- |
| Fast | A proposal within 5 seconds for 95% of reports | Timing the evaluation cases |
| Works in Arabic | No language below 70% of cases passed: standard Arabic, dialect, English, mixed | Pass rate per language |
| Human in the loop | 100% of proposals confirmed by an agent before a ticket is saved | The form cannot be saved without it |

#### [day2#open-questions-have-owners] Write down what you do not know, with the person who owns the answer

*Section 7*

- **Data.** May masked report text be processed by a model hosted outside the Kingdom? **The data owner**
- **Integration.** Can the work-order system show a proposal beside the form without a vendor change request? **The applications team lead**
- **Labels.** Who labels severity for the cases, now that the ticket field cannot be trusted? **The field supervisor**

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

#### [day2#criterion-is-a-test] An acceptance criterion nobody can run is a wish

*From words to something you can run*

1. **Wish** "It understands dialect"
2. **Criterion** AC3: proposes high for a burst, in dialect as in standard Arabic
3. **Case** This voice note, this expected record, this reason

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

#### [day2#same-burst-four-ways] The same burst arrives in four forms, and the set needs all four

*Arabic and English cases*

| Form | The report |
| --- | --- |
| Standard Arabic | يوجد كسر في خط المياه الرئيسي والمياه تغمر الشارع |
| Dialect | الموية طالعة من الأرض بقوة والشارع غرقان |
| English | A water main has burst and the street is flooding |
| Mixed, Latin letters | fi maya ktheer tal3a mn el ard, el share3 gharqan |

#### [day2#escalation-cases] Some cases pass only if the system hands the report to a person

*When the right output is no proposal*

- **EC06 · must escalate.** فيه تسريب جنب عمود الكهرباء والموية واصلة للكيابل وفيه شرار Water reaching electrical cables, with sparks. Expected action: `escalate`.

- Danger: electricity, a sinking road, an injury
- A report that contradicts itself
- An answer from the model that cannot be read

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
| Instrument | How is a result measured? | Proposed severity against the field supervisor's label |
| Threshold | Which number passes? | Recall of high at least 0.95 in each language |
| Data | Which reports, how many, labelled by whom? | The 1,200 October reports, labelled by the field supervisor |

#### [day2#predictive-or-generative] A predictive output is compared with a label; a generative one is graded

*The kind of task decides the instrument*

- **Predictive.** One value from a fixed list: category, severity, escalate or not. Count agreement with a label.
- **Generative.** New text, such as a one-line reason. People grade it with a written rubric, or code checks one property.

#### [day2#precision-recall-plainly] Ask two questions about the reports the assistant calls high

*Two numbers, in plain words*

- **92 of 100** high reports that the assistant proposes as high (recall)
- **74 of 100** reports proposed as high that really are high (precision)

A miss is a burst left in the medium queue. A false alarm sends a priority crew to a small leak.

#### [day2#segments-that-miss] Report the overall figure and every segment that misses its target

*Lab 2.3 · step 2*

| Reports | High reports | Recall of high | Target 0.95 |
| --- | --- | --- | --- |
| All | 304 | 0.92 | misses |
| Standard Arabic · English | 62 · 60 | 0.98 · 0.98 | meets |
| Dialect | 152 | 0.90 | misses |
| Mixed text | 30 | 0.80 | misses |
| Voice notes, typed up | 25 | 0.76 | misses |

#### [day2#threshold-trade] Lowering the threshold catches more bursts and flags more reports

*Lab 2.3 · step 4*

| Threshold | Worst language recall | Reports flagged high |
| --- | --- | --- |
| 0.25 | 0.967 | 48.7% |
| 0.35 | 0.900 | 40.3% |
| 0.45 | 0.833 | 34.4% |
| 0.50 | 0.800 | 31.5% |

The director's limit: 0.95 in every language. The field supervisor's limit: at most 35% flagged.

#### [day2#jointly-infeasible] Put requirements that cannot all be met to their owners as one decision

*When no setting meets every limit*

| Option | Gives | Breaks | Owner |
| --- | --- | --- | --- |
| Threshold 0.25 | 0.967 in every language | 48.7% flagged | field supervisor |
| Threshold 0.45 | 34.4% flagged | 0.833 for mixed text | director |
| 0.45, mixed text and voice notes to the supervisor | 0.962 on the rest; 26.9% flagged | about 60 more reports a week to read | field supervisor |

#### [day2#agreed-error-allowance] Replace "it must never miss a burst" with an agreed error allowance

*Expectations and an allowance*

- **The expectation.** "It must never miss a burst." No threshold gives that, and no agent does either.
- **The allowance.** At most 1 high report in 20 missed, and the field supervisor reviews the medium queue twice a day.

At 0.45, October's figures give 15 missed high reports of 304: 4.9%, inside the allowance.

#### [day2#results-for-the-director] Say the result in the director's words, with counts she can repeat

*Lab 2.3 · step 3*

> **For the director.** "Out of every 100 reports the field supervisor calls high, the assistant proposes 92 as high, and it misses most in dialect, mixed text and voice notes. Out of every 100 it proposes as high, 74 really are high."

- No "precision", "recall" or "F1".
- Where it fails, not only how often.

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

#### [day2#riskiest-first] Build first whatever answers the question that could stop the project

*What to build first*

| The specification assumes | If false | Cheapest test |
| --- | --- | --- |
| A model reads severity from dialect and typed-up voice notes | Wrong proposals on the reports that wait longest | A thin prototype on a few such reports |
| The work-order system can show a proposal beside the form | Months of vendor work | A question to the applications team |
| Agents confirm a proposal in a few seconds | No time saved | A role-played session |

#### [day2#refuting-result-first] Write the result that would refute the assumption before you see any result

*Before you run anything*

- **Written before the run.** "Refuted if the dialect voice-note case gets the wrong severity, or the agent corrects 2 of the 3 proposals."
- **Decided after the run.** "Two out of three is promising for a first version." Every result looks acceptable once you have it.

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
- after: Asked what she should do when the assistant does not answer during a call.

#### [day2#go-change-stop] A prototype ends in one of three words, with its evidence

*What you report*

- **Go.** The assumption held. Test it wider before anyone calls it proven.
- **Change.** It held in part. Say what changes and what you test next.
- **Stop.** It failed in a way a change cannot repair. Stopping here is a result, and a cheap one.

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

- **The specification.** Problem, users including the affected, non-goals, constraints with limits, open questions with owners.
- **Cases and results.** Criteria as cases a baseline fails; results for every segment; a conflict put to its owners.
- **The finding.** Change: the dialect voice note of a burst was read as medium. Reported as it was.

#### [day2#tomorrow-decide] Decide, communicate and hand over

*Tomorrow · Day 3*

You sort design decisions by what they cost to reverse, cost the value case with ranges and a break-even point, write one page for the director, and draft the runbook, the owners and the exit criteria. The last lab ends with your choice of capstone engagement.
