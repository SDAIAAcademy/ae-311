# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 1.1 · Hidden assumptions in the request memo
#
# Day 1 · Session 1 (The engineer's job before code) · 25 min.
#
# The director of customer operations at a regional water utility in three cities (the case organisation) has
# sent a one-page memo asking for an AI chatbot for leak reports. You read it as an engineer: which sentences prescribe a solution, which claims
# about the world does the plan rest on, how would you test each one, and who can tell you. You leave with an
# assumption list that the next three labs test.
#
# **AI policy: AI-off.** No assistant in this lab. The reading is the skill.
#
# **Reference state.** `data/request_memo.md`. Nothing else is needed.
#
# **Tasks**
# - [ ] 1 · Read the memo: request, claims, assumptions (5')
# - [ ] 2 · List at least six hidden assumptions (8')
# - [ ] 3 · A test and a source for each (6')
# - [ ] 4 · Rank the three riskiest (4')
# - [ ] 5 · Save the assumption list (2')
# - [ ] ✱ Stretch · Write the two questions you would send back to the director today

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
# ## 1 · Read the memo (5')
#
# The sentences are numbered S1 to S12. A memo like this mixes three things: what the sender **wants from you**,
# what the sender **believes about the world**, and a **solution already chosen**. Read it once for each.
#
# ✏️ **Exercise** · Which sentences prescribe a solution instead of stating a problem? Return their ids.

# %%
print(U.text("request_memo.md"))


# %%
def solutions_in_disguise() -> list[str]:
    # BEGIN SOLUTION
    return ["S2", "S4"]   # "we want a chatbot" and "it should decide the severity and open the work order by itself"
    # END SOLUTION


# %%
try:
    disguised = solutions_in_disguise()
except NotImplementedError:
    disguised = U.reference("d11_solutions")
U.keep("d11_solutions", disguised)
U.check({"S2", "S4"} <= set(disguised) and len(disguised) <= 4,
        "S2 and S4 name a solution (a chatbot; deciding and opening work orders alone), and few other sentences do")

# %% [markdown]
# ## 2 and 3 · The hidden assumptions, a test and a source for each (8' + 6')
#
# An assumption is something that must be true for the plan to work and that nobody has checked. "Customers
# prefer chat" is one. The memo holds nine.
#
# ✏️ **Exercise** · Return at least six records. `sentence`: where it hides. `assumption`: what must be true, in
# your words. `test`: what you would look at or ask, in one line, about something that already happened. `who`:
# the one person or source that can settle it: `director` (of customer operations), `agent` (call-centre agent), `supervisor` (field
# supervisor), `finance` (finance lead), `data owner`, `applications team` (its lead) or `data` (the reports).

# %%
def assumptions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"sentence": "S1", "assumption": "The wait for a repair is caused in the call centre",
         "test": "Where did last month's tickets spend their hours: before a crew was sent, or after?", "who": "supervisor"},
        {"sentence": "S3", "assumption": "Customers prefer chat to the phone",
         "test": "Count last month's reports by channel", "who": "data"},
        {"sentence": "S4", "assumption": "A model may decide severity and open work orders with no person involved",
         "test": "Ask what happened the last time a ticket had the wrong severity", "who": "supervisor"},
        {"sentence": "S5", "assumption": "Every report is a new leak that needs a crew",
         "test": "Count reports that repeat an open leak and reports that are not leaks", "who": "data"},
        {"sentence": "S6", "assumption": "Call-centre workload is the right measure, and 40% has a baseline behind it",
         "test": "Ask how the workload was measured last quarter and what a wasted hour costs", "who": "finance"},
        {"sentence": "S7", "assumption": "Reports are short, clean text",
         "test": "Read fifty reports from last week, by channel and language", "who": "agent"},
        {"sentence": "S8", "assumption": "Reports hold nothing sensitive, so any service may process them",
         "test": "Ask how the report fields are classified in the register today", "who": "data owner"},
        {"sentence": "S9", "assumption": "Integration with the work-order system is simple",
         "test": "Ask when the interface was last used by another system and what it cost", "who": "applications team"},
        {"sentence": "S10", "assumption": "A team is ready and able to run the assistant",
         "test": "Ask who was on call for the last system that was handed to them", "who": "applications team"},
    ]
    # END SOLUTION


# %%
try:
    found = assumptions()
except NotImplementedError:
    found = U.reference("d11_assumptions")
U.keep("d11_assumptions", found)
KEY = U.js("memo_key")
PEOPLE = {"director", "agent", "supervisor", "finance", "data owner", "applications team", "data"}
U.table(found, ["sentence", "assumption", "who"])
planted = {a["sentence"] for a in found} & set(KEY)
U.check(len(planted) >= 6, f"at least six of the nine planted assumptions found ({len(planted)} found)")
U.check(all(len(a["test"].split()) >= 5 for a in found), "every assumption has a test of five words or more")
U.check(all(a["who"] in PEOPLE for a in found), "every assumption names one person or the data")
U.check(sum(U.question_kind(a["test"]) == "future" for a in found) == 0, "no test asks for a wish or an opinion about the future")

# %% [markdown]
# **Look at** the last column. If one name fills it, you are planning to hear one side. The director wrote the
# memo; the people who can test it are mostly not the director.
#
# ## 4 · Rank the three riskiest (4')
#
# Risk here is two things multiplied: how much of the plan falls if the assumption is false, and how little
# evidence you have today. A cheap fact you can look up this afternoon is not the riskiest, however shaky.
#
# ✏️ **Exercise** · Return three sentence ids, the riskiest first.

# %%
def riskiest() -> list[str]:
    # BEGIN SOLUTION
    # S1: if the wait is not in the call centre, the whole project aims at the wrong place.
    # S5: if many reports are not new leaks, faster intake makes more wasted trips, faster.
    # S4: a wrong severity decided with no person is harm that cannot be taken back.
    return ["S1", "S5", "S4"]
    # END SOLUTION


# %%
try:
    top = riskiest()
except NotImplementedError:
    top = U.reference("d11_riskiest")
U.keep("d11_riskiest", top)
U.check(len(top) == 3 and len(set(top)) == 3, "three different sentences")
U.check(len({"S1", "S4", "S5"} & set(top)) >= 2,
        "at least two of your three are among S1, S4 and S5: where the delay is, what a report is, and who decides severity")

# %% [markdown]
# S3 (chat against phone) and S7 (clean text) are shaky too, but one count of the reports settles them. S1, S4
# and S5 decide whether the project aims at the right problem and whether it can hurt somebody.
#
# ## 5 · Save the assumption list (2')

# %%
lines = ["# Assumptions hidden in the request memo", "",
         "| Sentence | Assumption | Test | Who can tell us | Riskiest |", "|---|---|---|---|---|"]
for a in found:
    rank = str(top.index(a["sentence"]) + 1) if a["sentence"] in top else ""
    lines.append(f"| {a['sentence']} | {a['assumption']} | {a['test']} | {a['who']} | {rank} |")
U.save("assumptions.md", "\n".join(lines) + "\n")

# %% [markdown]
# ## ✱ Stretch · Two questions back to the director
#
# Not "would you accept a different design?". Ask about something that happened.

# %%
def questions_back() -> list[str]:
    # BEGIN SOLUTION
    return ["What happened last month that made you write this memo now?",
            "How many crew trips last month did not end in a repair?"]
    # END SOLUTION


try:
    for q in questions_back():
        print(U.question_kind(q), "·", q)
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is "we want a chatbot" not a requirement?
#    <details><summary>Answer</summary>It names a solution. The requirement is the problem behind it, which the memo
#    states only as a belief (S1) that nobody has checked.</details>
# 2. Which assumption would you test first, and why not the easiest one?
#    <details><summary>Answer</summary>S1, S5 or S4: each can sink the project or hurt somebody. The easiest ones (S3,
#    S7) cost a count of the reports, so do them too, but they do not decide the direction.</details>
# 3. Who is missing from the memo?
#    <details><summary>Answer</summary>The people who do the work (the agents, the field supervisor), the data owner and
#    the team that would run the system.</details>
#
# **Carry forward.** `out/assumptions.md`. Lab 1.2 does not need it: the interviews start from the memo itself.
