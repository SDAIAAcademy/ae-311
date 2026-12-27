---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.6.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/index.html"
---

# Shaping the Build: Product Sense and Delivery Practice

تحديد ما يُبنى: حسّ المنتج وممارسات التسليم

AI Engineering Track · 3 teaching days + capstone day · 21 hours · Level 300

Decide what to build before building it: discover, specify, test the riskiest assumption, cost it and hand it over

Participants practise the engineer's part in deciding what to build. In a role-played engagement with a fictional regional water utility that asks for an AI assistant for leak reports, they interview call-centre and field staff about what happened last week, map the workflow and its exceptions, choose and reject use cases, write the specification as the main deliverable with acceptance criteria as evaluation cases and results reported for every segment, test the riskiest assumption with a thin prototype built with a coding agent, backtest the assistant on finished reports, cost the value case, brief the utility's leadership and hand over a system the utility's own team can run.

**Who it is for:** Practitioners. Engineers who have completed the level 200 set or can show equivalent work: a deployed model or language model application they built and can explain.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A regional water utility in three cities.** A fictional regional water utility in three cities, whose director asks for an AI chatbot for leak reports. Participants work the engagement as its AI engineer on a request memo, two staff with scripted histories of last week, 1,200 synthetic leak reports in Arabic and English, a workflow with exceptions, three candidate use cases, a specification with evaluation cases, a thin prototype, a value case with ranges and a hand-over pack. All data is synthetic and generated with a fixed seed.

## The course

### Day 1: Discover

Slides: https://sdaiaacademy.github.io/ae-311/slides/day1.md

- **Session 1: The engineer's job before code**
  - Separate the request, the claims and the assumptions in a memo
  - Name the four risks of a product idea
  - Choose which assumption to test first and who can test it
  - [Lab 1.1: Hidden assumptions in the request memo](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_1_request_memo.ipynb)
- **Session 2: Interviews about past behaviour**
  - Ask about a specific past event instead of a wish
  - Recognise a leading question and a pitch
  - Record facts, numbers and quotes that contradict the request
  - [Lab 1.2: Two interviews about last week](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_2_interviews.ipynb)
- **Session 3: Workflows and their exceptions**
  - Map a workflow as steps, actors, systems and hand-offs
  - Measure how often each exception happens
  - Mark where AI could help or harm, and who is harmed
  - [Lab 1.3: The leak-report workflow and its exceptions](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_3_workflow_map.ipynb)
- **Session 4: Choosing the problem**
  - Score use cases on value, feasibility, data and risk
  - Reject a use case in writing, with evidence
  - State the problem in one paragraph that differs from the request where the evidence does
  - [Lab 1.4: Three candidates, one rejected](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_4_use_cases.ipynb)

### Day 2: Specify and test

Slides: https://sdaiaacademy.github.io/ae-311/slides/day2.md

- **Session 1: Specification as the deliverable**
  - State the problem and the users of a use case
  - Write non-goals that remove work and risk
  - Write constraints that can be measured
  - [Lab 2.1: Problem, users, non-goals, constraints](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_1_specification.ipynb)
- **Session 2: Acceptance criteria as evaluation cases**
  - Turn an acceptance criterion into cases with expected results
  - Cover Arabic, English, mixed text and escalations
  - Show that the case set fails a trivial baseline
  - [Lab 2.2: Ten cases in Arabic and English](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_2_evaluation_cases.ipynb)
- **Session 3: Measurable criteria and honest results**
  - Write a criterion as an instrument, a threshold and the data, for predictive and generative outputs
  - Report the overall figure and every segment that misses its target, in counts a non-specialist can repeat
  - Put requirements that cannot all be met to their owners as one decision, and agree an error allowance
  - [Lab 2.3: Results the owners can act on](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_3_criteria_results.ipynb)
- **Session 4: Prototype the riskiest assumption**
  - Name the riskiest assumption and the result that would refute it
  - Brief a coding agent to build one thin path
  - Report a go, change or stop finding from cases and a user session
  - [Lab 2.4: A thin prototype on three cases](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_4_thin_prototype.ipynb)

### Day 3: Decide, communicate and hand over

Slides: https://sdaiaacademy.github.io/ae-311/slides/day3.md

- **Session 1: Minimum viable decisions**
  - Tell a reversible decision from an irreversible one, and name who decides each
  - Backtest a proposed system on past work, using only what was known then, and choose go, narrow or stop
  - Write a decision record with options and a trigger to revisit
  - [Lab 3.1: Five decisions, a backtest, one record](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb)
- **Session 2: The value case**
  - Compute the cost per successful task
  - Give ranges and a break-even point instead of one number
  - Decide whether to proceed, with the assumptions stated
  - [Lab 3.2: The value case with ranges](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb)
- **Session 3: Talking to leaders**
  - Lead with the recommendation and the ask
  - Say plainly what the system cannot do
  - Use only numbers a reader can trace
  - [Lab 3.3: One page for the director](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb)
- **Session 4: Hand-over**
  - Write runbook entries with a trigger, a first action and an owner inside the receiving team
  - State the intended use and what the evidence does not cover, and agree output format changes with the systems that read it
  - Write exit criteria and state when a person must review
  - [Lab 3.4: Runbook, owners, exit criteria](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb)

### Capstone: Capstone project presentations

Slides: https://sdaiaacademy.github.io/ae-311/slides/capstone.md

## Capstone

A specification, prototype repository, value model and hand-over package for the utility case or a similar case the participant brings, presented as a ten-minute recommendation to a role-played leadership panel with questions

**What you submit:** A link to a public GitHub repository holding the specification with its evaluation cases, the prototype, the value model and the hand-over pack; no real personal data and no secret in it

**Rubric:**

- Problem framing: 20%
- Specification and evaluation cases: 25%
- Prototype evidence: 15%
- Value case: 20%
- Hand-over: 20%

## Outcomes

- **LO1** Analyse a requested AI use case through interviews about past behaviour and a workflow map, and restate the problem where the evidence differs from the request, given the utility's request memo and two role-played staff interviews (Applied) Evidence: interview notes, a workflow map with exceptions and a one-paragraph problem statement
- **LO2** Draft a specification with users, non-goals, constraints and acceptance criteria that name an instrument, a threshold and the data, written as evaluation cases and reported for every segment, given the chosen use case and a stand-in model's scores (Applied) Evidence: a specification another engineer can build from, with at least ten Arabic and English evaluation cases including escalations, results for every segment that misses, and requirements that cannot all be met put to their owners
- **LO3** Test the riskiest assumption with a thin prototype and role-played user sessions, given a coding agent, a free model and the evaluation cases (Applied) Evidence: a prototype repository, session notes and a go, change or stop finding
- **LO4** Build a value case with cost per successful task, ranges for uncertain inputs and a break-even point, and decide whether to proceed, given the utility's report volumes, staff costs and model prices (Performance) Evidence: a value model and a decision with its stated assumptions
- **LO5** Deliver a recommendation and a hand-over package to non-technical leadership and the receiving team, given a ten-minute slot before a role-played leadership panel (Performance) Evidence: a hand-over pack with runbook, evaluation set, owners and exit criteria, and answers to the panel's questions

## Tools

- **Coding agent:** OpenCode, goose, any commercial coding agent the data rules allow
- **Language model access:** a locally served open-weight model, any commercial API
- **Workflow mapping:** Excalidraw, bpmn.io
- **Value modelling:** a spreadsheet, a Python notebook
- **Specifications and decision records:** Markdown files in the repository, any team wiki

## Prerequisites

- AE-203 Building Applications on Language Models
- AE-204 Software Engineering and Integration for AI Services
- AE-207 Responsible and Secure AI Engineering Practice
- Has built and demonstrated a working language model application
- Writes a short technical document for a non-technical reader

## Sources

### Discovery and interviews

- [Rob Fitzpatrick: The Mom Test](https://www.momtestbook.com/)
- [Nielsen Norman Group: Interviewing Users](https://www.nngroup.com/articles/interviewing-users/)
- [Teresa Torres: Why You Are Asking the Wrong Customer Interview Questions](https://www.producttalk.org/2021/08/customer-interview-questions/)

### Criteria, decisions and hand-over

- [Google for Developers: accuracy, recall, precision and related metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
- [Mitchell et al.: Model Cards for Model Reporting (2019)](https://arxiv.org/abs/1810.03993)
- [Michael Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/)
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/)
- [Google SRE Book: Emergency Response](https://sre.google/sre-book/emergency-response/)
- [NIST AI Risk Management Framework: Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [scikit-learn: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)

### Tools

- [OpenCode: documentation](https://opencode.ai/docs/)
- [goose: documentation](https://goose-docs.ai/)
- [Excalidraw](https://excalidraw.com/)
- [bpmn.io](https://bpmn.io/)
- [OpenRouter: free models](https://openrouter.ai/models?max_price=0)
- [OpenRouter: rate limits](https://openrouter.ai/docs/api-reference/limits)
- [uv](https://docs.astral.sh/uv/)

### National references

- [SDAIA: AI Adoption Framework](https://sdaia.gov.sa/en/SDAIA/about/Files/AIAdoptionFramework.pdf)
- [NDMO: Data Classification Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [SDAIA: Generative AI Guideline for Government](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [SDAIA: Principles of AI Ethics](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)

---

SDAIA Academy · AI Engineering Track · Shaping the Build: Product Sense and Delivery Practice

Course version 2027.6.0 · engine 1.1.3 · built 2026-12-27 · commit 0288d6c
