---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.3.0"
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
