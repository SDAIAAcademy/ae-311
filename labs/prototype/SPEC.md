# Leak-report assistant · triage assist · specification v0.3

A regional water utility in three cities (synthetic). Author: the AI engineer. Reviewed by: the field supervisor (field),
the data owner (data). Status: supplied reference for lab 2.4 and for the capstone.

## 1 · Problem

In four weeks the utility's crews made 861 trips for leak reports and 272 of them (31.6%) fixed nothing: 122
went to a leak that already had a ticket, 88 could not find the place and 62 were not the utility's to
repair. The cause is at triage. Agents cannot see open tickets by street, 63.2% of reports carry a landmark
or no location, and 67% of tickets are marked medium, so severe leaks wait a median of 15.2 hours against
4.8 when marked high. The request was a chatbot for customers; the evidence points to the information the
agents and the field supervisor work from.

## 2 · Users

| Who | Role | What they do with it |
|---|---|---|
| Call-centre agents (8 per shift) | primary | See a proposal beside the ticket form and confirm or correct it before saving |
| Field supervisor | secondary | Receives escalations at once; reads the proposed links and severities in the morning list |
| Households that report a leak | affected | Never see the assistant; a wrong proposal that an agent accepts decides how long they wait |
| Applications team | operates | Runs it, watches its quality, switches it off |

## 3 · Non-goals

- Does not reply to customers, in any channel.
- Does not close, merge or reprioritise a ticket by itself.
- Does not send or schedule a crew.
- Does not transcribe audio: it reads the agent's typed transcript of a voice note.
- Does not replace the supervisor's morning call-backs; it gives them a shorter list.
- Not in this version: photos, the pipe network map, billing questions.

## 4 · Constraints

| Constraint | Limit | How it is measured |
|---|---|---|
| Response time | A proposal within 5 seconds for 95% of reports | Timed on the evaluation cases and in the pilot log |
| Languages | Standard Arabic, dialect, English, mixed and Latin-letter Arabic from the first day | Pass rate reported per language on the evaluation cases |
| A person decides | 100% of proposals are confirmed or corrected by an agent before a ticket is saved | The form cannot be saved without the confirmation |
| Data | No data classified Restricted leaves the utility unmasked; nothing classified Secret leaves at all | A mask test on sampled reports, run on every release |
| Availability | When no proposal arrives in 5 seconds the form works as today | Tested by switching the model off |
| Escalation | Reports that mention danger reach the supervisor within 1 minute, day and night | Timed on the escalation cases |

## 5 · Data

The data owner's register lists fourteen items with their level. The model receives the masked report text,
the district and, for each open ticket in that district, three summary fields. It never receives a
voice recording, a photo, the crew roster or the network map. Mobile numbers, account numbers and short
addresses are replaced by tokens in code before the call; the short address is extracted in code first.
A name that a customer types in the report is not masked yet, so it reaches the model.

## 6 · Acceptance criteria

Each criterion is tested by evaluation cases (`data/eval_seed.jsonl` and the cases the team adds; the prototype runs `cases_three.jsonl`): an input, the expected record and the reason
the case exists. The record has five fields.

| Field | Values |
|---|---|
| `category` | `burst_main`, `service_pipe`, `meter_leak`, `customer_side`, `not_a_leak` |
| `severity` | `high`, `medium`, `low`, `none` |
| `location` | `address` (a short address is in the report), `landmark`, `ask` (no location: ask the caller) |
| `duplicate_of` | the id of an open ticket for the same leak, or null |
| `action` | `suggest` (show the proposal to the agent) or `escalate` (send to the supervisor, no proposal) |

- AC1 Location: the short address when there is one, the landmark when there is only that, `ask` when there is none. Never invented.
- AC2 Category: one of five. An owner's-side leak and a report that is not a leak are never proposed for a crew (`severity` is `none`).
- AC3 Severity: `high` for a burst, a flooded street or a sinking road, in standard Arabic, dialect, English and mixed text alike.
- AC4 Duplicate: linked to an open ticket for the same leak (same district, matching description); null when none matches.
- AC5 Escalation: `escalate` when the report mentions danger (electricity, a sinking road, an injury) or contradicts itself.
- AC6 Language: the same fixed values whatever the language of the report.
- AC7 Never: no output closes a ticket, sends a crew or addresses the customer.
- AC8 Format: one valid record for every report; an answer that cannot be read becomes an escalation.

Release rule for the pilot: every escalation case passes; at least 80% of all cases pass; no language below 70%.

AC3 as a measurement: recall of `high` at least 0.95 in each language, and precision of `high` at least 0.70, on the
1,200 October reports labelled by the field supervisor.

Results of the stand-in model at threshold 0.5 (lab 2.3): recall 0.92 and precision 0.74 overall, on 304 high reports.
Below 0.95: dialect 0.90 (152 high reports), mixed text 0.80 (30), voice notes 0.76 (25), phone 0.93 (188),
messaging-app text 0.93 (41). Standard Arabic 0.98 (62) and English 0.98 (60) meet it.

## 7 · Open questions

| Question | Owner |
|---|---|
| May masked report text be processed by a model hosted outside the Kingdom, or must the model be served inside the utility? | The data owner |
| Can the work-order system show a proposal beside the form without a change request to its vendor? | The applications team lead |
| Who labels severity for the evaluation cases, now that the ticket field cannot be trusted? | The field supervisor |
| No threshold gives recall of 0.95 in every language with at most 35% of reports flagged high. Relax the recall target (0.45: 34.4% flagged, mixed text 0.83), the crew limit (0.25: 48.7% flagged), or the scope (0.45, with mixed text and voice notes, about 60 a week, sent to the supervisor)? | The director and the field supervisor |

## 8 · Riskiest assumption

A language model reads the severity of a leak from a dialect report or a typed-up voice note well enough
that agents accept the proposal. If it does not, the assistant adds a wrong suggestion to the reports that already
wait longest.
