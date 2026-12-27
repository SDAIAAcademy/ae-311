# Shaping the Build: Product Sense and Delivery Practice: labs

Hands-on notebooks for the SDAIA Academy course **AE-311 Shaping the Build: Product Sense and Delivery Practice**. Every lab works on **the leak-report assistant** that a fictional regional water utility in three cities (the case organisation) asked for: a request memo, 1,200 synthetic leak reports in Arabic and English, two staff to interview, a workflow, a price sheet and a team that will run the system. Each lab starts from a supplied reference state, so none depends on an earlier one.

Most labs need **no model at all**: they are about what an engineer writes before and after the code. Two labs call a **free hosted model**, and both run without a key on a scripted stand-in. Nothing downloads or runs a model on your machine; a laptop CPU or a Colab CPU runtime is enough.

## Quick start

**Google Colab**
1. Open a notebook from the course page, or from the table below.
2. Optional: in the Secrets panel add `OPENROUTER_API_KEY` and turn on notebook access.
3. Run the first cell. It clones this repository; the labs use the Python standard library only.

**Local**
```bash
git clone https://github.com/SDAIAAcademy/ae-311
cd ae-311/labs
cp .env.example .env           # optional: paste a free key
uv sync                        # creates .venv from pyproject.toml (uv.lock pins every version)
uv run jupyter lab
```
Run `00_setup_check.ipynb` once before Day 1. It checks Python, the data files and one call to the model, or to its stand-in when no key is set.

## The model

| Setting (`.env`) | Default | Notes |
|---|---|---|
| `OPENROUTER_API_KEY` | empty | A free key from <https://openrouter.ai/keys>. Without one, labs 2.1 and 2.4 use the scripted stand-in and say so in their output |
| `AE311_MODEL` | `google/gemma-4-31b-it:free` | Any free model of the provider (an id ending in `:free`): <https://openrouter.ai/models?max_price=0> |
| `AE311_STANDIN` | `0` | `1` forces the scripted stand-in even when a key is set |
| `AE311_QUICK` | `0` | `1` shrinks the simulation of lab 3.2 from 5,000 draws to 500 |

Free models change often. If the default has gone, pick another free one and rerun the three cases of lab 2.4 before relying on it. The stand-in (`data/model_standin.json`) holds one scripted answer per prototype case; it lets the lab run in a room without a network, and its result (two of three cases pass) is the one the Day 3 slides quote. With a real model the result may differ: report what you measured.

## Notebooks

| Day | Session | Notebook | Calls a model |
|---|---|---|---|
| 0 | Setup | [`00_setup_check.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/00_setup_check.ipynb) | optional |
| 1 | The engineer's job before code | [`D1_1_request_memo.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_1_request_memo.ipynb) | no |
| 1 | Interviews about past behaviour | [`D1_2_interviews.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_2_interviews.ipynb) | no |
| 1 | Workflows and their exceptions | [`D1_3_workflow_map.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_3_workflow_map.ipynb) | no |
| 1 | Choosing the problem | [`D1_4_use_cases.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D1_4_use_cases.ipynb) | no |
| 2 | Specification as the deliverable | [`D2_1_specification.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_1_specification.ipynb) | yes: a tutor that asks questions |
| 2 | Acceptance criteria as evaluation cases | [`D2_2_evaluation_cases.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_2_evaluation_cases.ipynb) | no |
| 2 | Measurable criteria and honest results | [`D2_3_criteria_results.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_3_criteria_results.ipynb) | no |
| 2 | Prototype the riskiest assumption | [`D2_4_thin_prototype.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D2_4_thin_prototype.ipynb) | yes: the prototype |
| 3 | Minimum viable decisions | [`D3_1_decisions.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb) | no |
| 3 | The value case | [`D3_2_value_case.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb) | no |
| 3 | Talking to leaders | [`D3_3_leader_update.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb) | no |
| 3 | Hand-over | [`D3_4_handover.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb) | no |

Solutions are in `solutions/`, one notebook per lab. The interviews of lab 1.2 are played by a scripted interviewee (`data/interviews.json`): it answers a question about a past event with facts and a question about the future with an opinion, and the same questions always get the same answers.

## How a lab is built

- **Exercises** are functions that raise `NotImplementedError` until you write them. The cell after each exercise falls back to the reference answer when the function is not written, so a lab can always be run to its end.
- **Checks** (`U.check`) print pass or fail with a reason. They test the form of an answer (a number is present, an owner is inside the utility, a first action is an action); the trainer judges the substance.
- **What you write** is saved under `labs/out/` (ignored by git): the specification, the cases, the decision record, the value model, the update, the hand-over pack. These files are the starting point of the capstone repository.
- **The helper** is `water_utility.py` (`import water_utility as U`), standard library only.

## The coding agent in lab 2.4

Lab 2.4 gives a brief (`prototype/AGENT_BRIEF.md`) to a coding agent of your choice, which writes `prototype/mine/triage.py` from `prototype/SPEC.md`. Any free and open-source agent that works with a free hosted model will do, for example OpenCode (<https://opencode.ai>) or goose (<https://github.com/aaif-goose/goose>). The supplied `prototype/triage.py` is the reference: the lab runs on it when you have no agent or no time, and you explain every line of whichever one you use.

The user session of lab 2.4 is role-played in pairs: one partner plays the call-centre agent, from `prototype/persona_agent.md`, while the other shows the three proposals and takes notes. A participant working alone gets the scripted session that `water_utility.py` builds from the outputs, and the saved finding says which kind of session it reports. The capstone uses the same card for option A.

## Data

Everything under `data/` is synthetic and committed. `prepare_data.py` generates it again (seed 311): `uv run python prepare_data.py`. `prepare_scores.py` writes the stand-in model's severity scores for lab 2.3 (`data/severity_scores.csv`, seed 3112). The scores are simulated, drawn from the field supervisor's label. `prepare_replay.py`, run last, writes what the assistant would have proposed for each October report (`data/replay.csv`, for lab 3.1), with no model call. No name, number, address or account refers to a real person or place; the price sheet in `data/value_inputs.json` is the case's own, not a vendor's.

`data/reference/` holds the reference answers. The computed ones are written by the generator; the written ones (a problem statement, a runbook) are captured from the solutions by running a solution with `AE311_KEEP=1`.

## Editing the labs

The notebooks are generated from the percent-format sources in `labs/_src/` by `labs/_tools/py2nb.py` (`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions to `labs/solutions/`. Edit the sources, not the notebooks.

## Before and after the course

- `prework/README.md`: about two hours of guided pre-work.
- `capstone/README.md`: the four engagements to choose from, what the repository holds and how it is scored.
- `follow_up.md`: the follow-up task, tracked for three weeks after the course.
