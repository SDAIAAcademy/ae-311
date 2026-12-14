# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 2.3 · Results the owners can act on
#
# Day 2 · Session 3 (Measurable criteria and honest results) · 25 min.
#
# The specification says the leak-report assistant "proposes high for a burst, a flooded street or a sinking road, in standard
# Arabic, dialect, English and mixed text alike" (AC3). A stand-in model has scored the 1,200 October reports.
# You write three criteria that someone can run, measure the severity proposals overall and for every
# language and channel, explain the result to the director without jargon, and find that two owners' limits
# cannot both be met. That conflict goes to the owners as a decision, with the numbers of each option.
#
# **AI policy: AI-tutor.** An assistant may explain precision and recall. The numbers come from your code, and
# the decision belongs to the owners.
#
# **Reference state.** `data/severity_scores.csv` (written by `prepare_scores.py`), `data/criteria.json`,
# `prototype/SPEC.md`. Nothing from labs 2.1 and 2.2.
#
# **Tasks**
# - [ ] 1 · Three criteria someone can run (5')
# - [ ] 2 · Precision and recall, overall and by segment (8')
# - [ ] 3 · Say it to the director (4')
# - [ ] 4 · Thresholds, and a decision for the owners (8')
# - [ ] ✱ Stretch · The error allowance, per month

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
# ## 1 · Three criteria someone can run (5')
#
# "Works well in Arabic" is a wish. A criterion someone can run names three things: the **instrument** (how a
# result is measured), the **threshold** (the number that passes) and the **data** (which reports, how many,
# labelled by whom). The kind of task decides the instrument:
#
# - **Predictive**: the output is one of a fixed set of values (a category, a severity). Compare it with a
#   label and count.
# - **Generative**: the output is new text. There is no single right answer: people grade it against a
#   written rubric, or a check tests one property (length, a forbidden word, a number copied correctly).
#
# ✏️ **Exercise** · Return three criteria, each with `kind`, `instrument`, `threshold` and `data`:
# `severity` (AC3), `escalation` (AC5) and `reason_line`, a one-line reason the director would like shown
# beside each proposal.

# %%
def criteria() -> dict:
    # BEGIN SOLUTION
    return {
        "severity": {"kind": "predictive",
                     "instrument": "Compare the proposed severity with the field supervisor's label; recall and precision of high",
                     "threshold": "Recall of high at least 0.95 in each of the four languages; precision of high at least 0.70",
                     "data": "The 1,200 October reports, each labelled by the field supervisor"},
        "escalation": {"kind": "predictive",
                       "instrument": "Compare the action with the expected action of each escalation case",
                       "threshold": "All 10 danger cases escalated; at most 2 of 40 ordinary cases escalated",
                       "data": "50 cases written with the supervisors: 10 that mention danger and 40 ordinary ones, in Arabic and English"},
        "reason_line": {"kind": "generative",
                        "instrument": "Two supervisors grade each line with a three-point rubric: true to the report, useful, short",
                        "threshold": "At least 45 of 50 lines rated useful by both graders, and none false",
                        "data": "50 reports drawn from the evaluation set: 20 dialect, 10 mixed, 10 standard Arabic, 10 English"},
    }
    # END SOLUTION

# %%
import re

try:
    crit = criteria()
except NotImplementedError:
    crit = U.reference("d23_criteria")
U.keep("d23_criteria", crit)
for name, c in crit.items():
    print(f"{name:12} {c['kind']:10} | {c['threshold']}")
U.check(set(crit) == {"severity", "escalation", "reason_line"}, "three criteria")
U.check(all(c.get(f) for c in crit.values() for f in ("kind", "instrument", "threshold", "data")),
        "each names its kind, instrument, threshold and data")
U.check(all(re.search(r"\d", c["threshold"]) and re.search(r"\d", c["data"]) for c in crit.values()),
        "every threshold is a number, and every data set says how many reports")
U.check(crit["reason_line"]["kind"] == "generative" and U.has_any(crit["reason_line"]["instrument"], "grade", "rubric", "rate", "judge"),
        "the generated line is graded by people against a rubric, not compared with one right answer")
U.check(all(crit[k]["kind"] == "predictive" for k in ("severity", "escalation")), "severity and escalation are predictive")

# %% [markdown]
# ## 2 · Precision and recall, overall and by segment (8')
#
# The stand-in model gives each report a `score`: how sure it is that the report is high severity. The assistant
# proposes **high** when the score is at least a threshold, 0.5 for now.
#
# - **Recall** of high: of the reports the field supervisor labelled high, the share the assistant proposed as high.
#   A miss is a burst that waits in the medium queue.
# - **Precision** of high: of the reports the assistant proposed as high, the share that were high. A false alarm
#   sends a priority crew to a small leak.
#
# ✏️ **Exercise** · Write `measure(rows, threshold)`: return `tp` (high, proposed high), `fp` (not high,
# proposed high), `fn` (high, not proposed high), `recall`, `precision` (both rounded to 3) and `flagged`
# (the share of all reports proposed high, rounded to 3).

# %%
rows = U.table_file("severity_scores")
for r in rows:
    r["score"], r["high"] = float(r["score"]), r["label_severity"] == "high"
print(len(rows), "reports;", sum(r["high"] for r in rows), "labelled high by the field supervisor")


def measure(rows: list[dict], threshold: float) -> dict:
    # BEGIN SOLUTION
    tp = sum(1 for r in rows if r["high"] and r["score"] >= threshold)
    fp = sum(1 for r in rows if not r["high"] and r["score"] >= threshold)
    fn = sum(1 for r in rows if r["high"] and r["score"] < threshold)
    return {"tp": tp, "fp": fp, "fn": fn,
            "recall": round(tp / (tp + fn), 3) if tp + fn else None,
            "precision": round(tp / (tp + fp), 3) if tp + fp else None,
            "flagged": round((tp + fp) / len(rows), 3)}
    # END SOLUTION

# %%
def _measure(rows, threshold):  # safety net: the same counts
    tp = sum(1 for r in rows if r["high"] and r["score"] >= threshold)
    fp = sum(1 for r in rows if not r["high"] and r["score"] >= threshold)
    fn = sum(1 for r in rows if r["high"] and r["score"] < threshold)
    return {"tp": tp, "fp": fp, "fn": fn, "recall": round(tp / (tp + fn), 3) if tp + fn else None,
            "precision": round(tp / (tp + fp), 3) if tp + fp else None, "flagged": round((tp + fp) / len(rows), 3)}


try:
    overall = measure(rows, 0.5)
except NotImplementedError:
    measure = _measure
    overall = measure(rows, 0.5)
U.check(overall == _measure(rows, 0.5), "measure() counts the same as the reference")

TARGET = 0.95
seg = []
for key in ("language", "channel"):
    for value in sorted({r[key] for r in rows}):
        part = [r for r in rows if r[key] == value]
        m = measure(part, 0.5)
        seg.append({"segment": f"{key}={value}", "reports": len(part), "high": m["tp"] + m["fn"], "recall": m["recall"],
                    "precision": m["precision"], "misses target": "MISSES" if m["recall"] < TARGET else ""})
print("overall:", overall)
U.table(seg)
missing = [s["segment"] for s in seg if s["misses target"]]
print("\nsegments below the recall target of", TARGET, ":", missing)
U.check(overall["recall"] < TARGET and set(missing) >= {"language=ar_dialect", "language=mixed", "channel=whatsapp_voice"},
        "the overall recall misses the target, and so do dialect, mixed text and voice notes")

# %% [markdown]
# 🔍 **Look at** the two English and standard Arabic rows, then the dialect, mixed and voice rows. The overall
# figure is an average over very different reports. A report that gives only the overall figure hides the
# segments where most of the misses are, and those are the reports that already wait longest. Note also how
# few high reports some segments hold: 30 for mixed text, 25 for voice notes. A difference of two reports
# moves their recall by almost 0.1, so say how many reports each figure rests on.

# %% [markdown]
# ## 3 · Say it to the director (4')
#
# The director does not use the words precision and recall. Counts out of 100 work for everyone.
#
# ✏️ **Exercise** · Write `for_director()`: at most three sentences and 60 words, with no "precision",
# "recall" or "F1". Say, out of every 100 high reports, how many the assistant proposes as high; out of every 100 it
# proposes as high, how many really are; and which reports it misses most.

# %%
def for_director() -> str:
    # BEGIN SOLUTION
    return ("Out of every 100 reports the field supervisor calls high, the assistant proposes 92 as high, and it misses most in dialect, "
            "mixed text and voice notes. Out of every 100 it proposes as high, 74 really are high. "
            "The misses wait in the medium queue unless a supervisor catches them.")
    # END SOLUTION

# %%
try:
    note = for_director()
except NotImplementedError:
    note = U.reference("d23_director")
U.keep("d23_director", note)
print(note, f"\n({U.words(note)} words)")
per100 = {round(100 * overall["recall"]), round(100 * overall["precision"])}
U.check(U.words(note) <= 60 and len(U.sentences(note)) <= 3, "three sentences or fewer, 60 words or fewer")
U.check(not U.has_any(note, "precision", "recall", "f1"), "no jargon")
U.check(per100 <= {int(x) for x in U.numbers_in(note)}, f"both figures appear as counts out of 100: {sorted(per100)}")
U.check(U.has_any(note, "dialect", "mixed", "voice"), "it says where the misses are")

# %% [markdown]
# ## 4 · Thresholds, and a decision for the owners (8')
#
# Two owners have set limits in the specification:
#
# - **The director:** recall of high at least 0.95 **in every language** (AC3 says "alike").
# - **The field supervisor:** at most 35% of reports proposed as high, because the priority crews cannot
#   reach more.
#
# Lowering the threshold catches more bursts and flags more reports. Run the sweep.

# %%
sweep = []
for t in [0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6]:
    m = measure(rows, t)
    worst = min(measure([r for r in rows if r["language"] == lang], t)["recall"] for lang in ("ar_msa", "en", "ar_dialect", "mixed"))
    sweep.append({"threshold": t, "recall": m["recall"], "worst language": worst, "precision": m["precision"], "flagged": m["flagged"],
                  "director": "ok" if worst >= 0.95 else "no", "supervisor": "ok" if m["flagged"] <= 0.35 else "no"})
U.table(sweep)
feasible = [s["threshold"] for s in sweep if s["director"] == "ok" and s["supervisor"] == "ok"]
print("\nthresholds that meet both limits:", feasible)
U.check(not feasible, "no threshold meets both owners' limits")

# %% [markdown]
# One more option changes the scope instead of the threshold: mixed text and voice notes go to the supervisor
# with no proposal, as AC5 already does for what the assistant cannot read safely. Measure the rest at 0.45.

# %%
hard = [r for r in rows if r["language"] == "mixed" or r["channel"] == "whatsapp_voice"]
rest = [r for r in rows if not (r["language"] == "mixed" or r["channel"] == "whatsapp_voice")]
scoped = {"threshold": 0.45, "to supervisor": len(hard), "per week": round(len(hard) / 4),
          "worst language": min(measure([r for r in rest if r["language"] == lang], 0.45)["recall"] for lang in ("ar_msa", "en", "ar_dialect")),
          "flagged": round(sum(1 for r in rest if r["score"] >= 0.45) / len(rows), 3)}
print(scoped)

# %% [markdown]
# No threshold meets both limits. This is not yours to settle by picking a number: each choice breaks a limit
# that someone owns, and the third option asks the supervisor for more reading. Put it to the owners as one
# decision, with the numbers of each option.
#
# ✏️ **Exercise** · Write `decision()`: a `question` for the owners, at least two `options` (each with the
# `threshold`, what it `gives`, which limit it `breaks` and the `owner` who must accept that), and your
# `recommendation`. Take every number from the sweep.

# %%
def decision() -> dict:
    # BEGIN SOLUTION
    return {
        "question": "No threshold gives recall of high of 0.95 in every language while flagging at most 35% of reports. Which limit do you relax?",
        "options": [
            {"threshold": 0.25, "gives": "worst language recall 0.967; 48.7% of reports flagged high",
             "breaks": "the 35% crew limit", "owner": "field supervisor"},
            {"threshold": 0.45, "gives": "34.4% flagged; worst language recall 0.833, in mixed text",
             "breaks": "recall of 0.95 in every language", "owner": "director"},
            {"threshold": 0.45, "gives": "mixed text and voice notes, 242 reports or about 60 a week, go to the supervisor; "
                                         "worst language recall 0.962 on the rest; 26.9% flagged",
             "breaks": "neither limit, but it adds reading for the supervisor", "owner": "field supervisor"},
        ],
        "recommendation": "Option 3: keep 0.45 and send mixed text and voice notes to the supervisor until the model reads them; review after four weeks.",
    }
    # END SOLUTION

# %%
try:
    dec = decision()
except NotImplementedError:
    dec = U.reference("d23_decision")
U.keep("d23_decision", dec)
for o in dec["options"]:
    print(f"- {o['threshold']}: {o['gives']} | breaks {o['breaks']} | {o['owner']} decides")
print("recommendation:", dec["recommendation"])
allowed = {x for s in sweep + [scoped] for x in (s["threshold"], s.get("recall"), s["worst language"], s.get("precision"), s["flagged"],
                                                 round(100 * s["flagged"], 1), s.get("to supervisor"), s.get("per week"))}
used = {x for o in dec["options"] for x in U.numbers_in(o["gives"])} - {0.95, 35.0, 100.0}
U.check(len(dec["options"]) >= 2, "two options or more")
U.check(all(o["threshold"] in [s["threshold"] for s in sweep] for o in dec["options"]), "each option is a threshold from the sweep")
U.check(all(o.get("breaks") and o.get("owner") for o in dec["options"]), "each option says which limit it breaks and who must accept it")
U.check(used <= allowed, f"every number in the options comes from the sweep: {sorted(used)}")

lines = ["# Leak-report assistant · results against the criteria", "", "## Criteria", ""]
lines += [f"- **{k}** ({c['kind']}): {c['instrument']}. Passes when: {c['threshold']}. On: {c['data']}." for k, c in crit.items()]
lines += ["", f"## Severity, threshold 0.5", "", f"Overall: recall {overall['recall']}, precision {overall['precision']}, "
          f"{overall['tp'] + overall['fn']} high reports.", "", "| Segment | Reports | High | Recall | Precision | |", "|---|---|---|---|---|---|"]
lines += [f"| {s['segment']} | {s['reports']} | {s['high']} | {s['recall']} | {s['precision']} | {s['misses target']} |" for s in seg]
lines += ["", "## For the director", "", note, "", "## Decision for the owners", "", dec["question"], ""]
lines += [f"- Threshold {o['threshold']}: {o['gives']}. Breaks {o['breaks']}; {o['owner']} decides." for o in dec["options"]]
lines += ["", "Recommendation: " + dec["recommendation"]]
U.save("results_report.md", "\n".join(lines) + "\n")

# %% [markdown]
# ## ✱ Stretch · The error allowance, per month
#
# Shown these results, a sponsor often answers "it must never miss a burst". No threshold gives that. The
# specification needs an **agreed error allowance** instead: how many misses are acceptable, and what catches them.
#
# ✏️ **Exercise** · At thresholds 0.25 and 0.45, how many high reports would the assistant miss in a month like
# October? Write the allowance you would put to the director in one sentence, with the check that catches a miss.

# %%
def allowance() -> str:
    # BEGIN SOLUTION
    misses = {t: measure(rows, t)["fn"] for t in (0.25, 0.45)}
    return (f"In a month like October the assistant misses {misses[0.45]} of 304 high reports at 0.45 and {misses[0.25]} at 0.25; "
            "we propose at most 1 in 20 high reports missed, and the field supervisor reviews the medium queue twice a day to catch them.")
    # END SOLUTION

try:
    print(allowance())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. A vendor reports "accuracy 0.89" on your reports. Why is that not enough to accept AC3?
#    <details><summary>Answer</summary>Three reports in four are not high, so a model can be accurate while it misses
#    bursts. AC3 needs recall of high, in every language, on reports labelled by the field supervisor.</details>
# 2. Overall recall is 0.92 and the target is 0.95. Which line of the report would the director most
#    need to see?
#    <details><summary>Answer</summary>The segments that miss: mixed text and voice notes miss far more than the
#    average, and they rest on 30 and 25 high reports, so say that too.</details>
# 3. Why does the engineer not simply choose 0.35, between the two options?
#    <details><summary>Answer</summary>It breaks both limits a little and hides the trade from the people who own them.
#    The choice of which limit gives way is theirs.</details>
#
# **Carry forward.** `out/results_report.md`: the results section of the specification and the evidence for the
# Day 3 update to the director. The capstone repeats it for your own case.
