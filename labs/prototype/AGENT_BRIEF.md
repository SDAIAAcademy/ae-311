# Brief for the coding agent (a template: lab 2.4 has you write your own)

Read `SPEC.md`, sections 6 and 8.

Build one file, `mine/triage.py`, with one function:

    triage(report: dict, open_tickets: list[dict], model) -> dict

`model` is a function that takes chat messages and returns text. Return the five fields of SPEC.md,
section 6. Mask mobile numbers, account numbers and short addresses before calling `model`. Send `model`
one user message whose content is a JSON object with `id`, `report` (the masked text) and `open_tickets`.

Out of scope: any screen, any database, any network code, any dependency outside the standard library.

Done when: the function returns a valid record for each of the three cases in `cases_three.jsonl`.
Stop there and show me the three records. Do not improve anything else.
