<!-- academy:title -->
# Shaping the Build: Product Sense and Delivery Practice

تحديد ما يُبنى: حسّ المنتج وممارسات التسليم

AI Engineering Track · SDAIA Academy · AE-311 · Level 300

Decide what to build before building it: discover, specify, test the riskiest assumption, cost it and hand it over

Participants practise the engineer's part in deciding what to build. In a role-played engagement with a fictional regional water utility that asks for an AI assistant for leak reports, they interview call-centre and field staff about what happened last week, map the workflow and its exceptions, choose and reject use cases, write the specification as the main deliverable with acceptance criteria as evaluation cases and results reported for every segment, test the riskiest assumption with a thin prototype built with a coding agent, backtest the assistant on finished reports, cost the value case, brief the utility's leadership and hand over a system the utility's own team can run.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ae-311/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Analyse a requested AI use case through interviews about past behaviour and a workflow map, and restate the problem where the evidence differs from the request, given the utility's request memo and two role-played staff interviews | Applied | interview notes, a workflow map with exceptions and a one-paragraph problem statement |
| LO2 | Draft a specification with users, non-goals, constraints and acceptance criteria that name an instrument, a threshold and the data, written as evaluation cases and reported for every segment, given the chosen use case and a stand-in model's scores | Applied | a specification another engineer can build from, with at least ten Arabic and English evaluation cases including escalations, results for every segment that misses, and requirements that cannot all be met put to their owners |
| LO3 | Test the riskiest assumption with a thin prototype and role-played user sessions, given a coding agent, a free model and the evaluation cases | Applied | a prototype repository, session notes and a go, change or stop finding |
| LO4 | Build a value case with cost per successful task, ranges for uncertain inputs and a break-even point, and decide whether to proceed, given the utility's report volumes, staff costs and model prices | Performance | a value model and a decision with its stated assumptions |
| LO5 | Deliver a recommendation and a hand-over package to non-technical leadership and the receiving team, given a ten-minute slot before a role-played leadership panel | Performance | a hand-over pack with runbook, evaluation set, owners and exit criteria, and answers to the panel's questions |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Discover | The engineer's job before code; Interviews about past behaviour; Workflows and their exceptions; Choosing the problem | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Specify and test | Specification as the deliverable; Acceptance criteria as evaluation cases; Measurable criteria and honest results; Prototype the riskiest assumption | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Decide, communicate and hand over | Minimum viable decisions; The value case; Talking to leaders; Hand-over | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

The case organisation is a fictional regional water utility in three cities. Its director of customer operations asks for an AI chatbot for leak reports, and the participant is the AI engineer sent to build it.

The engagement runs on one set of synthetic material, generated with a fixed seed by `labs/prepare_data.py`: a request memo with nine hidden assumptions; a call-centre agent and a field supervisor with scripted histories of last week; 1,200 leak reports over four weeks in Arabic (dialect and standard), English and mixed text; observation notes of the workflow; three candidate use cases; acceptance criteria and seed evaluation cases; a data inventory; five design decisions; the inputs of a value case; and a list of incidents for the runbook. Problems are planted in the memo and in the data, and each is found by a named lab. No report, name, number or address belongs to a real person or place.

The roles: the director of customer operations (the sponsor), a call-centre agent, the field supervisor, the finance lead, the data owner (also the data protection officer), the lead of the applications team that receives the system, and the AI engineer (the participant's role).

## How the course is organised

- **Pre-work** (guided, about five hours with the follow-up): `labs/prework/README.md`. Read the case brief, run the setup check, install one coding agent, prepare one past project to describe.
- **Three teaching days** of four sessions. Each session is about 25 minutes of concepts, one checkpoint and a 25-minute lab. Every lab starts from supplied files and leaves a document: an assumption list, interview notes, a workflow map, a selection record, specification sections, evaluation cases, a results report, a prototype finding, a decision record, a value model, a one-page update, a hand-over pack.
- **A capstone day**: the package and a ten-minute recommendation to a role-played leadership panel, followed by five minutes of questions.
- **A follow-up task**, tracked for three weeks after the course: `labs/follow_up.md`.

**AI policy.** AI-off for the interviews and the first problem statement (all of Day 1). AI-tutor while drafting the specification on Day 2: the assistant questions gaps and does not write. AI-full for the prototype, which the participant explains and defends.

**Assessment.** The capstone package on the five-criterion rubric, 75%; the live recommendation and questions, 25%. Passing needs 70% overall and at least 60% on the capstone rubric. Interview notes and prototype commits are time-stamped during the course.

**Models.** Only two labs call a language model (the tutor of lab 2.1 and the prototype of lab 2.4): a free hosted open-weight model through one function, with a scripted stand-in when no key is set. Nothing runs a model on a laptop.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Hidden assumptions in the request memo | [`D1_1_request_memo.ipynb`](labs/D1_1_request_memo.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_1_request_memo.ipynb) |
| 1.2 | Day 1 · Session 2 | Two interviews about last week | [`D1_2_interviews.ipynb`](labs/D1_2_interviews.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_2_interviews.ipynb) |
| 1.3 | Day 1 · Session 3 | The leak-report workflow and its exceptions | [`D1_3_workflow_map.ipynb`](labs/D1_3_workflow_map.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_3_workflow_map.ipynb) |
| 1.4 | Day 1 · Session 4 | Three candidates, one rejected | [`D1_4_use_cases.ipynb`](labs/D1_4_use_cases.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_4_use_cases.ipynb) |
| 2.1 | Day 2 · Session 1 | Problem, users, non-goals, constraints | [`D2_1_specification.ipynb`](labs/D2_1_specification.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_1_specification.ipynb) |
| 2.2 | Day 2 · Session 2 | Ten cases in Arabic and English | [`D2_2_evaluation_cases.ipynb`](labs/D2_2_evaluation_cases.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_2_evaluation_cases.ipynb) |
| 2.3 | Day 2 · Session 3 | Results the owners can act on | [`D2_3_criteria_results.ipynb`](labs/D2_3_criteria_results.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_3_criteria_results.ipynb) |
| 2.4 | Day 2 · Session 4 | A thin prototype on three cases | [`D2_4_thin_prototype.ipynb`](labs/D2_4_thin_prototype.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_4_thin_prototype.ipynb) |
| 3.1 | Day 3 · Session 1 | Five decisions, a backtest, one record | [`D3_1_decisions.ipynb`](labs/D3_1_decisions.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb) |
| 3.2 | Day 3 · Session 2 | The value case with ranges | [`D3_2_value_case.ipynb`](labs/D3_2_value_case.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb) |
| 3.3 | Day 3 · Session 3 | One page for the director | [`D3_3_leader_update.ipynb`](labs/D3_3_leader_update.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb) |
| 3.4 | Day 3 · Session 4 | Runbook, owners, exit criteria | [`D3_4_handover.ipynb`](labs/D3_4_handover.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb) |
<!-- /academy:labs -->

## Capstone

A specification, prototype repository, value model and hand-over package for the utility case or a similar case the participant brings, presented as a ten-minute recommendation to a role-played leadership panel with questions

The panel plays the utility's director, finance lead and data owner. Participants take the leak-report assistant further, or one of two supplied briefs at the same utility (`labs/capstone/`), or a case of their own approved by the trainer, with synthetic data only.

| Criterion | Weight |
|---|---|
| Problem framing | 20 |
| Specification and evaluation cases | 25 |
| Prototype evidence | 15 |
| Value case | 20 |
| Hand-over | 20 |

**Submission:** A link to a public GitHub repository holding the specification with its evaluation cases, the prototype, the value model and the hand-over pack; no real personal data and no secret in it.

## Prerequisites

- AE-203 Building Applications on Language Models
- AE-204 Software Engineering and Integration for AI Services
- AE-207 Responsible and Secure AI Engineering Practice
- Has built and demonstrated a working language model application
- Writes a short technical document for a non-technical reader

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Coding agent:** OpenCode, goose, any commercial coding agent the data rules allow
- **Language model access:** a locally served open-weight model, any commercial API
- **Workflow mapping:** Excalidraw, bpmn.io
- **Value modelling:** a spreadsheet, a Python notebook
- **Specifications and decision records:** Markdown files in the repository, any team wiki
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->
