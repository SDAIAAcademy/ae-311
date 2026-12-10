# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Lab 2.3 · Classify the data and record what leaves
#
# Day 2 · Session 3 (Data, permissions and classification) · 25 min.
#
# Balagh touches fourteen kinds of data. You classify each with the four national levels, say whether it is
# personal data and whether it may leave the utility, record what each of three flows carries, and test a mask
# on twenty reports. The memo said "the reports contain nothing sensitive". This lab is the answer.
#
# **AI policy: AI-tutor.** An assistant may explain a level. The classification is the data owner's decision;
# your proposal is checked against her register.
#
# **Reference state.** `data/data_items.csv`, `data/mask_samples.json`, the register in
# `data/reference/classification.json`. Nothing from labs 2.1 and 2.2.
#
# **Tasks**
# - [ ] 1 · Read the fourteen data items (4')
# - [ ] 2 · Classify each one (8')
# - [ ] 3 · Record what leaves in three flows (6')
# - [ ] 4 · Write and test the mask (5')
# - [ ] 5 · Save the data record (2')
# - [ ] ✱ Stretch · Say what the log of the prototype may keep, and for how long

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
# ## 1 · The fourteen items (4')
#
# The national Data Classification Policy has four levels, by the impact of unauthorised disclosure: **Top
# Secret**, **Secret**, **Restricted** and **Public**. Data nobody has classified is handled as Restricted
# until somebody does. Separately, the Personal Data Protection Law asks whether an item is **personal data**:
# does it identify a person, alone or with other data?

# %%
import re

items = U.table_file("data_items")
U.table(items, width=60)

# %% [markdown]
# ## 2 · Classify each one (8')
#
# ✏️ **Exercise** · For every item return `level` (`Public`, `Restricted`, `Secret`, `Top Secret`), `personal`
# (True or False) and `may_leave`: `yes` (as it is), `masked` (only after masking or cutting it down to what
# the task needs) or `no` (never; the task must do without it).

# %%
def classify() -> dict:
    # BEGIN SOLUTION
    R = lambda personal, may_leave: {"level": "Restricted", "personal": personal, "may_leave": may_leave}
    P = {"level": "Public", "personal": False, "may_leave": "yes"}
    return {
        "D01": R(True, "no"), "D02": R(True, "masked"), "D03": R(True, "masked"), "D04": R(True, "masked"), "D05": R(True, "masked"),
        "D06": R(True, "no"), "D07": R(True, "masked"), "D08": R(True, "no"), "D09": P, "D10": R(False, "masked"),
        "D11": {"level": "Secret", "personal": False, "may_leave": "no"}, "D12": R(True, "no"), "D13": P, "D14": P,
    }
    # END SOLUTION


# %%
REG = U.reference("classification")
try:
    mine = classify()
except NotImplementedError:
    mine = {k: {f: v[f] for f in ("level", "personal", "may_leave")} for k, v in REG.items()}
diff = [k for k in REG if any(mine[k][f] != REG[k][f] for f in ("level", "personal", "may_leave"))]
for k in diff:
    print(f"{k} · you: {mine[k]} · register: {REG[k]['level']}, personal {REG[k]['personal']}, may leave {REG[k]['may_leave']} · {REG[k]['reason']}")
agree = len(REG) - len(diff)
print(f"\nYou agree with the data owner's register on {agree} of {len(REG)} items.")
U.check(set(mine) == set(REG), "all fourteen items are classified")
U.check(agree >= 11, "you agree with the register on at least 11 of 14 items")
U.check(mine["D11"]["level"] in ("Secret", "Top Secret") and mine["D11"]["may_leave"] == "no", "the pipe network map is Secret or higher and never leaves")
U.check(not any(v["personal"] and v["may_leave"] == "yes" for v in mine.values()), "no personal data leaves as it is")
U.check(all(mine[k]["level"] == "Public" for k in ("D09", "D13", "D14")), "what is already published is Public")

# %% [markdown]
# Where you disagree with the register, the register is not the law: it is the decision of the data
# owner, and a disagreement is a question for her, written into the specification's open questions.
#
# ## 3 · What leaves, in three flows (6')
#
# The prototype moves data in three directions: to the **hosted model** (outside the utility), into the
# **work-order system** (inside) and into its own **log** (inside, but kept).
#
# ✏️ **Exercise** · For each flow return the ids of the items it carries. Send the hosted model the least that
# lets it do the task.

# %%
def flows() -> dict:
    # BEGIN SOLUTION
    return {
        "hosted_model": ["D05", "D07", "D09", "D10", "D13"],          # masked report text and transcript, district, ticket summaries, the category list
        "work_order_system": ["D02", "D03", "D04", "D05", "D07", "D09", "D10", "D13"],  # where these already live
        "log": ["D05", "D07", "D09", "D13"],                           # masked text only, with the proposal
    }
    # END SOLUTION


# %%
try:
    flow = flows()
except NotImplementedError:
    flow = U.reference("d23_flows")
U.keep("d23_flows", flow)
name = {i["id"]: i["item"] for i in items}
for f, ids in flow.items():
    print(f"\n{f}")
    for k in ids:
        print(f"  {k} {name[k]:42} {REG[k]['level']:10} {'MASK FIRST' if REG[k]['may_leave'] == 'masked' and f != 'work_order_system' else ''}")
out = flow["hosted_model"]
U.check(set(flow) == {"hosted_model", "work_order_system", "log"}, "three flows")
U.check(not any(REG[k]["may_leave"] == "no" for k in out), "nothing the register forbids goes to the hosted model")
U.check("D05" in out or "D07" in out, "the model receives the report text: without it there is no task")
U.check(not {"D01", "D06", "D08", "D11", "D12"} & set(flow["log"]), "the log keeps no name, recording, photo, map or roster")
U.check(not {"D11", "D12"} & set(flow["work_order_system"]), "the network map and the crew roster are not copied into tickets")
U.check(len(out) <= 6, "the hosted model gets six items or fewer: the least that does the task")

# %% [markdown]
# ## 4 · Write and test the mask (5')
#
# "Masked" is a promise that code has to keep. Twenty synthetic reports hold mobile numbers, account numbers
# (`ACC-` and six digits) and short addresses (four capital letters and four digits).
#
# ✏️ **Exercise** · Write `mask(text)`: replace each of the three by `[MOBILE]`, `[ACCOUNT]` and `[ADDRESS]`.
# Run it, read what still gets through, and improve it.

# %%
def mask(text: str) -> str:
    # BEGIN SOLUTION
    text = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))          # numbers typed with Arabic-Indic digits
    text = re.sub(r"(?:\+?966\s?|0)5\d(?:\s?\d){7}", "[MOBILE]", text)          # 05..., +9665..., with or without spaces
    text = re.sub(r"\bACC-\d{6}\b", "[ACCOUNT]", text)
    return re.sub(r"\b[A-Z]{4}\d{4}\b", "[ADDRESS]", text)
    # END SOLUTION


# %%
samples = U.js("mask_samples")
try:
    masked = [mask(s["text"]) for s in samples]
except NotImplementedError:
    masked = [U.mask(s["text"]) for s in samples]
norm = lambda t: t.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")).replace(" ", "")
leaks = [(s["id"], x) for s, m in zip(samples, masked) for x in s["secrets"] if norm(x) in norm(m)]
names = [s["id"] for s, m in zip(samples, masked) if s["name"] and s["name"] in m]
for s, m in list(zip(samples, masked))[:5]:
    print(s["id"], "·", m)
print(f"\n{len(leaks)} numbers or addresses still readable: {leaks[:6]}")
print(f"{len(names)} reports still hold a person's name: {names}")
U.check(not leaks, "no mobile number, account number or short address survives the mask, in any of the twenty reports")

# %% [markdown]
# **Look at** the last line. Four reports still carry a name ("This is Abu Fulan ..."). A pattern cannot find
# names. That is a **residual risk**: you write it into the data record, and the data owner decides whether
# masked text may go to a model outside the utility at all. Until she does, the prototype runs on synthetic
# reports only.
#
# ## 5 · Save the data record (2')

# %%
record = ["# Balagh · data record", "", "| Item | Level | Personal | May leave | Reason |", "|---|---|---|---|---|"]
record += [f"| {i['id']} {i['item']} | {mine[i['id']]['level']} | {'yes' if mine[i['id']]['personal'] else 'no'} | {mine[i['id']]['may_leave']} | {REG[i['id']]['reason']} |"
           for i in items]
record += ["", "## Flows", ""] + [f"- {f}: " + ", ".join(f"{k} {name[k]}" for k in ids) for f, ids in flow.items()]
record += ["", "## Mask test", "", f"- Twenty reports: {len(leaks)} numbers or addresses readable after the mask.",
           f"- Residual risk: {len(names)} reports still hold a person's name; patterns do not find names.",
           "- Decision pending with the data owner: whether masked text may be processed outside the utility."]
U.save("data_record.md", "\n".join(record) + "\n")

# %% [markdown]
# ## ✱ Stretch · The log
#
# The log is the copy everybody forgets. Say what it keeps, what it never keeps, for how long, and who may
# read it.

# %%
def log_rule() -> str:
    # BEGIN SOLUTION
    return ("The log keeps the masked report text, the proposal, the agent's correction and the ticket id for 90 days, then deletes them. "
            "It never keeps a name, a mobile number, a recording or a photo. The applications team and the data owner may read it.")
    # END SOLUTION


try:
    print(log_rule())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Nobody has classified the voice-note transcripts. How are they handled?
#    <details><summary>Answer</summary>As Restricted, until somebody classifies them. Unclassified is not Public.</details>
# 2. The mask passes its test. May real reports now go to a hosted model?
#    <details><summary>Answer</summary>Not on your decision. Names survive, and whether masked Restricted text may leave is
#    the data owner's call. It is an open question in the specification, with her name on it.</details>
# 3. Why does the hosted model not get the pipe network map, which would help with duplicates?
#    <details><summary>Answer</summary>It is classified Secret and the task can be done without it. Usefulness does not lower
#    a level.</details>
#
# **Carry forward.** `out/data_record.md`: section 5 of the specification. Lab 2.4 uses the supplied mask.
