# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 3.1 · Five decisions, a backtest, one record
#
# Day 3 · Session 1 (Minimum viable decisions) · 25 min.
#
# Five design decisions are waiting on the leak-report assistant. You sort them by what it costs to be wrong and
# name who decides each. Then you prepare a sixth: which reports the pilot covers. Before anybody meets the assistant on a
# live call, you run it on October's finished reports, compare it with what the agents did, choose go, narrow
# or stop, and write the decision record for the director.
#
# **AI policy.** An assistant may review your record. The decision and its reasons are yours.
#
# **Reference state.** `data/decisions.json`, `data/reports.csv`, `data/replay.csv` (written by `prepare_replay.py`),
# `templates/decision_record_template.md`. Nothing from Day 2, and no model is called.
#
# **Read this before any number.** The assistant's severity scores are **simulated**, and they were drawn from the
# field supervisor's label. Agreement with that label is built in. This lab shows how to run a backtest, not how
# good an assistant is.
#
# **Tasks**
# - [ ] 1 · Sort the five decisions and name who decides (6')
# - [ ] 2 · Choose what the replay may read (6')
# - [ ] 3 · Compare, read three disagreements, choose go, narrow or stop (6')
# - [ ] 4 · Write the record: what the pilot covers (6')
# - [ ] 5 · Save the record (1')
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
# ## 1 · Sort the five decisions (6')

# %%
decisions = U.js("decisions")
for d in decisions:
    print(f"{d['id']} · {d['title']}\n      {d['context']}\n")

# %% [markdown]
# **Reversible**: you can change your mind later for hours or days of work, and nobody outside the team is
# affected meanwhile. **Irreversible**: undoing it costs months or a contract, or cannot be done, or somebody is
# harmed before you find out. The test is the cost of being wrong, not how hard the decision feels.
#
# ✏️ **Exercise** · For each decision return `type` (`reversible` or `irreversible`) and `decider`: one of
# `engineer`, `field supervisor`, `data owner`, `director`, `applications team lead`. Copy this and fill it in:
#
# ```python
# return {
#     "DD1": {"type": "", "decider": ""},
#     "DD2": {"type": "", "decider": ""},
#     "DD3": {"type": "", "decider": ""},
#     "DD4": {"type": "", "decider": ""},
#     "DD5": {"type": "", "decider": ""},
# }
# ```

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
# ## 2 · Choose what the replay may read (6')
#
# A sixth decision is coming: which reports should the pilot cover? A **backtest** gives evidence before any live report is touched:
# run the assistant on finished work and compare it with what people did. It is fair only if the assistant reads
# what was known **when the report arrived**. The other columns are for the comparison afterwards.
#
# The slides settled one item: tickets opened after the report are out.
#
# ✏️ **Exercise** · Decide on these ten. Return the items the assistant may read. Leave out everything that was written
# later, and the decision you want to compare it with.

# %%
ITEMS = {
    "text": "what the customer said, as typed by the agent",
    "channel": "phone, messaging app, voice note, app form",
    "district": "where the report comes from",
    "day and hour": "when the report arrived",
    "tickets open then": "tickets opened before this report and not yet closed",
    "agent_severity": "the severity the agent chose",
    "true_severity": "the field supervisor's label, given afterwards",
    "duplicate_of": "the earlier report of the same leak, settled afterwards",
    "dispatch_outcome": "what the crew found",
    "hours_to_dispatch": "how long the crew took to leave",
}
for k, v in ITEMS.items():
    print(f"{k:22} {v}")


def known_then() -> list[str]:
    # BEGIN SOLUTION
    return ["text", "channel", "district", "day and hour", "tickets open then"]
    # END SOLUTION


# %%
try:
    known = known_then()
except NotImplementedError:
    known = U.reference("d31_known")
U.keep("d31_known", known)
U.check(set(known) <= set(ITEMS), "every item is on the list")
U.check(not {"true_severity", "duplicate_of", "dispatch_outcome", "hours_to_dispatch"} & set(known),
        "nothing on your list was written after the report arrived")
U.check("agent_severity" not in known, "the agent's choice is not an input: it is what you compare with")
U.check({"text", "district", "tickets open then"} <= set(known), "the text, the district and the tickets open at that moment are there")

rows = U.replay()
n = lambda test, among: sum(1 for r in among if test(r))
print(f"\n{len(rows):,} October reports, two runs of the rule that links a report to a ticket for the same leak:")
for name, k in (("tickets open then only", "link"), ("with tickets opened later", "link_with_later")):
    print(f"  {name:26} {n(lambda r: r[k + '_right'], rows)} right links, {n(lambda r: r[k] and not r[k + '_right'], rows)} wrong")

# %% [markdown]
# **Look at** the two runs from the slides, now with their wrong links. The second one looks far better, and nobody could
# have had it: at the moment of the call those tickets did not exist. When a replay looks too good, first ask what it was allowed to read.
#
# ## 3 · Compare, read three disagreements, choose (6')
#
# The rule comes before the result. There are four groups: standard Arabic, English and dialect without their voice
# notes, and one for mixed text and every voice note. For each group, the assistant proposes a severity in the pilot only if:
#
# 1. it marks at least 95 of every 100 high reports as high (the target of AC3), and
# 2. where it disagrees with the agent, the supervisor's label backs the assistant more often than the agent.
#
# **Go**: every group passes. **Narrow**: some groups pass; the pilot covers those. **Stop**: none does.
#
# There are three columns, never two. The agents' choices are not the right answers: they mark most tickets medium.
# First read three disagreements **before** you see the label.

# %%
READ = {"R-0092": "", "R-0009": "",
        "R-0060": "A pipe has burst and water has been running down the street since the morning, at the roundabout in D-02"}
by_id = {r["report_id"]: r for r in rows}
word = lambda high: "high" if high else "not high"
for i, english in READ.items():
    r = by_id[i]
    print(f"{i} [{r['channel']}] {U.mask(r['text'])}" + (f"\n       ({english})" if english else ""))
    print(f"       agent: {word(r['agent_high'])} ({r['agent_severity']}) · assistant: {word(r['assistant_high'])}\n")

# %% [markdown]
# ✏️ **Exercise** · For each of the three, who read the severity better: `"agent"` or `"assistant"`?

# %%
def who_was_right() -> dict:
    # BEGIN SOLUTION
    return {"R-0092": "assistant",   # a burst main marked medium
            "R-0009": "agent",       # a steady leak at the kerb, not a burst
            "R-0060": "agent"}       # a burst in a dialect voice note, read as not high
    # END SOLUTION


# %%
try:
    reading = who_was_right()
except NotImplementedError:
    reading = U.reference("d31_reading")
U.keep("d31_reading", reading)
U.check(set(reading) == set(READ) and set(reading.values()) <= {"agent", "assistant"}, "an answer for each of the three")
for i, answer in reading.items():
    r = by_id[i]
    print(f"{i}: you say {answer:9} · the supervisor's label ({word(r['label_high'])}) backs the {'assistant' if r['assistant_high'] == r['label_high'] else 'agent'}")

# %%
high = [r for r in rows if r["label_high"]]
wasted = [r for r in rows if (r["dispatch_outcome"] or "").startswith("wasted")]
useful = [r for r in rows if r["dispatch_outcome"] == "repaired"]
missed = [r for r in high if not r["duplicate_of"] and r["dispatched"] and not r["agent_high"]]   # first report of a severe leak
narrower = [r for r in missed if r["group"] != U.GROUPS[3]]
N = U.reference("numbers")
caught = lambda among: f"{n(lambda r: r['assistant_high'], among)} of {len(among)}"
flags = n(lambda r: r["cause_flagged"], wasted)
print("Simulated scores: this shows how to run a backtest, not how good an assistant is.\n")
U.table([
    {"October reports": "QUALITY  high reports marked high", "agents in October": f"{n(lambda r: r['agent_high'], high)} of {len(high)}",
     "assistant, replayed": caught(high)},
    {"October reports": "         marked high, not high", "agents in October": n(lambda r: r["agent_high"] and not r["label_high"], rows),
     "assistant, replayed": n(lambda r: r["assistant_high"] and not r["label_high"], rows)},
    {"October reports": "TIME     severe leaks agents did not mark high", "agents in October": f"{len(missed)}, median wait {N['wait_high_marked_other']} h",
     "assistant, replayed": f"high for {caught(missed)}"},
    {"October reports": "         the same, without mixed text and voice", "agents in October": len(narrower),
     "assistant, replayed": f"high for {caught(narrower)}"},
    {"October reports": "COST     wasted trips with the cause flagged", "agents in October": "not recorded",
     "assistant, replayed": f"{flags} of {len(wasted)} ({U.pct(flags, len(wasted)):.0f}%)"},
    {"October reports": "         useful trips flagged as well", "agents in October": "not recorded",
     "assistant, replayed": f"{n(lambda r: r['flagged'], useful)} of {len(useful)}"},
], width=60)
print(f"\nSevere leaks that agents did mark high waited a median of {N['wait_high_marked_high']} h. The waits are what happened, not time the assistant would save.")

# %%
table, passes = [], {}
for g in U.GROUPS:
    part = [r for r in rows if r["group"] == g]
    hi, dis = [r for r in part if r["label_high"]], [r for r in part if r["agent_high"] != r["assistant_high"]]
    found, backed = n(lambda r: r["assistant_high"], hi), n(lambda r: r["assistant_high"] == r["label_high"], dis)
    passes[g] = found / len(hi) >= 0.95 and backed > len(dis) - backed
    table.append({"group": g, "reports": len(part), "high marked high": f"{found} of {len(hi)} ({U.pct(found, len(hi))}%)",
                  "disagreements": len(dis), "label backs assistant": backed, "both rules": "met" if passes[g] else "NOT met"})
U.table(table)
dis = [r for r in rows if r["agent_high"] != r["assistant_high"]]
print(f"\nAll groups: the assistant agrees with the agents on {len(rows) - len(dis)} of {len(rows):,}. "
      f"In the {len(dis)} disagreements the label backs the assistant {n(lambda r: r['assistant_high'] == r['label_high'], dis)} times.")

# %% [markdown]
# ✏️ **Exercise** · Apply the rule. Return `decision` (`"go"`, `"narrow"` or `"stop"`) and `out`, the groups of the table
# that get no severity proposal in the pilot (an empty list for go).

# %%
def choice() -> dict:
    # BEGIN SOLUTION
    return {"decision": "narrow", "out": ["mixed text or voice note"]}
    # END SOLUTION


# %%
try:
    ch = choice()
except NotImplementedError:
    ch = U.reference("d31_choice")
U.keep("d31_choice", ch)
print(ch["decision"].upper(), "· no severity proposal for:", ", ".join(ch["out"]) or "nobody left out")
U.check(set(ch["out"]) == {g for g, ok in passes.items() if not ok}, "the groups left out are the ones that do not meet both rules")
U.check(ch["decision"] == ("go" if all(passes.values()) else "narrow" if any(passes.values()) else "stop"), "the decision follows the rule written before the result")

# %% [markdown]
# **Three limits to write down.**
#
# - **October was already used.** Lab 2.3 chose the threshold of 0.45, and proposed this same narrower scope, on these
#   1,200 reports. A real backtest runs on months that set nothing.
# - **October is one month.** Its last week holds a burst with 31 reports, and nothing in it shows the summer peak.
# - **Nobody met the assistant.** The replay cannot show whether agents accept a proposal or whether a crew would
#   have left earlier. That is what the pilot is for, so the share of wasted trips flagged is a ceiling.
#
# And one about privacy: finished reports are still personal data. Work on a masked copy, with the data owner's agreement, and
# delete it afterwards. The mask misses names, so say who may read the reports.
#
# ## 4 · Write the record: what the pilot covers (6')
#
# A decision record is half a page that a newcomer can read in a year and understand why the system is the way
# it is. This decision needs one: a proposal on a live call reaches a household before anyone can undo it. The context and one option are supplied.
#
# ✏️ **Exercise** · Return the rest: `option` (a second option, with its `cost` and `risk`), `decision`,
# `consequences` (what gets harder, and what reversing would cost) and `revisit_when` (a measured event, not "later").
# One sentence each is enough. Copy this and fill it in:
#
# ```python
# return {
#     "option": {"option": "", "cost": "", "risk": ""},
#     "decision": "",
#     "consequences": "",
#     "revisit_when": "",
# }
# ```

# %%
hard = next(t for t in table if t["group"] == U.GROUPS[3])
SUPPLIED = {
    "id": "PS1", "title": "Which reports get a severity proposal in the pilot", "status": "proposed", "decider": "Director of customer operations",
    "context": f"A backtest replayed the assistant on {len(rows):,} October reports with simulated scores. For mixed text and voice notes it marked "
               f"{hard['high marked high']} of the high reports as high, against a target of 95%, and in {hard['disagreements']} disagreements with the agents the "
               f"supervisor's label backed it {hard['label backs assistant']} times. The other three groups met both rules. "
               "A proposal on a live call reaches a household before anyone can undo it.",
    "option": {"option": "Propose a severity for every report", "cost": "none to build",
               "risk": "wrong proposals on the reports that already wait longest"},
}


def scope_record() -> dict:
    # BEGIN SOLUTION
    return {
        "option": {"option": "Propose a severity for standard Arabic, dialect and English; send mixed text and voice notes to the supervisor without one",
                   "cost": "about 60 more reports a week for the supervisor to read", "risk": "agents forget which reports carry no proposal"},
        "decision": "Start the pilot with the second option. Location, category and link proposals stay on for every report.",
        "consequences": "The supervisor's morning gets longer. The form must show plainly when there is no severity proposal. Changing the scope later takes "
                        "hours, but a wrong proposal that a crew has already acted on cannot be undone.",
        "revisit_when": "On a month that set nothing, the assistant marks at least 95% of high mixed-text and voice reports as high, "
                        "or agents correct more than 33% of severity proposals in 1 week",
    }
    # END SOLUTION


# %%
try:
    mine = scope_record()
except NotImplementedError:
    mine = U.reference("d31_scope")
U.keep("d31_scope", mine)
rec = {**SUPPLIED, **mine, "options": [SUPPLIED["option"], mine["option"]]}
for k in ("title", "status", "decider", "context", "decision", "consequences", "revisit_when"):
    print(f"{k.upper()}: {rec[k]}\n")
print("OPTIONS:", *(f"\n- {o['option']}\n    cost: {o['cost']}\n    risk: {o['risk']}" for o in rec["options"]), "\n")
U.check(all(o.get("option") and o.get("cost") and o.get("risk") for o in rec["options"]) and rec["options"][0]["option"] != rec["options"][1]["option"],
        "two different options, each with its cost and its risk")
U.check(U.words(rec["decision"]) >= 8, "the decision says what the pilot does")
U.check(U.has_any(rec["consequences"], "undo", "undone", "revers", "cannot", "impossible", "hours", "months"), "the consequences say what reversing would cost")
U.check(bool(U.numbers_in(rec["revisit_when"])), "the trigger to revisit is a measured event, with a number")

# %% [markdown]
# ## 5 · Save the record (1')

# %%
def as_markdown(rec: dict, number: str) -> str:
    md = [f"# Decision record {number} · {rec['title']}", "", f"Status: {rec['status']}   Decider: {rec['decider']}", "", "## Context", "", rec["context"], "",
          "## Options", "", "| Option | Cost | Risk |", "|---|---|---|"] + [f"| {o['option']} | {o['cost']} | {o['risk']} |" for o in rec["options"]]
    md += ["", "## Decision", "", rec["decision"], "", "## Consequences", "", rec["consequences"], "", "## Revisit when", "", rec["revisit_when"]]
    return "\n".join(md) + "\n"


U.save("decisions/DR-001.md", as_markdown(rec, "001"))

# %% [markdown]
# ## ✱ Stretch · The decision you would refuse to take alone
#
# DD3: sending report text to a model outside the utility. Write the whole record this time, with the context and at least two
# options: `id`, `title`, `status`, `decider`, `context`, `options`, `decision`, `consequences` and `revisit_when`.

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


try:
    dd3 = U.keep("d31_record", decision_record())
    U.check(not U.has_any(dd3["decider"], "engineer"), "the decider is not the engineer")
    U.check(len(dd3["options"]) >= 2 and bool(U.numbers_in(dd3["revisit_when"])), "at least two options, and a trigger with a number")
    U.save("decisions/DR-002.md", as_markdown(dd3, "002"))
except NotImplementedError:
    print("stretch not done; a reference record is in data/reference/d31_record.json")

# %% [markdown]
# ## Checkpoint
#
# 1. Which of the five can be decided this afternoon without a meeting?
#    <details><summary>Answer</summary>DD1 by you, and DD2 by the field supervisor. Changing either costs hours and a rerun of the evaluation cases.</details>
# 2. Why is adding three fields to a ticket record (DD5) irreversible, when it is only a schema change?
#    <details><summary>Answer</summary>It is a four-month change request to a vendor, and every screen and report depends on
#    it afterwards. Reversibility is about cost, not about technical possibility.</details>
# 3. The assistant agrees with the agents on 853 of 1,200 reports. Why is that number no measure of its quality?
#    <details><summary>Answer</summary>The agents' choices are past decisions, and many were wrong: they marked 114 of 304 high
#    reports as high. Read the disagreements, and settle each with a label that was given independently of both.</details>
# 4. What does "revisit when" protect against?
#    <details><summary>Answer</summary>A decision that outlives its reasons. The trigger says which measurement reopens it, so
#    that nobody has to win an argument to do so.</details>
#
# **Carry forward.** `out/decisions/DR-001.md`. It belongs in the capstone repository under `decisions/`.
