# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 1.3 · The leak-report workflow and its exceptions
#
# Day 1 · Session 3 (Workflows and their exceptions) · 25 min.
#
# You turn one page of observation notes into a workflow map: steps, who does each, in which system, and where
# the work changes hands. Then you measure, in four weeks of reports, how often the work leaves the happy path.
# Last you mark where an AI assistant could help, where it could harm, and who would be harmed by a wrong triage.
#
# **AI policy: AI-off.**
#
# **Reference state.** `data/observation_notes.md`, `data/reports.csv` (1,200 reports), `data/reference/numbers.json`.
# Nothing from labs 1.1 and 1.2.
#
# **Tasks**
# - [ ] 1 · Read the observation notes (4')
# - [ ] 2 · List the steps, actors and hand-offs (7')
# - [ ] 3 · Measure five exceptions in the reports (6')
# - [ ] 4 · Mark help and harm, and who is harmed (6')
# - [ ] 5 · Save the map (2')
# - [ ] ✱ Stretch · Draw the map in a diagram tool and add the night shift

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-311.git"
    if not Path("/content/ae-311").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-311"], check=True)
    os.chdir("/content/ae-311/labs")
else:
    while not Path("water_utility.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import water_utility as U

# %% [markdown]
# ## 1 · The observation notes (4')

# %%
print(U.text("observation_notes.md"))
rows = U.reports()
print(len(rows), "reports; columns:", ", ".join(rows[0]))

# %% [markdown]
# ## 2 · Steps, actors and hand-offs (7')
#
# ✏️ **Exercise** · Return the workflow as a list of steps, in order. Each step: `id` (W1, W2 ...), `actor`
# (customer, agent, supervisor, crew, clerk), `action` (a verb and an object), `system` (where it is recorded, or
# "none") and `to` (the actor who receives the work next; the same actor when it does not change hands).

# %%
def workflow() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"id": "W1", "actor": "customer", "action": "reports a leak by phone, WhatsApp text, voice note or app form", "system": "none", "to": "agent"},
        {"id": "W2", "actor": "agent", "action": "finds the customer's account", "system": "customer system", "to": "agent"},
        {"id": "W3", "actor": "agent", "action": "opens a ticket: category, severity, free-text location", "system": "work-order system", "to": "supervisor"},
        {"id": "W4", "actor": "agent", "action": "types up voice notes at the end of the shift", "system": "work-order system", "to": "supervisor"},
        {"id": "W5", "actor": "supervisor", "action": "calls customers back, drops duplicates and non-leaks, changes priorities", "system": "work-order system", "to": "supervisor"},
        {"id": "W6", "actor": "supervisor", "action": "sends crews by severity, then by age of ticket", "system": "work-order system", "to": "crew"},
        {"id": "W7", "actor": "crew", "action": "drives to the location and repairs, or finds nothing to repair", "system": "paper form", "to": "clerk"},
        {"id": "W8", "actor": "clerk", "action": "closes the ticket the next day; the customer gets a text message", "system": "work-order system", "to": "customer"},
    ]
    # END SOLUTION


# %%
try:
    steps = workflow()
except NotImplementedError:
    steps = U.reference("d13_workflow")
U.keep("d13_workflow", steps)
U.table(steps, ["id", "actor", "action", "system", "to"], width=70)
actors = " ".join(s["actor"].lower() for s in steps)
handoffs = [s for s in steps if s["to"].lower() != s["actor"].lower()]
U.check(len(steps) >= 7 and len({s["id"] for s in steps}) == len(steps), "seven steps or more, each with its own id")
U.check(all(a in actors for a in ("customer", "agent", "supervisor", "crew")), "customer, agent, supervisor and crew all act")
U.check(len(handoffs) >= 4, f"at least four hand-offs ({len(handoffs)} found): work waits where it changes hands")

# %% [markdown]
# ## 3 · Measure five exceptions (6')
#
# The notes describe what should happen and mention what else happens. The reports say how often. Columns you
# need: `duplicate_of` (empty when the report is the first of its leak), `true_category`, `location_quality`
# (`precise`, `landmark`, `none`), `channel`, `dispatched` and `hours_to_dispatch`.
#
# ✏️ **Exercise** · Return five numbers: the share of reports (in percent, one decimal) that repeat an open leak,
# that are not a leak, that are on the owner's side of the meter, that have no location at all; and the gap in
# hours between the median wait of voice notes and of all other reports (dispatched reports only).
# `U.pct(part, whole)` and `U.median(values)` do the rounding.

# %%
def exception_rates(rows: list[dict]) -> dict:
    # BEGIN SOLUTION
    n = len(rows)
    sent = [r for r in rows if r["dispatched"]]
    voice = U.median(r["hours_to_dispatch"] for r in sent if r["channel"] == "whatsapp_voice")
    other = U.median(r["hours_to_dispatch"] for r in sent if r["channel"] != "whatsapp_voice")
    return {
        "duplicate_pct": U.pct(sum(bool(r["duplicate_of"]) for r in rows), n),
        "not_a_leak_pct": U.pct(sum(r["true_category"] == "not_a_leak" for r in rows), n),
        "customer_side_pct": U.pct(sum(r["true_category"] == "customer_side" for r in rows), n),
        "no_location_pct": U.pct(sum(r["location_quality"] == "none" for r in rows), n),
        "voice_wait_gap_hours": round(voice - other, 1),
    }
    # END SOLUTION


# %%
N = U.reference("numbers")
EXPECTED = {"duplicate_pct": N["duplicate_pct"], "not_a_leak_pct": N["not_a_leak_pct"], "customer_side_pct": N["customer_side_pct"],
            "no_location_pct": N["no_location_pct"], "voice_wait_gap_hours": round(N["voice_wait_median"] - N["other_wait_median"], 1)}
try:
    rates = exception_rates(rows)
except NotImplementedError:
    rates = EXPECTED
for k, v in rates.items():
    print(f"{k:22} {v}")
U.check(all(abs(rates[k] - EXPECTED[k]) <= 0.15 for k in EXPECTED), "the five exception rates match the reports")

# %% [markdown]
# **Look at** two more numbers the generator kept for you. Compare each with what the agent and the supervisor told you.

# %%
print(f"Crew trips: {N['dispatches']}; trips that fixed nothing: {N['wasted']} ({N['wasted_pct']}%)")
print(f"  duplicates {N['wasted_duplicate']}, not found {N['wasted_wrong_address']}, not the utility's {N['wasted_not_ours']}")
print(f"Tickets marked medium: {N['medium_pct']}%")
print(f"Truly severe leaks not marked high: {N['under_triaged_pct']}%; "
      f"median wait {N['wait_high_marked_other']} h against {N['wait_high_marked_high']} h when marked high")
print(f"Voice notes in dialect: {N['voice_dialect_pct']}%")

# %% [markdown]
# ## 4 · Help, harm, and who is harmed (6')
#
# For each place where an assistant could act, ask two questions. If it is right, what does it save, and for
# whom? If it is wrong, who pays, and would anybody notice?
#
# ✏️ **Exercise** · Return at least four marks, two of each kind. `step`: an id from your map. `kind`: `help` or
# `harm`. `why`: one line. `who_harmed`: for a harm, the people who pay for a wrong output.

# %%
def marks() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"step": "W3", "kind": "help", "why": "Show the agent an open ticket for the same leak before a new one is opened", "who_harmed": ""},
        {"step": "W3", "kind": "help", "why": "Turn a landmark into a structured location, or ask for one while the caller is still on the line", "who_harmed": ""},
        {"step": "W4", "kind": "help", "why": "Transcribe voice notes as they arrive, so that they stop waiting for the end of the shift", "who_harmed": ""},
        {"step": "W3", "kind": "harm", "why": "A proposed severity that is wrong for dialect or voice reports sends the crew late",
         "who_harmed": "Households that report in dialect or by voice note, many of them older people in the southern districts"},
        {"step": "W5", "kind": "harm", "why": "A wrong duplicate link drops a real leak from the supervisor's list",
         "who_harmed": "The household whose leak is linked to another ticket, and the neighbours when the road is damaged"},
        {"step": "W6", "kind": "harm", "why": "An assistant that dispatches by itself removes the morning call-backs that stop wasted trips",
         "who_harmed": "Customers with severe leaks who wait while crews drive to non-leaks"},
    ]
    # END SOLUTION


# %%
try:
    marked = marks()
except NotImplementedError:
    marked = U.reference("d13_marks")
U.keep("d13_marks", marked)
ids = {s["id"] for s in steps}
harms = [m for m in marked if m["kind"] == "harm"]
U.table(marked, ["step", "kind", "why"], width=95)
U.check(all(m["step"] in ids for m in marked), "every mark sits on a step of your map")
U.check(sum(m["kind"] == "help" for m in marked) >= 2 and len(harms) >= 2, "at least two helps and two harms")
U.check(all(len(m["who_harmed"].split()) >= 3 for m in harms), "every harm names who is harmed")
U.check(any(U.has_any(m["who_harmed"] + m["why"], "dialect", "voice") for m in harms),
        "one harm names the households that report in dialect or by voice")

# %% [markdown]
# ## 5 · Save the map (2')

# %%
lines = ["# The leak-report workflow at the utility", "", "| Step | Actor | Action | System | Hands over to |", "|---|---|---|---|---|"]
lines += [f"| {s['id']} | {s['actor']} | {s['action']} | {s['system']} | {s['to'] if s['to'] != s['actor'] else ''} |" for s in steps]
lines += ["", "## Exceptions, four weeks", ""] + [f"- {k}: {v}" for k, v in rates.items()]
lines += ["", "## Where an assistant could help or harm", ""]
lines += [f"- {m['step']} · {m['kind']}: {m['why']}" + (f" Harmed: {m['who_harmed']}." if m["who_harmed"] else "") for m in marked]
U.save("workflow_map.md", "\n".join(lines) + "\n")

# %% [markdown]
# ## ✱ Stretch · Draw it
#
# Draw the saved table in a diagram tool (Excalidraw or bpmn.io, for example): one lane per actor, one box per
# step, an arrow for every hand-off. Then add what the notes say about the night: which step has nobody in it?
#
# ## Checkpoint
#
# 1. Which exception is the largest, and which step creates it?
#    <details><summary>Answer</summary>Duplicates, about a quarter of the reports. Step W3 creates them: every report
#    becomes a ticket, and the agent cannot search open tickets by street.</details>
# 2. The supervisor's call-backs are in no written procedure. Why must they be on the map?
#    <details><summary>Answer</summary>They are the control that stops wasted trips today. A design that speeds up intake
#    and skips them makes things worse.</details>
# 3. Who is harmed by a wrong severity, and why would nobody notice?
#    <details><summary>Answer</summary>Households whose reports the system reads worst: dialect and voice. Their tickets
#    already wait longest, so one more late crew looks normal.</details>
#
# **Carry forward.** `out/workflow_map.md`. Lab 1.4 starts from `data/candidates.json` and the reference numbers.
