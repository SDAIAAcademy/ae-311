# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 3.2 · The value case with ranges
#
# Day 3 · Session 2 (The value case) · 25 min.
#
# Finance will ask one question: is it worth it? You answer with a small model, not a slogan: the cost of one
# successful task, the monthly net value, the volume at which it breaks even, a range for every input nobody
# has measured, and the two inputs the answer depends on most. Then you decide whether to proceed, and say on
# which assumptions.
#
# **AI policy.** An assistant may check your arithmetic. You own every number and can derive each by hand.
#
# **Reference state.** `data/value_inputs.json`, `data/reference/value.json`. Nothing from Day 2. The same
# model fits in a spreadsheet: one row per input, three columns for low, base and high.
#
# **Tasks**
# - [ ] 1 · Read the inputs: measured and uncertain (3')
# - [ ] 2 · Cost per successful task (6')
# - [ ] 3 · Monthly net and break-even (6')
# - [ ] 4 · Low, base, high and the simulation (5')
# - [ ] 5 · Decide, state assumptions, save (5')
# - [ ] ✱ Stretch · Find the success rate at which the base case breaks even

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
# ## 1 · The inputs (3')
#
# Two kinds. **Measured**: counted in the reports or read from a price sheet. **Uncertain**: nobody knows yet, so
# each has three values, ordered from the worst case for the value to the best. A **success** is a report for
# which the agent accepted the proposal unchanged and it was right.

# %%
import random

inp = U.js("value_inputs")
print(inp["note"], "\n")
for k, v in inp["measured"].items():
    print(f"measured   {k:28} {v}")
for k, v in inp["uncertain"].items():
    print(f"uncertain  {k:28} low {v[0]:>8}   base {v[1]:>8}   high {v[2]:>8}")
print(f"one-off    {'build and integration (SAR)':28} low {inp['one_off_sar'][0]:>8}   base {inp['one_off_sar'][1]:>8}   high {inp['one_off_sar'][2]:>8}")


def scenario(i: int) -> dict:
    """One flat set of inputs: i is 0 (low), 1 (base) or 2 (high)."""
    return {**inp["measured"], **{k: v[i] for k, v in inp["uncertain"].items()}, "one_off_sar": inp["one_off_sar"][i]}


base = scenario(1)

# %% [markdown]
# ## 2 · Cost per successful task (6')
#
# The cost of a month is every report's variable cost plus the fixed cost of running the system. The variable
# cost of a report is the model's price for its tokens plus the agent's seconds of review. Divide the month's
# cost by the number of **successful** tasks, not by the number of reports: a proposal the agent has to correct
# is a cost with no result.
#
# ✏️ **Exercise** · Write the two functions. `s` is a scenario: `s["reports_per_month"]`, `s["success_rate"]`,
# `s["tokens_in_per_report"]`, `s["price_in_sar_per_million"]` (and the two `_out_` twins),
# `s["review_seconds_per_report"]`, `s["agent_cost_sar_per_minute"]`, `s["fixed_monthly_sar"]`.

# %%
def variable_cost_per_report(s: dict) -> float:
    # BEGIN SOLUTION
    model = (s["tokens_in_per_report"] * s["price_in_sar_per_million"] + s["tokens_out_per_report"] * s["price_out_sar_per_million"]) / 1e6
    return model + s["review_seconds_per_report"] / 60 * s["agent_cost_sar_per_minute"]
    # END SOLUTION


def cost_per_successful_task(s: dict) -> float:
    # BEGIN SOLUTION
    month = s["reports_per_month"] * variable_cost_per_report(s) + s["fixed_monthly_sar"]
    return month / (s["reports_per_month"] * s["success_rate"])
    # END SOLUTION


# %%
V = U.reference("value")
try:
    var, cpst = variable_cost_per_report(base), cost_per_successful_task(base)
except NotImplementedError:
    var, cpst = V["base"]["variable_cost_per_report"], V["base"]["cost_per_successful_task"]
model_only = (base["tokens_in_per_report"] * base["price_in_sar_per_million"] + base["tokens_out_per_report"] * base["price_out_sar_per_million"]) / 1e6
print(f"Model price per report:      SAR {model_only:.4f}")
print(f"Variable cost per report:    SAR {var:.3f}")
print(f"Cost per successful task:    SAR {cpst:.2f}")
U.check(abs(var - V["base"]["variable_cost_per_report"]) < 0.002, "the variable cost per report matches the reference")
U.check(abs(cpst - V["base"]["cost_per_successful_task"]) < 0.02, "the cost per successful task matches the reference")

# %% [markdown]
# **Look at** the three lines. The model's price is a fraction of a halala per report. The agent's review is a
# hundred times that, and the fixed cost of running the system is most of the SAR 20 per successful task. The
# price list of the model is the input people argue about and the one that matters least here.
#
# ## 3 · Monthly net and break-even (6')
#
# The benefit of a report has two parts: wasted crew trips avoided, and agent minutes saved. Both happen only
# when the task succeeds.
#
# - avoided trips per report = `wasted_per_report` × `success_rate` × `addressable_share`, each worth `dispatch_cost_sar`
# - minutes saved per report = `success_rate` × `minutes_saved_per_success`, each worth `agent_cost_sar_per_minute`
#
# ✏️ **Exercise** · Write the benefit per report, the monthly net (benefit minus cost) and the break-even
# volume: the number of reports a month at which the net is zero.

# %%
def benefit_per_report(s: dict) -> float:
    # BEGIN SOLUTION
    trips = s["wasted_per_report"] * s["success_rate"] * s["addressable_share"] * s["dispatch_cost_sar"]
    minutes = s["success_rate"] * s["minutes_saved_per_success"] * s["agent_cost_sar_per_minute"]
    return trips + minutes
    # END SOLUTION


def monthly_net(s: dict) -> float:
    # BEGIN SOLUTION
    n = s["reports_per_month"]
    return n * benefit_per_report(s) - (n * variable_cost_per_report(s) + s["fixed_monthly_sar"])
    # END SOLUTION


def break_even_reports(s: dict) -> float:
    # BEGIN SOLUTION
    return s["fixed_monthly_sar"] / (benefit_per_report(s) - variable_cost_per_report(s))
    # END SOLUTION


# %%
def _ref_net(s):  # the same formulas, kept here so that later cells run when the exercise is not done
    b = s["wasted_per_report"] * s["success_rate"] * s["addressable_share"] * s["dispatch_cost_sar"] + \
        s["success_rate"] * s["minutes_saved_per_success"] * s["agent_cost_sar_per_minute"]
    v = (s["tokens_in_per_report"] * s["price_in_sar_per_million"] + s["tokens_out_per_report"] * s["price_out_sar_per_million"]) / 1e6 + \
        s["review_seconds_per_report"] / 60 * s["agent_cost_sar_per_minute"]
    return s["reports_per_month"] * (b - v) - s["fixed_monthly_sar"]


try:
    net, be = monthly_net(base), break_even_reports(base)
    net_fn = monthly_net
except NotImplementedError:
    net, be, net_fn = V["base"]["monthly_net"], V["base"]["break_even_reports"], _ref_net
print(f"Monthly net, base case:      SAR {net:,.0f}")
print(f"Break-even volume:           {be:,.0f} reports a month (the utility has {base['reports_per_month']:,})")
print(f"Payback of the one-off cost: {base['one_off_sar'] / net:.1f} months")
U.check(abs(net - V["base"]["monthly_net"]) <= 2, "the monthly net of the base case matches the reference")
U.check(abs(be - V["base"]["break_even_reports"]) <= 1, "the break-even volume matches the reference")

# %% [markdown]
# ## 4 · Low, base, high and the simulation (5')
#
# One number hides what you do not know. Three scenarios show the span; a simulation shows how likely each part
# of the span is; changing one input at a time shows which uncertainty to buy down first. The cells are
# written: run them and read.

# %%
table = []
for name, i in (("low", 0), ("base", 1), ("high", 2)):
    s = scenario(i)
    table.append({"case": name, "reports": s["reports_per_month"], "success": s["success_rate"], "monthly net (SAR)": f"{net_fn(s):,.0f}"})
U.table(table)

rng = random.Random(311)
draws = U.pick(5000, 500)
nets = sorted(net_fn({**inp["measured"], **{k: rng.triangular(min(v[0], v[2]), max(v[0], v[2]), v[1]) for k, v in inp["uncertain"].items()}})
              for _ in range(draws))
q = lambda p: nets[int(p * (len(nets) - 1))]
p_pos = round(100 * sum(x > 0 for x in nets) / len(nets))
print(f"\n{draws:,} draws: the monthly net is positive in {p_pos}% of them; 5th percentile SAR {q(0.05):,.0f}, "
      f"median SAR {q(0.5):,.0f}, 95th percentile SAR {q(0.95):,.0f}")
ref_sim = V["simulation_quick" if U.QUICK else "simulation"]
U.check(abs(p_pos - ref_sim["p_positive_pct"]) <= 1, "the simulation agrees with the reference run")

# %%
swing = []
for k, v in inp["uncertain"].items():
    lo, hi = net_fn({**base, k: v[0]}), net_fn({**base, k: v[2]})
    swing.append({"input": k, "net at its low": f"{lo:,.0f}", "net at its high": f"{hi:,.0f}", "swing": round(hi - lo)})
swing.sort(key=lambda r: -r["swing"])
U.table(swing)
top2 = [r["input"] for r in swing[:2]]
print("\nThe result depends most on:", " and ".join(top2))

# %% [markdown]
# **Look at** the last table. The two inputs at the top are the ones nobody has measured and the ones a pilot
# can measure. The inputs at the bottom, among them the reviewers' seconds, barely move the result: do not
# spend the panel's time on them.
#
# ## 5 · Decide, state assumptions, save (5')
#
# Three options. **Proceed**: build and roll out. **Pilot**: a time-boxed test that measures the inputs the
# result depends on, with a line at which you stop. **Stop**.
#
# ✏️ **Exercise** · Return the decision, the reason in numbers, the assumptions it rests on (name the two inputs
# that matter most) and the measured result at which you would stop.

# %%
def decision() -> dict:
    # BEGIN SOLUTION
    V = U.reference("value")
    return {
        "decision": "pilot",
        "because": f"The base case nets SAR {V['base']['monthly_net']:,} a month and the simulation is positive in {V['simulation']['p_positive_pct']}% of draws, "
                   f"but the low case loses SAR {abs(V['low']['monthly_net']):,} a month and the one-off cost takes {V['base']['payback_months']} months to pay back.",
        "assumptions": ["addressable_share: the assistant flags the cause of 45% of wasted trips before a crew leaves",
                        "fixed_monthly_sar: the system can be run for about SAR 19,000 a month",
                        "success_rate: agents accept 72% of proposals unchanged and they are right"],
        "stop_if": "After 8 weeks, agents accept fewer than 60% of proposals unchanged and right, or fewer than 35% of wasted trips had a cause the assistant flagged",
    }
    # END SOLUTION


# %%
try:
    dec = decision()
except NotImplementedError:
    dec = U.reference("d32_decision")
U.keep("d32_decision", dec)
print(dec["decision"].upper(), "·", dec["because"])
print("Assumptions:", *("\n- " + a for a in dec["assumptions"]))
print("Stop if:", dec["stop_if"])
U.check(dec["decision"] == "pilot", "a positive base case with a losing low case and a payback of more than a year calls for a pilot, not a rollout and not a stop")
U.check(len(U.numbers_in(dec["because"])) >= 2 and not U.untraced(dec["because"]), "the reason carries at least two numbers from the model")
U.check(all(any(t in a for a in dec["assumptions"]) for t in top2), f"the assumptions name the two inputs the result depends on most: {', '.join(top2)}")
U.check(bool(U.numbers_in(dec["stop_if"])), "the stop line is a measured result")
U.save("value_decision.md", f"# Value case: {dec['decision']}\n\n{dec['because']}\n\n## Assumptions\n\n" + "\n".join("- " + a for a in dec["assumptions"]) +
       f"\n\n## Stop if\n\n{dec['stop_if']}\n\n## Scenarios\n\n" + "\n".join(f"- {r['case']}: SAR {r['monthly net (SAR)']} a month" for r in table) + "\n")

# %% [markdown]
# ## ✱ Stretch · The break-even success rate
#
# At the base volume and base values of everything else, which success rate makes the monthly net zero?

# %%
def break_even_success_rate(s: dict) -> float:
    # BEGIN SOLUTION
    n = s["reports_per_month"]
    per_success = s["wasted_per_report"] * s["addressable_share"] * s["dispatch_cost_sar"] + s["minutes_saved_per_success"] * s["agent_cost_sar_per_minute"]
    return (n * variable_cost_per_report(s) + s["fixed_monthly_sar"]) / (n * per_success)
    # END SOLUTION


try:
    print(f"Break-even success rate: {100 * break_even_success_rate(base):.0f}% (base case assumes {100 * base['success_rate']:.0f}%)")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why divide by successful tasks and not by reports?
#    <details><summary>Answer</summary>A proposal the agent corrects costs the same and produces nothing. Cost per report
#    flatters a system that is often wrong.</details>
# 2. The model's price doubles next quarter. What happens to the decision?
#    <details><summary>Answer</summary>Nothing: it is a fraction of a halala per report. The decision depends on the
#    addressable share and the fixed running cost.</details>
# 3. The finance lead asks for "the number". What do you give him?
#    <details><summary>Answer</summary>The base case, the range, the chance of a positive month, and the two inputs the
#    result depends on. One number without those is a promise you cannot keep.</details>
#
# **Carry forward.** `out/value_decision.md`. Lab 3.3 starts from the supplied evidence pack, `data/evidence.json`.
