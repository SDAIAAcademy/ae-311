# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# %% [markdown]
# # Setup check
#
# Run this once before Day 1. It reads the case data, asks the scripted interviewee one question and calls the
# model once (the free hosted model when a key is set, the scripted stand-in otherwise). Nothing here is graded.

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

import json
import water_utility as U

# %%
print("Python", sys.version.split()[0])
U.check(sys.version_info >= (3, 11), "Python 3.11 or later")
rows = U.reports()
U.check(len(rows) == 1200, "the 1,200 leak reports load")
print(rows[0]["text"])
U.check(U.ask("agent", "What happened last week?")["fact"] == "N1", "the scripted interviewee answers")

# %%
call = U.model()
reply = call([{"role": "system", "content": "Return one JSON object."},
              {"role": "user", "content": json.dumps({"id": "P1", "report": "leak at the kerb", "open_tickets": []})}])
print(reply[:200])
print("A key is set: labs 2.1 and 2.4 will call the hosted model." if U.has_key() else
      "No key: labs 2.1 and 2.4 will use the scripted stand-in. Every lab still runs.")
