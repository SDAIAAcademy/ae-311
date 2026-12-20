# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 3.3 · One page for the director
#
# Day 3 · Session 3 (Talking to leaders) · 25 min.
#
# The director of customer operations asked for a chatbot. You are about to tell her, on one page, that the evidence supports
# something else, that the first test half worked, and what you need from her. The page states what works, what
# does not, what the leak-report assistant cannot do, and the ask. Every number on it comes from the evidence pack.
#
# **AI policy.** An assistant may review the page for clarity. You write it, and you own every number.
#
# **Reference state.** `data/evidence.json` (the approved numbers), `templates/update_template.md`. Nothing from
# labs 3.1 and 3.2.
#
# **Tasks**
# - [ ] 1 · Read the evidence pack (3')
# - [ ] 2 · Headline and ask (6')
# - [ ] 3 · What works, with numbers (6')
# - [ ] 4 · What does not, and what it cannot do (6')
# - [ ] 5 · Trace the numbers and save (4')
# - [ ] ✱ Stretch · Write the three questions the finance lead will ask, with your answers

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
# ## 1 · The evidence pack (3')
#
# These are the numbers you may use, each with its source. A number that is not here is not on the page.

# %%
import re

ev = U.js("evidence")
U.table([{"what": e["name"], "value": f"{e['value']:,}" if isinstance(e["value"], int) else e["value"], "unit": e["unit"], "source": e["source"]}
         for e in ev["ledger"]], width=60)

# %% [markdown]
# ## 2 · Headline and ask (6')
#
# A director reads the first two lines and decides whether to read the rest. The headline is the recommendation,
# in one sentence, starting with a verb. The ask is the decision you need from her: an amount, a duration, an
# owner, and the line at which you would stop.
#
# ✏️ **Exercise** · Return both.

# %%
def headline_and_ask() -> dict:
    # BEGIN SOLUTION
    return {
        "headline": "Run an eight-week pilot of the leak-report assistant as a triage aid for your agents, not as a chatbot for customers.",
        "ask": "Approve SAR 60,000 and 8 weeks for a pilot on one shift, owned by the applications team, and agree now that we stop "
               "if agents accept fewer than 60% of proposals unchanged and right.",
    }
    # END SOLUTION


# %%
try:
    top = headline_and_ask()
except NotImplementedError:
    top = U.reference("d33_top")
U.keep("d33_top", top)
print(top["headline"], "\n\nThe ask.", top["ask"])
U.check(U.words(top["headline"]) <= 30, "the headline is one sentence of 30 words or fewer")
U.check(re.match(r"^(Run|Approve|Fund|Start|Pilot|Do not|Stop|Build|Pause)\b", top["headline"]) is not None, "the headline starts with what to do")
U.check(U.has_any(top["ask"], "SAR") and U.has_any(top["ask"], "week", "month"), "the ask states an amount and a duration")
U.check(U.has_any(top["ask"], "stop", "unless", "if "), "the ask says at which result you would stop")

# %% [markdown]
# ## 3 · What works, with numbers (6')
#
# ✏️ **Exercise** · Three points at most. Each is one claim with one or two numbers a reader could check. Plain
# words: the director does not need to know what a token is.

# %%
def what_works() -> list[str]:
    # BEGIN SOLUTION
    return [
        "The cost is real and measured: 272 of 861 crew trips in four weeks (31.6%) fixed nothing, and 26.3% of reports repeat a leak that already has a ticket.",
        "In the first test the assistant linked a repeat report to its open ticket, and the agent accepted the link in about five seconds.",
        "In the base case each successful task costs about SAR 20.67 and the assistant returns about SAR 8,283 a month; the chance of a positive month is 82%.",
    ]
    # END SOLUTION


# %%
try:
    works = what_works()
except NotImplementedError:
    works = U.reference("d33_works")
U.keep("d33_works", works)
print("\n".join("- " + w for w in works))
U.check(1 <= len(works) <= 3, "three points at most")
U.check(all(U.numbers_in(w) or U.has_any(w, "five", "two", "three") for w in works), "every point carries a number")

# %% [markdown]
# ## 4 · What does not work, and what it cannot do (6')
#
# This section is why she will believe the previous one. State the failure as plainly as the success, in the
# same size of type. Then say what the assistant cannot do and will not do, so that nobody promises it to the public.
#
# ✏️ **Exercise** · At least three points: the failed test, the uncertainty of the value, and the limits.

# %%
def what_does_not() -> list[str]:
    # BEGIN SOLUTION
    return [
        "It read a burst described in dialect in a voice note as medium. 2 of 3 test cases passed; the one that failed is the kind that matters most.",
        "The value is uncertain: in the low case the assistant loses SAR 23,587 a month, and it needs 907 reports a month to break even against 1,303 today.",
        "The assistant cannot decide alone. It does not reply to customers, close tickets or send crews; an agent confirms every proposal and reports of danger go to the supervisor.",
        "It cannot run on real reports yet: where the model may run is the data owner's decision.",
    ]
    # END SOLUTION


# %%
try:
    limits = what_does_not()
except NotImplementedError:
    limits = U.reference("d33_limits")
U.keep("d33_limits", limits)
print("\n".join("- " + w for w in limits))
U.check(len(limits) >= 3, "three points or more")
U.check(any(U.has_any(w, "dialect", "voice") for w in limits), "the failed test is named: dialect, a voice note")
U.check(any(U.has_any(w, "cannot", "does not") for w in limits), "it says what the system cannot or does not do")
U.check(any(U.has_any(w, "low case", "uncertain", "loses", "break even", "break-even") for w in limits), "it states the uncertainty of the value")

# %% [markdown]
# ## 5 · Trace the numbers and save (4')
#
# The cell assembles the page, counts its words, looks for jargon and looks up every number in
# the approved numbers: the evidence pack and the reference figures behind it.

# %%
nxt = "In 8 weeks you receive the share of proposals accepted, by language, and a recommendation to go on or to stop."
page = "\n".join([
    "# Update for the Director of Customer Operations · leak-report assistant", "", top["headline"], "", "**The ask.** " + top["ask"], "",
    "## What works", "", *("- " + w for w in works), "", "## What does not work, and what the assistant cannot do", "", *("- " + w for w in limits), "",
    "## What happens next", "", nxt, ""])
body = re.sub(r"[#*]", "", page)
JARGON = ["token", "prompt", "llm", "embedding", "json", " api", "fine-tun", "inference", "latency", "precision", "recall", "f1"]
found = [j.strip() for j in JARGON if j in body.lower()]
missing = U.untraced(body)
print(page)
print(f"{U.words(body)} words · jargon: {found or 'none'} · numbers not among the approved ones: {missing or 'none'}")
U.check(U.words(body) <= 350, "the update fits on one page: 350 words or fewer")
U.check(not found, "no jargon the director would have to look up")
U.check(not missing, "every number is an approved number")
U.save("update.md", page)

# %% [markdown]
# ## ✱ Stretch · The finance lead's three questions
#
# The finance lead will read this page with a pen. Write the three questions he asks, and your answers.

# %%
def finance_questions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"q": "What is the most we can lose?", "a": "The pilot's SAR 60,000. We stop at 8 weeks if fewer than 60% of proposals are accepted and right."},
        {"q": "What has to be true for this to pay?", "a": "Two things, each with the rest at our base case: the assistant flags more than about 31% of wasted trips in time (we assume 45%), and running it costs less than about SAR 27,300 a month (we assume 19,000). The pilot measures both."},
        {"q": "When does it pay back?", "a": "At the base case, 19.3 months after a full build. That is why we ask for a pilot and not for the build."},
    ]
    # END SOLUTION


try:
    for x in finance_questions():
        print("Q:", x["q"], "\nA:", x["a"], "\n")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the failed test go on the page at all?
#    <details><summary>Answer</summary>She will find out anyway, later and from somebody else. A page that states its own
#    failure is the one whose successes are believed.</details>
# 2. "It cannot decide alone" sounds like a weakness. Why state it?
#    <details><summary>Answer</summary>It is the design. Stated now, it stops the chatbot of the original request from
#    being promised to customers next month.</details>
# 3. The ask names a stop line. What does that give the director?
#    <details><summary>Answer</summary>A bounded decision: a known amount, a known duration, and an agreed result that ends
#    it. It is easier to say yes to something you know how to end.</details>
#
# **Carry forward.** `out/update.md`: the script of your ten minutes on capstone day starts from it.
