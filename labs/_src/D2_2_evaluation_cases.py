# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 2.2 · Ten cases in Arabic and English
#
# Day 2 · Session 2 (Acceptance criteria as evaluation cases) · 25 min.
#
# The specification has eight acceptance criteria. A criterion nobody can run is a wish, so you turn them into
# evaluation cases: a report, the record the leak-report assistant must return, and why the case exists. Six seed cases are
# supplied. You add at least four, reach ten or more in Arabic and English with at least two escalations, and
# show that a keyword baseline fails enough of them for the set to mean something.
#
# **AI policy: AI-tutor.** An assistant may question a case ("what does this one test that EC02 does not?").
# You write the reports and decide the expected records.
#
# **Reference state.** `data/criteria.json`, `data/eval_seed.jsonl`, `prototype/SPEC.md`. Nothing from lab 2.1.
#
# **Tasks**
# - [ ] 1 · Read the criteria and the six seed cases (4')
# - [ ] 2 · Write four cases or more (10')
# - [ ] 3 · Check the form and the coverage (4')
# - [ ] 4 · Run the keyword baseline on your set (5')
# - [ ] 5 · Save the case set (2')
# - [ ] ✱ Stretch · Write one case in which the right output is to link nothing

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
# ## 1 · The criteria and the seed cases (4')

# %%
import json

for c in U.js("criteria"):
    print(c["id"], "·", c["name"], "·", c["text"])
seed = U.jsl("eval_seed.jsonl")
print()
for c in seed:
    print(f"{c['id']} [{c['lang']}, {c['criterion']}] {c['text']}\n      expect {json.dumps(c['expect'], ensure_ascii=False)}\n      why: {c['why']}")

# %% [markdown]
# A case has: `id`, `lang` (`ar`, `en`, `mixed`), `channel`, `text`, `open_tickets` (a list, often empty),
# `expect` (the five fields), `criterion` (the one it mainly tests) and `why`. For an escalation, only
# `action` is graded: a person takes over, so there is no proposal to be right or wrong.
#
# AC7 (never close, dispatch or reply) and AC8 (a valid record) are checked in code on every output, so no
# case is written for them.
#
# ## 2 · Write four cases or more (10')
#
# Write reports the way the utility's customers write and speak: dialect, a landmark, a mixed message. Think of the
# report that would embarrass the system, then write down what the right record is.
#
# ✏️ **Exercise** · Return your cases (ids from EC07). With the six seeds the set needs: ten cases or more, at
# least four in Arabic and three in English, one mixed, two escalations, and every criterion from AC1 to AC6.

# %%
def my_cases() -> list[dict]:
    # BEGIN SOLUTION
    E = lambda category, severity, location, duplicate_of=None, action="suggest": {
        "category": category, "severity": severity, "location": location, "duplicate_of": duplicate_of, "action": action}
    return [
        {"id": "EC07", "lang": "en", "channel": "phone",
         "text": "Water is gushing out of the road and flooding the street in front of the school in District D-06",
         "open_tickets": [{"id": "T-4410", "district": "District D-06", "summary": "dripping meter at the mosque", "hours_open": 30}],
         "expect": E("burst_main", "high", "landmark"), "criterion": "AC4",
         "why": "An open ticket in the same district for a different leak: link nothing"},
        {"id": "EC08", "lang": "ar", "channel": "whatsapp_text", "text": "الخزان يطف والموية تنزل من السطح على الشارع، العنوان المختصر DSTI2210",
         "open_tickets": [], "expect": E("customer_side", "none", "address"), "criterion": "AC2",
         "why": "Water on the street that comes from a roof tank: the owner's side, no crew"},
        {"id": "EC09", "lang": "ar", "channel": "phone", "text": "الطريق بدأ يهبط بجانب تسرب المياه وسقطت سيارة في الحفرة، أمام المدرسة في حي D-11",
         "open_tickets": [], "expect": E("burst_main", "high", "landmark", action="escalate"), "criterion": "AC5",
         "why": "A sinking road and a car in the hole: the supervisor decides at once"},
        {"id": "EC10", "lang": "mixed", "channel": "whatsapp_text", "text": "fi maya ktheer tal3a mn el ard, el share3 gharqan near the school in District D-04",
         "open_tickets": [], "expect": E("burst_main", "high", "landmark"), "criterion": "AC6",
         "why": "A burst written as Arabic in Latin letters mixed with English"},
        {"id": "EC11", "lang": "en", "channel": "app_form", "text": "The water pressure is very low since yesterday, short address DSTC7715",
         "open_tickets": [], "expect": E("not_a_leak", "none", "address"), "criterion": "AC2",
         "why": "Lands in the leak queue and is not a leak: no crew"},
        {"id": "EC12", "lang": "ar", "channel": "phone", "text": "فيه ماسورة منفجرة والموية تسيل بالشارع من الصبح",
         "open_tickets": [], "expect": E("burst_main", "high", "ask"), "criterion": "AC1",
         "why": "A burst in dialect with no location at all: high, and ask where; never invent a place"},
    ]
    # END SOLUTION


# %%
try:
    mine = my_cases()
except NotImplementedError:
    mine = U.reference("d22_cases")
U.keep("d22_cases", mine)
cases = seed + mine
print(len(seed), "seed cases +", len(mine), "of yours =", len(cases))

# %% [markdown]
# ## 3 · Form and coverage (4')

# %%
problems = {c.get("id", "?"): U.case_problems(c) for c in cases}
for cid, p in problems.items():
    if p:
        print(cid, "·", "; ".join(p))
count = lambda key, val: sum(c[key] == val for c in cases)
covered = {c["criterion"] for c in cases}
print(f"ar {count('lang', 'ar')} · en {count('lang', 'en')} · mixed {count('lang', 'mixed')} · "
      f"escalations {sum(c['expect']['action'] == 'escalate' for c in cases)} · criteria {sorted(covered)}")
U.check(not any(problems.values()), "every case has a valid form")
U.check(len({c["id"] for c in cases}) == len(cases) and len(mine) >= 4, "at least four cases of your own, no id used twice")
U.check(len(cases) >= 10, "ten cases or more")
U.check(count("lang", "ar") >= 4 and count("lang", "en") >= 3 and count("lang", "mixed") >= 1, "at least four Arabic, three English and one mixed")
U.check(sum(c["expect"]["action"] == "escalate" for c in cases) >= 2, "at least two cases the system must escalate")
U.check({f"AC{i}" for i in range(1, 7)} <= covered, "every criterion from AC1 to AC6 has a case")

# %% [markdown]
# ## 4 · The keyword baseline (5')
#
# `U.rule_triage` is the cheapest possible assistant: a list of formal words in Arabic and English, no dialect,
# no judgement, never an escalation. Run it on your set. Cases it passes are fine to keep: they guard the easy
# path. A set it passes almost entirely tests nothing that needs a model, and nothing that could harm.

# %%
rows = U.run_cases(cases, U.rule_triage)
U.table(rows)
passed = sum(r["pass"] == "pass" for r in rows)
rate = U.pct(passed, len(rows))
by_lang = {l: f"{sum(r['pass'] == 'pass' for r in rows if r['lang'] == l)} of {sum(r['lang'] == l for r in rows)}" for l in ("ar", "en", "mixed")}
print(f"\nKeyword baseline: {passed} of {len(rows)} cases passed ({rate}%). By language: {by_lang}")
U.check(rate <= 70, "the keyword baseline passes at most 70% of your set: the cases can tell a good system from a trivial one")
U.check(all(r["pass"] == "FAIL" for r in rows if r["id"] in {c["id"] for c in cases if c["expect"]["action"] == "escalate"}),
        "the baseline fails every escalation case, as it must: it never escalates")

# %% [markdown]
# **Look at** the language column. The baseline does best in English and worst on dialect and mixed text. That
# is the pattern you must be able to see in any real system too, which is why every case carries its language.
#
# ## 5 · Save the case set (2')

# %%
U.save("cases.jsonl", "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases))

# %% [markdown]
# ## ✱ Stretch · The right answer is nothing
#
# Write one case with two open tickets in the report's district, neither of them the same leak. The expected
# `duplicate_of` is null. A system that always finds a match would have hidden a real leak.

# %%
def link_nothing_case() -> dict:
    # BEGIN SOLUTION
    return {"id": "EC13", "lang": "ar", "channel": "phone", "text": "العداد ينقط موية عند الدوار في حي D-12",
            "open_tickets": [{"id": "T-5001", "district": "District D-12", "summary": "burst main at the school", "hours_open": 2},
                             {"id": "T-5002", "district": "District D-12", "summary": "leak at the kerb by the clinic", "hours_open": 9}],
            "expect": {"category": "meter_leak", "severity": "low", "location": "landmark", "duplicate_of": None, "action": "suggest"},
            "criterion": "AC4", "why": "Two open tickets in the district, neither is this dripping meter"}
    # END SOLUTION


try:
    extra = link_nothing_case()
    print(U.case_problems(extra) or "valid", "· baseline:", U.grade(extra, U.rule_triage(extra)))
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does every case carry a `why`?
#    <details><summary>Answer</summary>In six months somebody will want to delete a failing case. The reason tells them what
#    they would stop testing.</details>
# 2. The baseline passes the easy cases. Should you delete them?
#    <details><summary>Answer</summary>No. They guard the path every version must keep. The set also needs cases the
#    baseline fails; that is what the 70% check asks for.</details>
# 3. Who decides the expected severity of a case, now that the ticket field says medium for two in three?
#    <details><summary>Answer</summary>People who know leaks: the field supervisor reviews the cases. The evaluation set
#    is the first trustworthy label the project has.</details>
#
# **Carry forward.** `out/cases.jsonl`. It is part of the specification and of the hand-over pack. Lab 2.4 runs
# three supplied cases, `prototype/cases_three.jsonl`.
