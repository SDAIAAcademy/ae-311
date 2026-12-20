# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 3.1 · Five decisions, one record
#
# Day 3 · Session 1 (Minimum viable decisions) · 25 min.
#
# Five design decisions are waiting on the leak-report assistant. Some can be changed next week at the cost of an afternoon;
# others cannot be taken back. You sort them, name who decides each, and write a decision record for one: the
# context, the options, the decision, its consequences and the event that would reopen it.
#
# **AI policy.** An assistant may review your record. The decision and its reasons are yours.
#
# **Reference state.** `data/decisions.json`, `templates/decision_record_template.md`, `prototype/SPEC.md`.
# Nothing from Day 2.
#
# **Tasks**
# - [ ] 1 · Read the five decisions (3')
# - [ ] 2 · Sort them and name who decides (7')
# - [ ] 3 · Write the decision record (10')
# - [ ] 4 · Check the record (3')
# - [ ] 5 · Save the record (2')
# - [ ] ✱ Stretch · Write the record of the decision you would refuse to take alone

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
# ## 1 · The five decisions (3')

# %%
decisions = U.js("decisions")
for d in decisions:
    print(f"{d['id']} · {d['title']}\n      {d['context']}\n")

# %% [markdown]
# ## 2 · Sort them and name who decides (7')
#
# **Reversible**: you can change your mind later for hours or days of work, and nobody outside the team is
# affected meanwhile. **Irreversible**: undoing it costs months or a contract, or cannot be done, or somebody is
# harmed before you find out. The test is the cost of being wrong, not how hard the decision feels.
#
# ✏️ **Exercise** · For each decision return `type` (`reversible` or `irreversible`) and `decider`: one of
# `engineer`, `field supervisor`, `data owner`, `director`, `applications team lead`.

# %%
def sort_decisions() -> dict:
    # BEGIN SOLUTION
    return {
        "DD1": {"type": "reversible", "decider": "engineer"},                    # one setting, rerun the cases
        "DD2": {"type": "reversible", "decider": "field supervisor"},            # a list in a file; he knows the danger words
        "DD3": {"type": "irreversible", "decider": "data owner"},                # data that left cannot be recalled
        "DD4": {"type": "irreversible", "decider": "director"},                  # a wrongly closed ticket is a leak with no crew
        "DD5": {"type": "irreversible", "decider": "applications team lead"},    # months and a vendor contract to undo
    }
    # END SOLUTION


# %%
REF = U.reference("decisions")
DECIDERS = {"engineer", "field supervisor", "data owner", "director", "applications team lead"}
try:
    sorted_ = sort_decisions()
except NotImplementedError:
    sorted_ = U.reference("d31_sorted")
U.keep("d31_sorted", sorted_)
U.table([{"id": k, **v, "cost of reversing (reference)": REF[k]["cost"]} for k, v in sorted_.items()], width=80)
U.check(set(sorted_) == set(REF) and all(v["decider"] in DECIDERS for v in sorted_.values()), "five decisions, each with a decider from the list")
U.check(sum(sorted_[k]["type"] == REF[k]["type"] for k in REF) >= 4, "at least four of five sorted as the cost of reversing says")
U.check(sorted_["DD3"]["type"] == "irreversible", "data that has left the utility cannot be recalled: DD3 is irreversible")
U.check(all(v["decider"] != "engineer" for v in sorted_.values() if v["type"] == "irreversible"), "no irreversible decision is the engineer's alone")

# %% [markdown]
# Two of the five can be taken today and changed tomorrow: one by you, one by the field supervisor. Take them
# and move on: a reversible decision does not deserve a meeting. The other three deserve a record and a named
# decider, and none of them is you.
#
# ## 3 · Write the decision record (10')
#
# A decision record is half a page that a newcomer can read in a year and understand why the system is the way
# it is. The template is `templates/decision_record_template.md`.
#
# ✏️ **Exercise** · Choose one of the irreversible decisions and return its record: `id`, `title`, `status`,
# `decider`, `context` (the facts that force the decision), `options` (at least two, each with `option`, `cost`
# and `risk`), `decision`, `consequences` and `revisit_when` (a measured event, not "later").

# %%
def decision_record() -> dict:
    # BEGIN SOLUTION
    return {
        "id": "DD3", "title": "Report text leaves the utility only after masking, and only to a service the data owner has approved",
        "status": "proposed", "decider": "Data owner",
        "context": "Leak reports are classified Restricted and hold names, mobile numbers, accounts and short addresses. The prototype masks "
                   "numbers and addresses: in the test of 20 reports none stayed readable, and 4 reports still held a name. A hosted model "
                   "outside the Kingdom reads unmasked text better, and data sent to it cannot be recalled.",
        "options": [
            {"option": "Send unmasked text to a hosted model outside the Kingdom", "cost": "none to build", "risk": "Restricted personal data leaves and cannot be recalled"},
            {"option": "Send masked text to an approved hosted model", "cost": "the mask and its test on every release", "risk": "names survive the mask in about 1 report in 5"},
            {"option": "Serve an open-weight model inside the utility", "cost": "a server, an operator, weeks of setup", "risk": "lower quality on dialect until measured"},
        ],
        "decision": "For the pilot, masked text only, to a service the data owner approves in writing; unmasked text never leaves. "
                    "The model is called through one function, so that moving it inside the utility stays a reversible change.",
        "consequences": "Location extraction is done in code before masking. The mask test becomes a release gate. If the owner does not approve "
                        "any hosted service, the pilot waits for an internal model. Undoing a wrong choice here is impossible for data already sent.",
        "revisit_when": "The mask test finds any readable number, or names remain in more than 5% of sampled reports for 2 weeks running, "
                        "or an internal model passes 80% of the evaluation cases",
    }
    # END SOLUTION


# %% [markdown]
# ## 4 · Check the record (3')

# %%
try:
    rec = decision_record()
except NotImplementedError:
    rec = U.reference("d31_record")
U.keep("d31_record", rec)
for k in ("title", "status", "decider", "context", "decision", "consequences", "revisit_when"):
    print(f"{k.upper()}: {rec[k]}\n")
U.table(rec["options"], ["option", "cost", "risk"], width=70)
U.check(rec["id"] in REF and REF[rec["id"]]["type"] == "irreversible", "the record is about one of the irreversible decisions")
U.check(len(rec["options"]) >= 2 and all(o["cost"] and o["risk"] for o in rec["options"]), "at least two options, each with its cost and its risk")
U.check(U.words(rec["context"]) >= 25 and bool(U.numbers_in(rec["context"])), "the context gives facts, with at least one number")
U.check(not U.has_any(rec["decider"], "engineer"), "the decider is not the engineer")
U.check(U.has_any(rec["consequences"], "undo", "revers", "cannot", "impossible", "months"), "the consequences say what reversing would cost")
U.check(bool(U.numbers_in(rec["revisit_when"])), "the trigger to revisit is a measured event, with a number")

# %% [markdown]
# ## 5 · Save the record (2')

# %%
md = [f"# Decision record 001 · {rec['title']}", "", f"Status: {rec['status']}   Decider: {rec['decider']}", "", "## Context", "", rec["context"], "",
      "## Options", "", "| Option | Cost | Risk |", "|---|---|---|"] + [f"| {o['option']} | {o['cost']} | {o['risk']} |" for o in rec["options"]]
md += ["", "## Decision", "", rec["decision"], "", "## Consequences", "", rec["consequences"], "", "## Revisit when", "", rec["revisit_when"]]
U.save("decisions/DR-001.md", "\n".join(md) + "\n")

# %% [markdown]
# ## ✱ Stretch · The decision you would refuse to take alone
#
# DD4: letting the assistant close duplicate tickets by itself. Write the context and the options as you would put
# them to the director and the field supervisor, without recommending yet.

# %%
def refuse_alone() -> dict:
    # BEGIN SOLUTION
    return {"context": "About a quarter of reports repeat an open leak, and an agent confirms each link with one click. Closing them "
                       "automatically would save that click. The field supervisor has seen an automatic close hide a leak until a road sank.",
            "options": ["Keep the confirmation click", "Close automatically above a confidence the pilot has shown to be safe, with a daily sample reviewed by the supervisor"]}
    # END SOLUTION


try:
    r = refuse_alone()
    print(r["context"], *("\n- " + o for o in r["options"]))
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Which of the five can be decided this afternoon without a meeting?
#    <details><summary>Answer</summary>DD1 by you, and DD2 by the field supervisor. Changing either costs hours and a rerun of the evaluation cases.</details>
# 2. Why is adding three fields to a ticket record (DD5) irreversible, when it is only a schema change?
#    <details><summary>Answer</summary>It is a four-month change request to a vendor, and every screen and report depends on
#    it afterwards. Reversibility is about cost, not about technical possibility.</details>
# 3. What does "revisit when" protect against?
#    <details><summary>Answer</summary>A decision that outlives its reasons. The trigger says which measurement reopens it, so
#    that nobody has to win an argument to do so.</details>
#
# **Carry forward.** `out/decisions/DR-001.md`. It belongs in the capstone repository under `decisions/`.
