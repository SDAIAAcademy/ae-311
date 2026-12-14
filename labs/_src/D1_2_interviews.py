# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 1.2 · Two interviews about last week
#
# Day 1 · Session 2 (Interviews about past behaviour) · 25 min.
#
# You interview two people at the regional water utility (the case organisation): a call-centre agent and the field
# supervisor. Each has a scripted history of last week. They behave like real interviewees: ask what they would
# like and you get politeness; ask what happened and you get facts with numbers. You leave with interview notes
# and three places where what they did contradicts what the memo assumes.
#
# **AI policy: AI-off.** You write the questions. The interviewee is a script, not a model, so the same question
# always gets the same answer.
#
# **Reference state.** `data/interviews.json` (do not open it before the lab: it is the answer key) and
# `data/request_memo.md`. Nothing from lab 1.1.
#
# **Tasks**
# - [ ] 1 · Plan the questions for both people (4')
# - [ ] 2 · Interview the call-centre agent (7')
# - [ ] 3 · Interview the field supervisor (7')
# - [ ] 4 · Notes: facts, and three contradictions with the memo (5')
# - [ ] 5 · Save the interview notes (2')
# - [ ] ✱ Stretch · Ask each of them one question about a wish and compare what you learn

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
# ## 1 · Plan the questions (4')
#
# Three kinds of question, and what each earns. Run the cell, then plan: at most ten questions per person.

# %%
for q in ["Would you like a chatbot for leak reports?",
          "Don't you think a chatbot would save you time?",
          "What happened on Tuesday with the burst?"]:
    a = U.ask("agent", q)
    print(f"[{a['kind']:7}] {q}\n          {a['answer']}\n")

# %% [markdown]
# A question counts as **past** when it asks about something that happened: "last week", "the last time",
# "walk me through", "what did you", "how many", "show me". Name the thing you want to hear about (a day, a
# call, a trip, the severity field, a voice note), or you get the overview again.
#
# The interviewee reads English questions only. In the room, pair up and repeat one interview aloud in Arabic,
# one of you playing the person from the answers you received.
#
# ## 2 · Interview the agent (7')
#
# ✏️ **Exercise** · Return your questions, at most ten. Run, read the answers, change the questions, run again.
# That loop is the interview.

# %%
def questions_agent() -> list[str]:
    # BEGIN SOLUTION
    return [
        "Tell me about last week on the leak line.",
        "What happened on Tuesday with the burst?",
        "Walk me through the last call where the caller could not give an address.",
        "Last week, how did you choose the severity?",
        "What did you do with the voice notes last week?",
        "Tell me about the last caller you found hard to understand. Which language was it?",
        "How long did the longest call take last week?",
        "Show me the screens you used for the last report.",
        "How many reports last week were about a bill or no water?",
    ]
    # END SOLUTION


# %%
def checked(persona: str, questions: list[str], ref: str) -> list[dict]:
    t = U.interview(persona, questions)
    facts = {a["fact"] for a in t if a["fact"]}
    past = sum(a["kind"] == "past" for a in t)
    print(f"{len(facts)} facts from {len(t)} questions; {past} about the past")
    U.check(len(t) <= 10, "ten questions or fewer")
    U.check(len(facts) >= 5, "at least five different facts uncovered")
    U.check(past >= 0.7 * len(t), "at least 70% of the questions ask about the past")
    U.check(not any(a["kind"] == "leading" for a in t), "no leading question")
    return t


try:
    q_n = questions_agent()
except NotImplementedError:
    q_n = U.reference("d12_q_agent")
U.keep("d12_q_agent", q_n)
t_agent = checked("agent", q_n, "d12_q_agent")

# %% [markdown]
# ## 3 · Interview the supervisor (7')
#
# ✏️ **Exercise** · The same, for the field supervisor. He sends the crews; ask about trips, mornings, nights and
# the day something went wrong.

# %%
def questions_supervisor() -> list[str]:
    # BEGIN SOLUTION
    return [
        "Tell me about last week in the field.",
        "Walk me through the trips last week that fixed nothing.",
        "What happened on Tuesday with the burst in District D-08?",
        "What did you do first thing in the morning yesterday?",
        "When did a crew last fail to find the address?",
        "Has a system ever closed a ticket by itself?",
        "What happened to tickets from the night shift last week?",
        "How many times last week did a crew drive to a leak after the meter, on the owner side?",
        "Last week, whose reports waited longest for a crew?",
    ]
    # END SOLUTION


# %%
try:
    q_m = questions_supervisor()
except NotImplementedError:
    q_m = U.reference("d12_q_supervisor")
U.keep("d12_q_supervisor", q_m)
t_supervisor = checked("supervisor", q_m, "d12_q_supervisor")

# %% [markdown]
# ## 4 · Notes, and three contradictions with the memo (5')
#
# Notes are facts, numbers and quotes, each tied to who said it. Not your conclusions, not their wishes. The cell
# prints one line per fact you uncovered, then the nine assumptions of the memo (A1 to A9).
#
# ✏️ **Exercise** · Return at least three contradictions: an assumption of the memo, a fact you heard that
# contradicts it, and what it changes. Cover at least three different assumptions.

# %%
heard = sorted({a["fact"] for a in t_agent + t_supervisor if a["fact"]})
for f in heard:
    print(f, "·", U.fact_note(f))
print()
for s, a in U.js("memo_key").items():
    print(a["id"], f"({s})", "·", a["assumption"])


# %%
def contradictions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"assumption": "A1", "fact": "M3", "so_what": "The burst waited because of the severity field and the dispatch order, not because of a slow call"},
        {"assumption": "A4", "fact": "N2", "so_what": "One leak made 31 tickets: faster intake would have made 31 tickets faster"},
        {"assumption": "A3", "fact": "M6", "so_what": "The supervisor has seen an automatic close hide a leak: nothing may close or dispatch alone"},
        {"assumption": "A6", "fact": "N5", "so_what": "Voice notes are typed up hours later: reports are not short clean text"},
        {"assumption": "A5", "fact": "M1", "so_what": "The cost is crew trips that fix nothing, which call-centre workload does not measure"},
    ]
    # END SOLUTION


# %%
try:
    contra = contradictions()
except NotImplementedError:
    contra = U.reference("d12_contradictions")
U.keep("d12_contradictions", contra)
VALID = U.js("interviews")["contradictions"]
ok = [c for c in contra if c["fact"] in VALID.get(c["assumption"], [])]
U.table(contra, ["assumption", "fact", "so_what"], width=90)
U.check(len(ok) == len(contra), "every pair is a fact that does contradict that assumption")
U.check(len({c["assumption"] for c in ok}) >= 3, "at least three different assumptions contradicted")
U.check(all(c["fact"] in heard for c in contra), "every fact is one you heard in your own interviews")

# %% [markdown]
# **Look at** A1. The memo says the call centre is overwhelmed. The agent says the calls are not the hard part, and
# The supervisor's worst day was decided by a severity field and a dispatch order. The request and the evidence now
# differ. That difference is the finding of the day.
#
# ## 5 · Save the interview notes (2')

# %%
lines = ["# Interview notes", ""]
for who, t in (("Call-centre agent", t_agent), ("Field supervisor", t_supervisor)):
    lines += [f"## {who}", ""]
    seen = set()
    for a in t:
        if a["fact"] and a["fact"] not in seen:
            seen.add(a["fact"])
            lines.append(f"- {a['fact']}: {U.fact_note(a['fact'])}. Asked: \"{a['question']}\"")
    lines.append("")
lines += ["## Where the evidence contradicts the memo", ""] + [f"- {c['assumption']} against {c['fact']}: {c['so_what']}" for c in contra]
U.save("interview_notes.md", "\n".join(lines) + "\n")

# %% [markdown]
# ## ✱ Stretch · One wish each
#
# Ask each person one question about the future and put the answers beside what they told you about last week.
# What could you build from the wish? What could you build from the fact?

# %%
for persona, q in (("agent", "Would a chatbot help you?"), ("supervisor", "Would you trust an assistant to set the severity?")):
    print(U.ask(persona, q)["answer"])

# %% [markdown]
# ## Checkpoint
#
# 1. The supervisor says "it could help, I suppose" about an assistant. What have you learnt?
#    <details><summary>Answer</summary>Nothing you can build on. It is a polite answer to a question about the future.
#    What he did last week (90 minutes of call-backs every morning) tells you what he needs.</details>
# 2. Why ask "how many" and "show me"?
#    <details><summary>Answer</summary>They turn a story into something you can check against the data later, and they
#    stop the interviewee from summarising for you.</details>
# 3. Two people gave you numbers. What do you do before repeating them to the director?
#    <details><summary>Answer</summary>Check them against the reports. Lab 1.3 does that.</details>
#
# **Carry forward.** `out/interview_notes.md`. Lab 1.3 starts from supplied observation notes and the reports.
