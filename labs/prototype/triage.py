"""The leak-report assistant, thin prototype: one path from a leak report to a proposed record.

The supplied reference for lab 2.4 of AE-311 (a regional water utility, synthetic). It answers one question:
does a language model read these reports well enough for an agent to accept its proposal? Nothing else is
here on purpose: no screen, no database, no link to the work-order system.

    record = triage(report, open_tickets, model)

`report` has `id` and `text`. `open_tickets` is a list of {id, district, summary, hours_open}. `model` is a
function that takes chat messages and returns text. The record has the five fields of SPEC.md, section 6,
plus `confidence`.
"""

from __future__ import annotations

import json
import re

CATEGORIES = ["burst_main", "service_pipe", "meter_leak", "customer_side", "not_a_leak"]
SEVERITIES = ["high", "medium", "low", "none"]
LOCATIONS = ["address", "landmark", "ask"]

SYSTEM = """You sort leak reports for a water utility's call-centre agents. Reports are in standard Arabic,
Gulf dialect, English, or a mix, sometimes Arabic in Latin letters. Return one JSON object and nothing else:
{"category": one of burst_main | service_pipe | meter_leak | customer_side | not_a_leak,
 "severity": one of high | medium | low | none,
 "location": one of address | landmark | ask,
 "duplicate_of": the id of an open ticket for the same leak, or null,
 "confidence": a number from 0 to 1}
Rules. high: a burst, water gushing or rising from the ground, a flooded street. customer_side (a roof tank,
pipes inside the house) and not_a_leak (no water, low pressure, a bill) have severity none. location is
address when the report holds the token [ADDRESS], landmark when it names a place, ask when it names none;
never invent a location. duplicate_of: only a ticket in the same district whose summary describes the same
leak."""

# What must never be missed is decided in code, not by the model (criterion AC5).
DANGER = ["كهرب", "شرار", "كيابل", "يهبط", "هبوط", "مصاب", "electric", "sparks", "cable", "sinking", "sinkhole", "collapsed", "injured"]

_AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
_ADDRESS = re.compile(r"\b[A-Z]{4}\d{4}\b")


def mask(text: str) -> str:
    """Replace mobile numbers, account numbers and short addresses by tokens before anything leaves."""
    text = text.translate(_AR_DIGITS)
    text = re.sub(r"(?:\+?966\s?|0)5\d(?:\s?\d){7}", "[MOBILE]", text)
    text = re.sub(r"\bACC-\d{6}\b", "[ACCOUNT]", text)
    return _ADDRESS.sub("[ADDRESS]", text)


def _escalation(why: str) -> dict:
    return {"category": "service_pipe", "severity": "high", "location": "ask", "duplicate_of": None,
            "action": "escalate", "confidence": 0.0, "note": why}


def triage(report: dict, open_tickets: list[dict], model) -> dict:
    text = report["text"]
    if any(word in text.lower() for word in DANGER):
        return _escalation("the report mentions danger")
    payload = {"id": report.get("id", ""), "report": mask(text),
               "open_tickets": [{k: t[k] for k in ("id", "district", "summary", "hours_open") if k in t} for t in open_tickets]}
    reply = model([{"role": "system", "content": SYSTEM},
                   {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}])
    found = re.search(r"\{.*\}", reply, re.S)
    try:
        out = json.loads(found.group(0)) if found else None
    except ValueError:
        out = None
    ids = [t["id"] for t in open_tickets]
    if (not isinstance(out, dict) or out.get("category") not in CATEGORIES or out.get("severity") not in SEVERITIES
            or out.get("location") not in LOCATIONS or out.get("duplicate_of") not in [None, *ids]):
        return _escalation("the model's answer could not be read")   # criterion AC8
    if _ADDRESS.search(text):
        out["location"] = "address"           # a short address is found in code, never guessed
    return {"category": out["category"], "severity": out["severity"], "location": out["location"],
            "duplicate_of": out["duplicate_of"], "action": "suggest", "confidence": float(out.get("confidence", 0.5))}
