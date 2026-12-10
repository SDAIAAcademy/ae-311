# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 1.4 · Three candidates, one rejected
#
# Day 1 · Session 4 (Choosing the problem) · 25 min.
#
# Three use cases are on the table: the chatbot the director asked for, a triage assist for agents and the
# supervisor, and voice-note transcription. You score each on value, feasibility, data and risk from the evidence
# of the day, reject one in writing, and write the one-paragraph problem statement that Day 2 specifies.
#
# **AI policy: AI-off.** The first problem statement is yours alone; it is assessed work.
#
# **Reference state.** `data/candidates.json`, `data/reference/numbers.json`. Nothing from labs 1.1 to 1.3.
#
# **Tasks**
# - [ ] 1 · Read the three candidates and the evidence (4')
# - [ ] 2 · Score each on four criteria (8')
# - [ ] 3 · Reject one in writing (5')
# - [ ] 4 · Write the problem statement (6')
# - [ ] 5 · Save the selection record (2')
# - [ ] ✱ Stretch · Write the sentence that would make you reopen the rejected candidate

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
    while not Path("salsabil.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import salsabil as U

# %% [markdown]
# ## 1 · The candidates and the evidence (4')

# %%
N = U.reference("numbers")
cands = U.js("candidates")
for c in cands:
    print(f"{c['id']} · {c['name']}\n   {c['what']}\n")
evidence = [
    {"candidate": "C1", "reports it touches": f"{N['chat_reach_pct']}% (WhatsApp text and app form)", "decides alone": "yes: severity and work order",
     "wasted trips it can see": "few: it opens a ticket per report, as today"},
    {"candidate": "C2", "reports it touches": "100% (after the agent types or pastes the report)", "decides alone": "no: the agent confirms",
     "wasted trips it can see": f"duplicates {N['wasted_duplicate']}, not found {N['wasted_wrong_address']}, not ours {N['wasted_not_ours']} of {N['wasted']}"},
    {"candidate": "C3", "reports it touches": f"{N['voice_pct']}% (voice notes)", "decides alone": "no",
     "wasted trips it can see": "none directly; it removes a wait"},
]
U.table(evidence, width=70)
print(f"\nPhone: {N['phone_pct']}% of reports. Tickets marked medium: {N['medium_pct']}%, so the severity field is a poor label to learn from.")
print(f"Crew trips that fixed nothing: {N['wasted']} of {N['dispatches']} ({N['wasted_pct']}%).")

# %% [markdown]
# ## 2 · Score each on four criteria (8')
#
# One to five, five is best. **Value**: how much of the measured cost it removes. **Feasibility**: can it be built
# and run with what exists. **Data**: is there data to build and test it, and may it be used. **Risk**: five is
# safest; one means a wrong output harms somebody and nobody is placed to catch it.
#
# ✏️ **Exercise** · Return a score for every candidate and criterion. Decide from the evidence table, not from
# which idea sounds most modern.

# %%
def scores() -> dict:
    # BEGIN SOLUTION
    return {
        "C1": {"value": 2, "feasibility": 2, "data": 2, "risk": 1},  # a third of reports; severity alone; labels unreliable
        "C2": {"value": 5, "feasibility": 4, "data": 3, "risk": 4},  # every report; a person confirms; labels need work
        "C3": {"value": 2, "feasibility": 4, "data": 3, "risk": 4},  # a tenth of reports; safe; audio is personal data
    }
    # END SOLUTION


# %%
REF = {"C1": {"value": 2, "feasibility": 2, "data": 2, "risk": 1}, "C2": {"value": 5, "feasibility": 4, "data": 3, "risk": 4},
       "C3": {"value": 2, "feasibility": 4, "data": 3, "risk": 4}}
try:
    sc = scores()
except NotImplementedError:
    sc = U.reference("d14_scores")
U.keep("d14_scores", sc)
U.table([{"candidate": k, **v, "total": sum(v.values())} for k, v in sc.items()])
U.check(all(1 <= v <= 5 for s in sc.values() for v in s.values()), "every score is between 1 and 5")
U.check(all(abs(sc[c][k] - REF[c][k]) <= 1 for c in REF for k in REF[c]), "every score is within one point of the evidence-based reference")
U.check(sum(sc["C2"].values()) > max(sum(sc["C1"].values()), sum(sc["C3"].values())), "C2 has the highest total")
U.check(sc["C1"]["risk"] <= 2, "C1 scores 1 or 2 on risk: it decides severity with no person placed to catch an error")

# %% [markdown]
# ## 3 · Reject one in writing (5')
#
# A rejection is a paragraph somebody can disagree with: the candidate, the evidence with its numbers, and what
# would have to change for it to come back. "Not now" without a reason is how a rejected idea returns in a month.
#
# ✏️ **Exercise** · Return the candidate you reject and why, in 40 to 120 words, with at least two numbers from the
# evidence.

# %%
def rejection() -> dict:
    # BEGIN SOLUTION
    N = U.reference("numbers")
    return {"candidate": "C1", "why": (
        f"We reject the customer chatbot for now. It would touch {N['chat_reach_pct']}% of reports, because {N['phone_pct']}% arrive by phone, "
        f"and it would open one ticket per report as today, so the {N['wasted']} crew trips that fixed nothing would remain. It would also decide "
        "the severity alone, with no person placed to catch a wrong one, and the supervisor has seen what an automatic decision can hide. "
        "It can return when triage is reliable and a person confirms every severity.")}
    # END SOLUTION


# %%
try:
    rej = rejection()
except NotImplementedError:
    rej = U.reference("d14_rejection")
U.keep("d14_rejection", rej)
print(rej["candidate"], "·", rej["why"], f"\n({U.words(rej['why'])} words)")
U.check(rej["candidate"] == "C1", "C1 is rejected: lowest reach among the two large ideas, and the only one that decides alone")
U.check(40 <= U.words(rej["why"]) <= 120, "40 to 120 words")
U.check(len(U.numbers_in(rej["why"])) >= 2 and not U.untraced(rej["why"]), "at least two numbers, all from the evidence")
U.check(U.has_any(rej["why"], "alone", "no person", "by itself", "without a person"), "names the risk: a decision with no person")

# %% [markdown]
# C3 is not rejected. It is small, safe and useful, and it can follow as a second step. Rejecting means saying
# no to the idea with the sponsor's name on it, with reasons she can check.
#
# ## 4 · The problem statement (6')
#
# One paragraph, at most 110 words: who has the problem, what it costs (a number), what causes it, and how it
# differs from what was requested. No solution in it.
#
# ✏️ **Exercise** · Return the paragraph.

# %%
def problem_statement() -> str:
    # BEGIN SOLUTION
    N = U.reference("numbers")
    return (f"In four weeks Salsabil's crews made {N['dispatches']} trips for leak reports and {N['wasted']} of them ({N['wasted_pct']}%) fixed nothing. "
            f"The cause is at triage, not in the length of calls: {N['duplicate_pct']}% of reports repeat a leak that already has a ticket, "
            f"{N['vague_location_pct']}% carry a landmark or no location, and {N['medium_pct']}% of tickets are marked medium, so severe leaks wait. "
            "Agents cannot see open tickets by street, and the field supervisor repairs the queue by phone every morning. "
            "The request was a chatbot for customers; the evidence points to the information agents and the supervisor work from.")
    # END SOLUTION


# %%
try:
    ps = problem_statement()
except NotImplementedError:
    ps = U.reference("d14_problem")
U.keep("d14_problem", ps)
print(ps, f"\n({U.words(ps)} words)")
U.check(U.words(ps) <= 110, "110 words or fewer")
U.check(len(U.numbers_in(ps)) >= 2 and not U.untraced(ps), "at least two numbers, all from the evidence")
U.check(U.has_any(ps, "agent") and U.has_any(ps, "supervisor", "crew"), "says who has the problem")
U.check(sum(U.has_any(ps, w) for w in ("duplicate", "repeat", "location", "landmark", "severity", "medium")) >= 2, "names at least two causes")
U.check(U.has_any(ps, "request", "asked", "chatbot"), "says how the problem differs from the request")
U.check(not U.has_any(ps, "we will build", "the assistant will", "balagh will", "the solution"), "holds no solution")

# %% [markdown]
# ## 5 · Save the selection record (2')

# %%
record = ["# Use-case selection", "", "| Candidate | Value | Feasibility | Data | Risk | Total |", "|---|---|---|---|---|---|"]
record += [f"| {k} | {v['value']} | {v['feasibility']} | {v['data']} | {v['risk']} | {sum(v.values())} |" for k, v in sc.items()]
record += ["", f"## Rejected: {rej['candidate']}", "", rej["why"], "", "## Problem statement", "", ps]
U.save("selection.md", "\n".join(record) + "\n")

# %% [markdown]
# ## ✱ Stretch · What would reopen it
#
# Write one sentence: the measured result that would make you bring the chatbot back.

# %%
def reopen_when() -> str:
    # BEGIN SOLUTION
    return ("Reopen the chatbot when agents accept the proposed severity unchanged on 90% of reports for eight weeks "
            "and chat channels carry more than half of the reports.")
    # END SOLUTION


try:
    print(reopen_when())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The chatbot has the sponsor's support. Why is that not a score?
#    <details><summary>Answer</summary>Support is not evidence of value. It matters for how you say no: with her own
#    data, and with what would bring the idea back.</details>
# 2. Why does the unreliable severity field lower the data score of every candidate that proposes a severity?
#    <details><summary>Answer</summary>Two tickets in three say medium whatever the leak. A system built or tested on
#    that label learns to say medium.</details>
# 3. What is missing from a problem statement that says "agents need an AI assistant"?
#    <details><summary>Answer</summary>The problem. It names a solution and no cost, cause or person.</details>
#
# **Carry forward.** `out/selection.md`. Day 2 starts from the supplied problem statement in `data/reference/`.
