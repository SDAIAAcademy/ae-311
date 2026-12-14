---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.1.0"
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
