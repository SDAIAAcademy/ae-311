# Capstone

A specification, a prototype repository, a value model and a hand-over pack, recommended in ten minutes to
a role-played leadership panel (the director, the finance lead and the data owner), followed by five
minutes of questions.

## Choose the engagement

Lab 3.4 ends with this choice.

| Option | What you start from |
|---|---|
| A · The leak-report assistant, taken further | Your documents from the twelve labs, or the reference versions under `labs/data/reference/` |
| B · Meter-access appointments | `brief_meter_access.md` |
| C · Tanker-delivery requests | `brief_tanker_requests.md` |
| D · A case you bring | A request in the requester's own words, approved by the trainer. Synthetic data only: no real personal data, no confidential document, no real organisation named |

For options B and C the request and a few facts are supplied; the interviews are played by a partner from
the brief's fact sheet, and you state which numbers you assumed.

The prototype's user session is role-played too. For option A a partner plays the agent from
`labs/prototype/persona_agent.md`; for options B, C and D write a persona card of the same shape for the
person who would use your prototype (who they are, how they behave with a proposal, the rules for the
partner) and commit it beside the session notes.

## What the repository holds

```
README.md              the recommendation in half a page, and how to run the prototype
discovery/             interview notes, the workflow map, the selection record with the rejected use case
SPEC.md                problem, users, non-goals, constraints, data, criteria with results, open questions
cases.jsonl            at least ten evaluation cases in Arabic and English, with escalations
prototype/             the thin prototype, the cases it ran on, the session notes and the finding
decisions/             at least one decision record
value_model.*          a spreadsheet or a notebook: cost per successful task, ranges, break-even
update.md              one page for the director
handover/              runbook, owners, exit criteria, when a person reviews, the training plan
```

Interview notes and prototype commits carry the time stamps of the course days. The prototype may be built
with a coding agent; you explain and defend every part of it.

## How it is scored

| Criterion | Weight | Full marks look like |
|---|---|---|
| Problem framing | 20 | The problem is restated from evidence about past behaviour, with numbers, and differs from the request where the evidence does; one use case is rejected in writing |
| Specification and evaluation cases | 25 | Another engineer could build from it; non-goals and constraints are testable; ten cases or more in Arabic and English, with escalations, that a trivial baseline fails |
| Prototype evidence | 15 | The riskiest assumption is named with the result that would refute it; cases and a role-played session are reported as they went; the finding is go, change or stop |
| Value case | 20 | Cost per successful task, ranges for uncertain inputs, a break-even point, the inputs the result depends on, and a decision with its assumptions |
| Hand-over | 20 | A runbook with owners inside the receiving team, the evaluation set as an owned asset, exit criteria with numbers, and when a person must review |

## The ten minutes

1. The recommendation and the ask, in one sentence each (1 minute)
2. The problem, from evidence (2 minutes)
3. What you specified and what you tested, with the result as it was (3 minutes)
4. The value case with its range, and what the decision depends on (2 minutes)
5. What the system cannot do, who owns it, and when it is switched off (2 minutes)

Then five minutes of questions. The director asks what she is being asked to decide, the finance lead asks
about the worst case, the data owner asks what leaves the utility.
