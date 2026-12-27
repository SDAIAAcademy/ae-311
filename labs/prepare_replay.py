"""Write data/replay.csv for Lab 3.1: what the assistant would have proposed for each October report.

Standard library only, no model call, no random draw, the same bytes on every run:

    uv run prepare_replay.py        (from labs/, after prepare_data.py and prepare_scores.py)

Three parts of the assistant are replayed on the 1,200 finished reports:

- severity: `proposed_high` is 1 when the score in severity_scores.csv is 0.45 or more. The scores are
  simulated, and prepare_scores.py draws each one from the field supervisor's label. So agreement with that
  label is built in: the replay shows how to run a backtest, not how good an assistant is.
- kind: the category that the keyword baseline of lab 2.2 reads in the text.
- link: the ticket a rule in code finds for the same leak: same district, opened in the last 24 hours and
  still open, with the same short address, or the same landmark and the same kind.
  `link` uses only the tickets open when the report arrived. `link_with_later` also uses the tickets opened
  in the same hour and in the 24 hours after it: the mistake that lab 3.1 is about.

The file holds report ids and proposals, no text.
"""

from __future__ import annotations

import csv
import re
from datetime import date

import water_utility as U

THRESHOLD = 0.45
WINDOW = 24   # hours
LANDMARKS = [("mosque", "المسجد"), ("supermarket", "السوبرماركت"), ("school", "المدرسة"),
             ("roundabout", "الدوار"), ("clinic", "المستوصف"), ("petrol station", "محطة البنزين")]


def landmark(text: str):
    low = text.lower()
    return next((en for en, ar in LANDMARKS if en in low or ar in text), None)


def facts(r: dict) -> dict:
    """What can be read from a report when it arrives, and when its ticket was closed."""
    t = date.fromisoformat(r["day"]).toordinal() * 24 + r["hour"]
    address = re.search(r"\b[A-Z]{4}\d{4}\b", r["text"])
    return {"id": r["report_id"], "t": t, "district": r["district"], "address": address and address.group(0),
            "landmark": landmark(r["text"]), "kind": U.rule_triage({"text": r["text"]})["category"],
            "closed": t + r["hours_to_repair"] if r["hours_to_repair"] else None}   # used only to know which tickets were open


def find_link(r: dict, tickets: list[dict], later: bool) -> str:
    found = []
    for q in tickets:
        if q["id"] == r["id"] or q["district"] != r["district"]:
            continue
        gap = r["t"] - q["t"]                     # hours between that ticket and this report
        was_open = 0 < gap <= WINDOW and (q["closed"] is None or r["t"] < q["closed"])
        if not (was_open or (later and -WINDOW <= gap <= 0)):
            continue
        same_address = bool(q["address"]) and q["address"] == r["address"]
        same_place = bool(q["landmark"]) and q["landmark"] == r["landmark"] and q["kind"] == r["kind"]
        if same_address or same_place:
            found.append((not same_address, abs(gap), q["id"]))
    return min(found)[2] if found else ""


def main():
    scores = {s["report_id"]: float(s["score"]) for s in U.table_file("severity_scores")}
    tickets = [facts(r) for r in U.reports()]
    rows = [{"report_id": r["id"], "proposed_high": int(scores[r["id"]] >= THRESHOLD), "kind": r["kind"],
             "ask_location": int(not r["address"] and not r["landmark"]),
             "link": find_link(r, tickets, later=False), "link_with_later": find_link(r, tickets, later=True)} for r in tickets]
    p = U.DATA / "replay.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    check_evidence()
    return p


def check_evidence():
    """The evidence pack (prepare_data.py) quotes two results of this replay: stop when they no longer agree."""
    rows = U.replay()
    apart = [r for r in rows if r["agent_high"] != r["assistant_high"]]
    found = {f"{sum(r['assistant_high'] == r['label_high'] for r in apart)} of {len(apart)}",
             f"{sum(r['cause_flagged'] for r in rows)} of {sum((r['dispatch_outcome'] or '').startswith('wasted') for r in rows)}"}
    quoted = {f"{e['value']} {e['unit']}" for e in U.js("evidence")["ledger"] if "lab 3.1" in e["source"]}
    if found != quoted:
        raise SystemExit(f"data/evidence.json quotes {sorted(quoted)}, the replay gives {sorted(found)}: correct prepare_data.py")


if __name__ == "__main__":
    print("wrote", main().relative_to(U.LABS).as_posix())
