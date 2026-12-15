"""Write data/severity_scores.csv for Lab 2.3: the stand-in model's scores on the October reports.

Standard library only, seed 3112, the same bytes on every run:

    uv run prepare_scores.py        (from labs/, after prepare_data.py)

For each of the 1,200 synthetic reports it records the language, the channel, the severity the duty
supervisors gave it (the label) and `score`: how sure a stand-in model is that the report is high severity,
from 0 to 1. The scores are simulated, not produced by a language model: they are drawn so that the
stand-in reads standard Arabic and English well, dialect less well and mixed text and typed-up voice notes
worst, as the prototype of Lab 2.4 suggests. Everything is invented.
"""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path

SEED = 3112
LABS = Path(__file__).resolve().parent
DATA = LABS / "data"

# how much harder the stand-in finds each kind of text (0 = easy)
HARD_LANGUAGE = {"ar_msa": 0.0, "en": 0.0, "ar_dialect": 0.85, "mixed": 1.4}
HARD_CHANNEL = {"phone": 0.0, "app_form": 0.0, "whatsapp_text": 0.2, "whatsapp_voice": 0.9}
CENTRE = {"high": 2.4, "medium": -1.1, "low": -2.6, "none": -3.2}


def main() -> Path:
    rng = random.Random(SEED)
    with open(DATA / "reports.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        hard = HARD_LANGUAGE[r["language"]] + HARD_CHANNEL[r["channel"]]
        sev = r["true_severity"]
        z = rng.gauss(CENTRE[sev] - hard if sev == "high" else CENTRE[sev] + 0.4 * hard, 1.15)
        out.append({"report_id": r["report_id"], "week": r["week"], "language": r["language"], "channel": r["channel"],
                    "label_severity": sev, "score": f"{1 / (1 + math.exp(-z)):.3f}"})
    p = DATA / "severity_scores.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    return p


if __name__ == "__main__":
    print("wrote", main().relative_to(LABS).as_posix())
