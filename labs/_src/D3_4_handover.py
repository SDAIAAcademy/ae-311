# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 3.4 · Runbook, owners, exit criteria
#
# Day 3 · Session 4 (Hand-over) · 25 min.
#
# After the pilot the AI engineer leaves and the applications team runs the leak-report assistant. You draft what they need on
# the day something goes wrong: a runbook entry for each incident, an owner inside the receiving team for every
# asset, the measured conditions under which the assistant is paused or switched off, and the situations in which a
# person must review its output. Then you choose your capstone engagement.
#
# **AI policy.** An assistant may review the draft. The owners agree to their names in person, not in a
# document.
#
# **Reference state.** `data/incidents.json` (six incidents, seven assets, the team), `prototype/` (the supplied
# prototype), `templates/handover_template.md`. Nothing from labs 3.1 to 3.3.
#
# **Tasks**
# - [ ] 1 · Read the incidents and the team (3')
# - [ ] 2 · Runbook entries (8')
# - [ ] 3 · Owners (4')
# - [ ] 4 · Exit criteria and human review (6')
# - [ ] 5 · Choose the capstone engagement and save (4')
# - [ ] ✱ Stretch · Plan a one-hour training session for the agents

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
# ## 1 · The incidents and the team (3')

# %%
pack = U.js("incidents")
for i in pack["incidents"]:
    print(i["id"], "·", i["what"])
print("\nAssets:", ", ".join(pack["assets"]))
print()
for name, role in pack["team"].items():
    print(f"{name:20} {role}")
TEAM = set(pack["team"]) - {"AI engineer"}

# %% [markdown]
# ## 2 · Runbook entries (8')
#
# A runbook entry is read by somebody who did not build the system, during a shift, with a caller waiting. It
# says what was noticed, the first thing to do (an action, not an investigation), who owns it, who is told
# next, and whether a person must now review the assistant's output until the incident is closed.
#
# ✏️ **Exercise** · Return an entry for at least four of the six incidents: `incident`, `first_action`, `owner`,
# `escalate_to` (names from the team) and `person_reviews` (True or False).

# %%
def runbook() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"incident": "I1", "first_action": "Agents carry on with the form as today; the proposal panel shows that the assistant is unavailable",
         "owner": "Applications team lead", "escalate_to": "Director of customer operations", "person_reviews": False},
        {"incident": "I2", "first_action": "Switch severity proposals off for dialect and voice-note reports; keep location and duplicate proposals on",
         "owner": "Call-centre agent", "escalate_to": "Field supervisor", "person_reviews": True},
        {"incident": "I3", "first_action": "Send a crew to the unlinked leak at once, then switch duplicate proposals off until the case is added to the evaluation set",
         "owner": "Field supervisor", "escalate_to": "Director of customer operations", "person_reviews": True},
        {"incident": "I4", "first_action": "Run the evaluation set on the new version before any switch; stay on the current version until it passes the release rule",
         "owner": "Applications team lead", "escalate_to": "Field supervisor", "person_reviews": False},
        {"incident": "I5", "first_action": "Revoke the key and issue a new one within the hour; the form works without the assistant meanwhile",
         "owner": "Applications team lead", "escalate_to": "Data owner", "person_reviews": False},
        {"incident": "I6", "first_action": "Stop sending reports to the model, delete the log entry, and add the missed pattern to the mask test",
         "owner": "Applications team lead", "escalate_to": "Data owner", "person_reviews": True},
    ]
    # END SOLUTION


# %%
try:
    rb = runbook()
except NotImplementedError:
    rb = U.reference("d34_runbook")
U.keep("d34_runbook", rb)
U.table(rb, ["incident", "owner", "escalate_to", "person_reviews", "first_action"], width=100)
ids = {i["id"] for i in pack["incidents"]}
U.check(len({e["incident"] for e in rb} & ids) >= 4, "entries for at least four of the six incidents")
U.check(all(e["owner"] in TEAM and e["escalate_to"] in TEAM for e in rb), "every owner and escalation is a person who stays: nobody hands an incident to the AI engineer")
U.check(all(e["owner"] != e["escalate_to"] for e in rb), "the escalation is a different person from the owner")
U.check(all(len(e["first_action"].split()) >= 6 for e in rb), "every first action is specific")
U.check(not any(U.has_any(e["first_action"], "investigate", "look into", "analyse", "analyze") for e in rb), "a first action is something to do, not something to study")
U.check(any(e["person_reviews"] for e in rb), "at least one incident puts a person in front of every output until it is closed")

# %% [markdown]
# ## 3 · Owners (4')
#
# Every asset needs one name in the receiving team. "The vendor", "the project" and the engineer who is leaving
# are not owners.
#
# ✏️ **Exercise** · Return one owner for each of the seven assets.

# %%
def owners() -> dict:
    # BEGIN SOLUTION
    return {
        "evaluation set": "Field supervisor",                 # he decides the expected records
        "instructions and escalation list": "Applications team lead",
        "model key and provider account": "Applications team lead",
        "link to the work-order system": "Applications team lead",
        "runbook": "Applications team lead",
        "weekly quality review": "Call-centre agent",
        "classification register entry": "Data owner",
    }
    # END SOLUTION


# %%
try:
    own = owners()
except NotImplementedError:
    own = U.reference("d34_owners")
U.keep("d34_owners", own)
for a, o in own.items():
    print(f"{a:36} {o}")
U.check(set(own) == set(pack["assets"]), "all seven assets have an owner")
U.check(all(o in TEAM for o in own.values()), "every owner is in the receiving organisation, and none is the AI engineer")
U.check(own["classification register entry"] == "Data owner", "the register entry belongs to the data owner")
U.check(own["model key and provider account"] == "Applications team lead", "the key belongs to the team that runs the system")
U.check(own["evaluation set"] in ("Field supervisor", "Applications team lead", "Call-centre agent"),
        "the evaluation set is owned by people who run or judge the work, not by finance or the sponsor")

# %% [markdown]
# ## 4 · Exit criteria and human review (6')
#
# Exit criteria are decided now, while nobody has anything to defend: the measured results at which the assistant is
# paused or switched off. Each has a number and a period. The human-review list says when a person must look at
# the output whatever the assistant proposes, in words an agent on shift can apply.
#
# ✏️ **Exercise** · Return at least three exit criteria and at least three review situations.

# %%
def exit_criteria() -> list[str]:
    # BEGIN SOLUTION
    return [
        "Pause severity proposals if agents correct more than 33% of them on dialect or voice-note reports in any 1 week",
        "Switch the assistant off if fewer than 60% of proposals are accepted unchanged and right over 4 consecutive weeks",
        "Switch the assistant off at once if 1 wrong duplicate link leaves a severe leak without a crew, until the case passes in the evaluation set",
        "Retire the assistant if the monthly net value is negative for 3 months running",
    ]
    # END SOLUTION


def human_review() -> list[str]:
    # BEGIN SOLUTION
    return [
        "Every proposal, before the ticket is saved: the agent confirms or corrects it",
        "Every report that mentions danger: the supervisor decides, day and night",
        "Every proposed duplicate link for a report marked high",
        "A sample of 20 accepted proposals each week, read by the agents' lead and the field supervisor",
    ]
    # END SOLUTION


# %%
try:
    ex, hr = exit_criteria(), human_review()
except NotImplementedError:
    ex, hr = U.reference("d34_exit"), U.reference("d34_review")
U.keep("d34_exit", ex); U.keep("d34_review", hr)
print("Exit criteria", *("\n- " + e for e in ex))
print("\nA person reviews", *("\n- " + h for h in hr))
U.check(len(ex) >= 3, "three exit criteria or more")
U.check(all(U.numbers_in(e) for e in ex), "every exit criterion has a number")
U.check(sum(U.has_any(e, "week", "month", "day", "at once") for e in ex) >= 3, "the criteria say over which period")
U.check(any(U.has_any(e, "dialect", "voice", "language") for e in ex), "one criterion watches the reports the system reads worst")
U.check(len(hr) >= 3 and any(U.has_any(h, "danger", "escalat") for h in hr), "three review situations or more, danger among them")

# %% [markdown]
# ## 5 · Choose the capstone engagement and save (4')
#
# Read `capstone/README.md`. Option A takes the assistant further; B and C are supplied briefs at the same utility; D is a case
# you bring, with synthetic data only, approved by the trainer today.
#
# ✏️ **Exercise** · Return your option and one sentence on why.

# %%
def capstone_choice() -> dict:
    # BEGIN SOLUTION
    return {"option": "A", "why": "I have the discovery and the prototype finding, and the dialect failure gives the panel a real decision to make"}
    # END SOLUTION


# %%
try:
    choice = capstone_choice()
except NotImplementedError:
    choice = {"option": "A", "why": "The reference choice: the leak-report assistant taken further, starting from the supplied documents"}
print(choice["option"], "·", choice["why"])
U.check(choice["option"] in ("A", "B", "C", "D") and len(choice["why"].split()) >= 8, "an option from A to D, with a reason")
pack_md = ["# Hand-over pack · leak-report assistant", "", "## Runbook", "", "| Incident | First action | Owner | Escalate to | A person reviews |", "|---|---|---|---|---|"]
what = {i["id"]: i["what"] for i in pack["incidents"]}
pack_md += [f"| {what[e['incident']]} | {e['first_action']} | {e['owner']} | {e['escalate_to']} | {'yes' if e['person_reviews'] else 'no'} |" for e in rb]
pack_md += ["", "## Owners", "", "| Asset | Owner |", "|---|---|"] + [f"| {a} | {o} |" for a, o in own.items()]
pack_md += ["", "## Exit criteria", ""] + ["- " + e for e in ex] + ["", "## When a person must review the output", ""] + ["- " + h for h in hr]
pack_md += ["", "## Capstone", "", f"Option {choice['option']}: {choice['why']}"]
U.save("handover.md", "\n".join(pack_md) + "\n")

# %% [markdown]
# ## ✱ Stretch · One hour of training
#
# The agents need an hour before the first shift with the assistant. What do they practise?

# %%
def training_plan() -> list[str]:
    # BEGIN SOLUTION
    return ["10 minutes: what the assistant does and the three things it never does",
            "25 minutes: twelve reports from the evaluation set on the real form, four of them with a wrong proposal to catch",
            "15 minutes: the two runbook entries in which agents act, played once each",
            "10 minutes: how to report a wrong proposal so that it becomes a case"]
    # END SOLUTION


try:
    print("\n".join("- " + t for t in training_plan()))
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why may the engineer who built the prototype not be named in the runbook?
#    <details><summary>Answer</summary>She leaves. A runbook that needs her is a system that has not been handed over.</details>
# 2. Why set exit criteria before the pilot starts?
#    <details><summary>Answer</summary>Afterwards everybody has something to defend. A line agreed in advance makes switching
#    off a result of the plan, not a defeat.</details>
# 3. Agents confirm every proposal. Why is a weekly sample of accepted proposals still reviewed?
#    <details><summary>Answer</summary>In the session of lab 2.4 the agent confirmed an easy-looking proposal without checking
#    it. A confirmation is not a review; the sample is.</details>
#
# **Carry forward.** `out/handover.md` and your capstone choice. The capstone folder is `labs/capstone/`.
