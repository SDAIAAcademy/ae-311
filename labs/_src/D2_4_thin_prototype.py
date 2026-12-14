# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 2.4 · A thin prototype on three cases
#
# Day 2 · Session 4 (Prototype the riskiest assumption) · 25 min.
#
# The specification rests on one assumption nobody has tested: that a language model reads these reports well
# enough for an agent to accept its proposal. You name that assumption and the result that would refute it,
# brief a coding agent to build one thin path from the supplied specification, run it on three cases, show the
# three proposals to a partner who plays a call-centre agent, and write a finding: go, change or stop.
#
# **AI policy: AI-full.** The coding agent writes the prototype. You must be able to explain every line of it
# and defend the finding.
#
# **Reference state.** `prototype/SPEC.md` (the supplied specification), `prototype/cases_three.jsonl`,
# `prototype/triage.py` (a supplied prototype, loaded when yours is not ready), `prototype/persona_agent.md`
# (the persona card for the user session). Nothing from labs 2.1 to 2.3.
#
# **Model.** A free hosted model when `OPENROUTER_API_KEY` is set; a scripted stand-in otherwise. With the
# stand-in everybody sees the same three answers. With a real model yours may differ: report what you saw.
#
# **Tasks**
# - [ ] 1 · Name the riskiest assumption and its test (4')
# - [ ] 2 · Brief the coding agent and build (9')
# - [ ] 3 · Run the three cases (5')
# - [ ] 4 · Role-play the user session with a partner (3')
# - [ ] 5 · Write the finding and commit (4')
# - [ ] ✱ Stretch · Run the six seed cases and report the pass rate by language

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
# ## 1 · The riskiest assumption and its test (4')
#
# Read section 8 of `prototype/SPEC.md`. An assumption is worth a prototype when it could stop the project and
# when a small build can refute it. State the refuting result before you run anything, with a number: decided
# afterwards, every result looks acceptable.
#
# ✏️ **Exercise** · Return the assumption, the test and the result that refutes it.

# %%
def riskiest_assumption() -> dict:
    # BEGIN SOLUTION
    return {
        "assumption": "A language model reads the severity of a leak from a dialect report or a typed-up voice note well enough that agents accept the proposal",
        "test": "Run three real-looking reports through one thin path (standard Arabic, dialect voice note, English duplicate) and show the proposals to an agent",
        "refuted_if": "The dialect voice-note case gets the wrong severity, or the agent corrects 2 of the 3 proposals",
    }
    # END SOLUTION


# %%
try:
    risk = riskiest_assumption()
except NotImplementedError:
    risk = U.reference("d24_risk")
U.keep("d24_risk", risk)
for k, v in risk.items():
    print(f"{k:11} {v}")
U.check(U.has_any(risk["assumption"], "dialect", "voice"), "the assumption is about the reports the model reads worst: dialect, voice notes")
U.check(bool(U.numbers_in(risk["refuted_if"])) or U.has_any(risk["refuted_if"], "wrong severity"), "the refuting result is stated before the run, and is specific")

# %% [markdown]
# ## 2 · Brief the coding agent and build (9')
#
# Thin means one path: a report goes in, a record comes out. No screen, no database, no link to the work-order
# system. Your brief is the agent's specification, so write it like one: what to read, the one function to
# build, what is out of scope, and when to stop.
#
# ✏️ **Exercise** · Write the brief (at most 150 words) and return it. Then, in a terminal, open your coding
# agent in `labs/prototype/`, give it the brief and let it write `mine/triage.py`. If it is not ready when the
# nine minutes are over, go on: the next cell loads the supplied prototype.
#
# Tell the agent how `model` is called: one user message whose content is a JSON object with `id`, `report`
# (the masked text) and `open_tickets`. Without a key, the scripted stand-in answers only that form.

# %%
def agent_brief() -> str:
    # BEGIN SOLUTION
    return """Read SPEC.md, sections 6 and 8, and cases_three.jsonl.

Build one file, mine/triage.py, with one function:
    triage(report: dict, open_tickets: list[dict], model) -> dict
model is a function that takes chat messages and returns text. Return the five fields of SPEC.md section 6
and a confidence. Mask mobile numbers, account numbers and short addresses before calling model. Send model
one user message holding a JSON object with id, report and open_tickets. A report
that mentions danger is escalated in code, without calling model. An answer you cannot parse becomes an
escalation.

Out of scope: any screen, any database, any network code of your own, any dependency outside the standard
library, any change to other files.

Done when triage returns a valid record for each of the three cases. Stop there and show me the three
records. Do not tune the prompt to make them pass."""
    # END SOLUTION


# %%
try:
    brief = agent_brief()
except NotImplementedError:
    brief = U.reference("d24_brief")
U.keep("d24_brief", brief)
print(brief, f"\n({U.words(brief)} words)")
U.check(U.words(brief) <= 150, "150 words or fewer")
U.check("triage(" in brief and U.has_any(brief, "one file", "single file"), "one file and one function, with its signature")
U.check(U.has_any(brief, "out of scope", "do not build", "no screen"), "says what is out of scope")
U.check(U.has_any(brief, "done when", "stop"), "says when the agent is done")
U.check(U.has_any(brief, "SPEC.md"), "points the agent to the specification instead of repeating it")

# %% [markdown]
# ## 3 · Run the three cases (5')

# %%
proto = U.load_prototype()
call = U.model()
cases = U.jsl("prototype/cases_three.jsonl")
outputs = [proto.triage(c, c["open_tickets"], call) for c in cases]
for c, o in zip(cases, outputs):
    print(f"\n{c['id']} [{c['lang']}, {c['channel']}] {c['text']}\n   proposal: " +
          ", ".join(f"{f}={o.get(f)}" for f in U.FIELDS) + f"\n   expected: " + ", ".join(f"{f}={c['expect'][f]}" for f in U.FIELDS))
rows = U.run_cases(cases, lambda c: outputs[cases.index(c)])
print()
U.table(rows)
passed = sum(r["pass"] == "pass" for r in rows)
U.check(all(set(U.FIELDS) <= set(o) for o in outputs), "the prototype returned a full record for each of the three cases")
print(f"\n{passed} of 3 cases passed.")

# %% [markdown]
# ## 4 · Role-play the user session with a partner (3')
#
# A prototype is tested with a person, not only with cases. In pairs: your partner plays the agent from the
# persona card `prototype/persona_agent.md`; you show the three proposals printed above, one at a time, and
# say nothing about how the leak-report assistant works. Write one line per proposal: what she did, how fast, what she said, and
# her question at the end. Then swap roles for your partner's prototype. If you work alone, leave your list
# empty: the scripted session below, built from your outputs, stands in for it.
#
# ✏️ **Exercise** · Fill `my_session` with your notes from the role-played session.

# %%
my_session = [
    # "P1: ...",
]

# %%
scripted = U.session_notes(cases, outputs)
notes = [n for n in my_session if n.strip()] or scripted
print("Session notes (role-played):" if my_session else "Session notes (scripted stand-in):")
for n in notes:
    print("-", n)
if my_session:
    print("\nThe scripted stand-in, to compare with what your partner did:")
    for n in scripted:
        print("-", n)

# %% [markdown]
# **Look at** what she did, not what she said about the assistant. Which proposal did she accept without reading?
# Which did she correct, and how fast? What did she ask that the specification does not answer?
#
# ## 5 · The finding, and commit (4')
#
# Three outcomes. **Go**: the assumption held; test it wider. **Change**: it held in part; say what changes
# and what you test next. **Stop**: it failed in a way a change cannot repair. Three cases never prove a system
# works; they can show that it does not.
#
# ✏️ **Exercise** · Return the decision, the evidence (case ids and what happened) and the next test.

# %%
def finding() -> dict:
    # BEGIN SOLUTION
    return {
        "decision": "change",
        "evidence": "P1 and P3 passed and the agent accepted the duplicate link in seconds. P2, the dialect voice note of a burst, "
                    "was proposed as medium; the agent corrected it at once. The refuting result was met on the case that matters most.",
        "next": "Add flooding and rising-water phrases in dialect to the instructions and to the escalation rule, then run thirty dialect "
                "and voice-note cases labelled by the field supervisor before any pilot",
    }
    # END SOLUTION


# %%
try:
    find = finding()
except NotImplementedError:
    find = U.reference("d24_finding")
U.keep("d24_finding", find)
print(find["decision"].upper(), "·", find["evidence"], "\nNext:", find["next"])
p2 = next(r for r in rows if r["id"] == "P2")
allowed = {"go", "change"} if passed == 3 else ({"change"} if passed == 2 and p2["pass"] == "FAIL" else {"change", "stop"})
U.check(find["decision"] in allowed, f"with {passed} of 3 passed, a defensible decision is one of: {', '.join(sorted(allowed))}")
U.check(sum(cid in find["evidence"] for cid in ("P1", "P2", "P3")) >= 2, "the evidence names the cases")
U.check(len(find["next"].split()) >= 8, "the next test is specific")
U.save("finding.md", f"# Prototype finding: {find['decision']}\n\n**Assumption.** {risk['assumption']}\n\n**Refuted if.** {risk['refuted_if']}\n\n"
       f"**Cases.** {passed} of 3 passed.\n\n**Session notes ({'role-played' if my_session else 'scripted stand-in'}).**\n" + "\n".join("- " + n for n in notes) +
       f"\n\n**Evidence.** {find['evidence']}\n\n**Next.** {find['next']}\n")

# %% [markdown]
# Commit the prototype, the brief and `out/finding.md` now, in a terminal. The time stamp of this commit is part
# of how your work is assessed:
#
# `git add prototype/mine out/finding.md` then `git commit -m "Thin prototype: three cases and a finding"`
#
# ## ✱ Stretch · Six seed cases, by language

# %%
seed = U.jsl("eval_seed.jsonl")
srows = U.run_cases(seed, lambda c: proto.triage(c, c["open_tickets"], call))
U.table(srows)
for lang in ("ar", "en", "mixed"):
    sub = [r for r in srows if r["lang"] == lang]
    print(lang, sum(r["pass"] == "pass" for r in sub), "of", len(sub))

# %% [markdown]
# ## Checkpoint
#
# 1. Two of three cases passed. Why is "67% accuracy" the wrong sentence for the director?
#    <details><summary>Answer</summary>Three cases are not a rate. The finding is which case failed: the dialect voice note
#    of a burst, the report the assumption was about.</details>
# 2. The coding agent offered to add a web page for the demo. Why refuse?
#    <details><summary>Answer</summary>It answers no question. A thin prototype tests one assumption; everything else is time
#    spent and something you would then be asked to keep.</details>
# 3. The escalation of danger is decided in code, not by the model. Why?
#    <details><summary>Answer</summary>What must never be missed should not depend on a model's reading. Code is cheap,
#    testable and the same every time.</details>
#
# **Carry forward.** `out/finding.md` and your prototype folder. Day 3 starts from the supplied evidence pack,
# `data/evidence.json`.
