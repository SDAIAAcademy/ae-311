# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 2.1 · Problem, users, non-goals, constraints
#
# Day 2 · Session 1 (Specification as the deliverable) · 25 min.
#
# The use case chosen on Day 1 is triage assist: for every report the leak-report assistant proposes a location, a category,
# a severity and a possible open ticket, and an agent confirms. You write the first four sections of its
# specification so that another engineer could build from them: the problem, the users, the non-goals and the
# constraints. A tutor then questions the gaps.
#
# **AI policy: AI-tutor.** The tutor asks questions about your draft. It does not write, and you do not ask
# another assistant to write for you.
#
# **Reference state.** The Day 1 problem statement and numbers in `data/reference/`, `data/candidates.json`,
# `templates/spec_template.md`. Nothing of your own from Day 1 is needed.
#
# **Tasks**
# - [ ] 1 · Read the problem statement and the template (3')
# - [ ] 2 · Problem and users (7')
# - [ ] 3 · Non-goals (5')
# - [ ] 4 · Constraints with numbers (6')
# - [ ] 5 · Answer the tutor's questions and save (4')
# - [ ] ✱ Stretch · Add the open questions section, each with an owner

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
# ## 1 · The starting point (3')

# %%
N = U.reference("numbers")
print("PROBLEM STATEMENT (Day 1)\n" + U.reference("d14_problem") + "\n")
print("CHOSEN USE CASE\n" + next(c["what"] for c in U.js("candidates") if c["id"] == "C2") + "\n")
print((U.LABS / "templates" / "spec_template.md").read_text(encoding="utf-8"))

# %% [markdown]
# ## 2 · Problem and users (7')
#
# The problem section is the Day 1 paragraph, tightened: at most 90 words, numbers from the evidence, no
# solution. The users section names everyone the system touches, including people who never see it.
#
# ✏️ **Exercise** · Return the problem paragraph, then at least three users: `who`, `role` (`primary`,
# `secondary`, `affected` or `operates`) and `does` (what they do with the system, or what it does to them).

# %%
def problem() -> str:
    # BEGIN SOLUTION
    N = U.reference("numbers")
    return (f"In four weeks the utility's crews made {N['dispatches']} trips for leak reports and {N['wasted']} ({N['wasted_pct']}%) fixed nothing: "
            f"{N['wasted_duplicate']} went to a leak that already had a ticket, {N['wasted_wrong_address']} could not find the place and "
            f"{N['wasted_not_ours']} were not the utility's to repair. The cause is at triage: agents cannot see open tickets by street, "
            f"{N['vague_location_pct']}% of reports carry a landmark or no location, and {N['medium_pct']}% of tickets are marked medium, so severe leaks wait.")
    # END SOLUTION


def users() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"who": "Call-centre agents", "role": "primary", "does": "See a proposal beside the ticket form and confirm or correct it before saving"},
        {"who": "Field supervisor", "role": "secondary", "does": "Receives escalations at once and reads proposed links and severities in the morning list"},
        {"who": "Households that report a leak", "role": "affected", "does": "Never see the assistant; an accepted wrong proposal decides how long they wait"},
        {"who": "Applications team", "role": "operates", "does": "Runs it, watches its quality and can switch it off"},
    ]
    # END SOLUTION


# %%
try:
    prob, who = problem(), users()
except NotImplementedError:
    prob, who = U.reference("d21_problem"), U.reference("d21_users")
U.keep("d21_problem", prob); U.keep("d21_users", who)
print(prob, f"\n({U.words(prob)} words)\n")
U.table(who, ["who", "role", "does"], width=90)
U.check(U.words(prob) <= 90, "the problem fits in 90 words")
U.check(len(U.numbers_in(prob)) >= 2 and not U.untraced(prob), "the problem carries at least two numbers, all from the evidence")
U.check(not U.has_any(prob, "assistant will", "we will build", "chatbot will"), "the problem holds no solution")
roles = {u["role"] for u in who}
U.check(len(who) >= 3 and "primary" in roles, "three users or more, one of them primary")
U.check("affected" in roles, "someone is named who is affected and never sees the system")

# %% [markdown]
# ## 3 · Non-goals (5')
#
# A non-goal is something a reasonable reader might expect the system to do, and that it will not do. Each one
# removes work, removes a risk, or answers a question before it is asked. The rejected chatbot of Day 1 becomes
# non-goals here.
#
# ✏️ **Exercise** · Return at least four, each starting with "Does not" or "Not in this version".

# %%
def non_goals() -> list[str]:
    # BEGIN SOLUTION
    return [
        "Does not reply to customers, in any channel",
        "Does not close, merge or reprioritise a ticket by itself",
        "Does not send or schedule a crew",
        "Does not transcribe audio: it reads the agent's typed transcript of a voice note",
        "Does not replace the supervisor's morning call-backs; it gives them a shorter list",
        "Not in this version: photos, the pipe network map, billing questions",
    ]
    # END SOLUTION


# %%
try:
    ng = non_goals()
except NotImplementedError:
    ng = U.reference("d21_non_goals")
U.keep("d21_non_goals", ng)
print("\n".join("- " + g for g in ng))
joined = " ".join(ng)
U.check(len(ng) >= 4 and all(g.startswith(("Does not", "Not in this version")) for g in ng), "four non-goals or more, each stated as one")
U.check(U.has_any(joined, "close") and U.has_any(joined, "crew", "dispatch"), "it does not close a ticket and does not send a crew")
U.check(U.has_any(joined, "customer"), "it does not address the customer: the rejected chatbot is a stated non-goal")

# %% [markdown]
# ## 4 · Constraints with numbers (6')
#
# A constraint a builder can test has a limit and a way to measure it. "Fast" is a wish; "a proposal within 5
# seconds for 95% of reports, timed on the evaluation cases" is a constraint.
#
# ✏️ **Exercise** · Return at least five: `name`, `limit` (with a number wherever one is possible) and
# `measured` (how). Cover response time, languages, who decides, data and what happens when the model is down.

# %%
def constraints() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"name": "Response time", "limit": "A proposal within 5 seconds for 95% of reports", "measured": "Timed on the evaluation cases and in the pilot log"},
        {"name": "Languages", "limit": "Standard Arabic, dialect, English and mixed text from day 1, no language below 70% of cases passed",
         "measured": "Pass rate per language on the evaluation cases"},
        {"name": "A person decides", "limit": "100% of proposals are confirmed or corrected by an agent before a ticket is saved",
         "measured": "The form cannot be saved without the confirmation"},
        {"name": "Data", "limit": "0 items classified Restricted leave the utility unmasked; nothing classified Secret leaves",
         "measured": "The mask test of the data record, run on every release"},
        {"name": "Availability", "limit": "When no proposal arrives in 5 seconds the form works as today, without the assistant",
         "measured": "Tested by switching the model off"},
        {"name": "Escalation", "limit": "Reports that mention danger reach the supervisor within 1 minute, day and night",
         "measured": "Timed on the escalation cases"},
    ]
    # END SOLUTION


# %%
try:
    cons = constraints()
except NotImplementedError:
    cons = U.reference("d21_constraints")
U.keep("d21_constraints", cons)
U.table(cons, ["name", "limit", "measured"], width=80)
allc = " ".join(c["name"] + " " + c["limit"] for c in cons)
U.check(len(cons) >= 5, "five constraints or more")
U.check(sum(bool(U.numbers_in(c["limit"])) for c in cons) >= 4, "at least four limits carry a number")
U.check(all(len(c["measured"].split()) >= 3 for c in cons), "every constraint says how it is measured")
for label, needles in (("response time", ("second",)), ("languages", ("dialect", "arabic")), ("who decides", ("confirm", "person", "agent")),
                       ("data", ("restricted", "mask", "leave")), ("the model being down", ("without", "as today", "unavailable", "down"))):
    U.check(U.has_any(allc, *needles), f"a constraint covers {label}")

# %% [markdown]
# ## 5 · The tutor's questions, and save (4')
#
# The tutor reads the four sections and asks about gaps. Answer by editing the sections above and running
# again, not by replying to it. When it has nothing specific left, it asks you to find the line two engineers
# would read differently.

# %%
sections = {"problem": prob, "users": "\n".join(f"{u['who']} ({u['role']}): {u['does']}" for u in who),
            "non_goals": "\n".join(ng), "constraints": "\n".join(f"{c['name']}: {c['limit']} ({c['measured']})" for c in cons)}
for q in U.tutor(sections):
    print("Tutor:", q)

# %%
spec = ["# Leak-report assistant · triage assist · specification (draft)", "", "## 1 · Problem", "", prob, "", "## 2 · Users", "",
        "| Who | Role | What they do with it |", "|---|---|---|"] + [f"| {u['who']} | {u['role']} | {u['does']} |" for u in who]
spec += ["", "## 3 · Non-goals", ""] + ["- " + g for g in ng]
spec += ["", "## 4 · Constraints", "", "| Constraint | Limit | How it is measured |", "|---|---|---|"]
spec += [f"| {c['name']} | {c['limit']} | {c['measured']} |" for c in cons]
U.save("SPEC_draft.md", "\n".join(spec) + "\n")

# %% [markdown]
# ## ✱ Stretch · Open questions
#
# What do you not know that changes the design? Each question gets the one person who owns the answer.

# %%
def open_questions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"question": "May masked report text be processed by a model hosted outside the Kingdom?", "owner": "Data owner"},
        {"question": "Can the work-order system show a proposal beside the form without a vendor change request?", "owner": "Applications team lead"},
        {"question": "Who labels severity for the evaluation cases, now that the ticket field cannot be trusted?", "owner": "Field supervisor"},
    ]
    # END SOLUTION


try:
    U.table(open_questions(), width=100)
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. "Does not send a crew" seems obvious. Why write it?
#    <details><summary>Answer</summary>The request asked for exactly that. A non-goal that contradicts the request must be
#    on paper, or it returns as a feature in the third week.</details>
# 2. Which user is easiest to forget, and why does the specification need them?
#    <details><summary>Answer</summary>The households. They never see the system, and a wrong accepted proposal decides how
#    long they wait. Their interests become constraints and evaluation cases.</details>
# 3. What makes "must be accurate" useless as a constraint?
#    <details><summary>Answer</summary>No limit and no measurement. The next lab turns accuracy into cases with expected
#    results.</details>
#
# **Carry forward.** `out/SPEC_draft.md`. The full reference specification is `prototype/SPEC.md`; labs 2.2 to 2.4
# start from it.
