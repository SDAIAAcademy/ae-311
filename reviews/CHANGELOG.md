# Changelog

## 2027.6.0 (2026-12-27)

Day 3, Session 1 now teaches the backtest: replaying the assistant on finished work before a pilot. Days, hours, outcomes and rubric are unchanged, and so is every existing answer key.

- Slides: four new ones, `replay-before-pilot`, `known-at-the-time`, `people-are-not-the-key` and `quality-time-cost`, between `buy-reversibility` and `decide-at-the-right-time`. Other Day 3 slides are shorter; what they lost is in the notes. No slide is removed.
- Lab 3.1 is now "Five decisions, a backtest, one record": sort the five decisions, choose what the replay may read, compare the assistant with the agents and the supervisor's label, choose go, narrow or stop by a rule set before the run, and record what the pilot covers. The record on unmasked text is the stretch task; its reference is unchanged.
- The severity scores are simulated and drawn from the supervisor's label. The lab and the slides say that they show how to run a backtest, not how good an assistant is.
- New: `labs/prepare_replay.py`, `data/replay.csv`, four reference files `d31_*.json`. The evidence pack gains two lines (225 of 347 disagreements, 153 of 272 wasted trips). Every other data file is the same, byte for byte.
- Notes of `benefit-per-task` and `what-it-depends-on`: the backtest gives a ceiling for the addressable share. The value case still assumes 45%.
- The number check of lab 3.3 also accepts the whole of a count in the evidence pack, such as the 347 in "225 of 347".
- Practice bank: `q-replay-01` to `q-replay-03`.
- After review: lab 3.1 gives the shape of the answers of tasks 1 and 4 to copy, and the cost row of `quality-time-cost` says that the 153 are wasted trips whose cause was flagged.

## 2027.5.0 (2026-12-22)

One change: the case no longer names a real messaging brand. No checkpoint, answer key or result changed.

- Slides (two notes), lab data, lab sources, solutions and the prototype's specification say "a messaging app".
- The channel codes in `reports.csv`, `severity_scores.csv` and the evaluation cases are now `text_message` and `voice_note`. All data files were written again by their scripts, and every lab was run before and after: only names differ, every figure is the same.

## 2027.4.0 (2026-12-20)

The course promises only what it has, and one stored answer is corrected. No outcome, calculation or practice question changes.

- Removed: the supervised written check, which had no paper. Its 20% of the marks goes to the other two parts in proportion: the capstone package is now 75% (was 60%), the live recommendation and questions 25% (was 20%). The points inside the rubric are unchanged, and so is passing: 70% overall and at least 60% on the capstone rubric. Day 1 stays AI-off.
- Fixed, lab 3.1: the stored answer (`data/reference/decisions.json`, written by `prepare_data.py`) named two deciders for three decisions, though the task asks for one. It now names one, as the solution does: the field supervisor (DD2), the director (DD4), the applications team lead (DD5). The lab prints the same as before.

## 2027.3.1 (2026-12-20)

Corrections after a check of every figure and claim against the labs. No data, calculation, answer key or outcome changed.

- The addressable share is now defined as the share of wasted trips whose cause the assistant flags before a crew leaves (`benefit-per-task`, `value_inputs.json`, lab 3.2). The old wording, "whose cause the assistant can see", could be counted in the reports and gave 84%, not the 45% assumed.
- Labs 3.2 and 3.3: the assumption is 45%, not "half". The assistant pays above about 31%, or below a running cost of about SAR 27,300 a month. The pilot measures both.
- `prototype/SPEC.md`: a name typed in a report is not masked, so it reaches the model.
- Lab 3.3 and `numbers-they-can-trace`: the check accepts the evidence pack and the reference figures behind it.
- Lab 3.1: one of the two reversible decisions is the engineer's, the other is the field supervisor's.
- Lab 1.3 and `invisible-control`: the call-backs are in no written procedure. They do have a system on the map.
- Voice notes: "many", not "mostly", come from the southern districts (`who-is-harmed`, the supervisor's interview, lab 1.3).
- `lab-3-4` and lab 3.4: agents act in two runbook entries, and own one.
- Trainer notes: `open-questions-have-owners` (sentence S4), `decision-record-anatomy` (two sections added to the format), `lab-1-3` (four shares and one gap), `exit-criteria` (no owner is named), `lab-2-4` (three minutes for the role-play in all).
- Practice bank: the stem of `q-interview-01` no longer asks for a frequency.
- `check-opening-line`: a shorter explanation, so that the answered checkpoint fits its slide.

## 2027.3.0 (2026-12-20)

Pacing revision: the content, the labs, the practice bank and every measured number are unchanged.

- Terms: 48 terms are each introduced once, in place, before any other slide uses them (`terms` in `course.json`). Day 1 opens with a course map and a short slide on what the course assumes (`course-map`, `course-assumes`).
- Slides build in the order they are spoken. Questions come before their answers, and the notes say what each press shows.
- Day 1: the example in `rank-by-risk` is now "every report is a leak that needs a crew", so that it no longer gives the checkpoint away.
- Day 2: `riskiest-first` and `jointly-infeasible` no longer mark the answer row; `agreed-error-allowance` starts from the director's sentence.
- Day 3: `the-ask` starts from a weak ask; `proceed-pilot-stop` shows the stop line; `format-change-with-readers` starts from the renamed value. `check-opening-line`: one wrong option says "a free hosted model".
- Slide notes point to other courses only for more depth.

## 2027.2.1 (2026-12-15)

Independent review of the track alignment.

- Prerequisites: AE-204 is named by its new title, "Software Engineering and Integration for AI Services".
- Speaker notes: what AE-204 teaches now (acceptance tests written first and kept from the agent, review by risk) on `spec-is-the-deliverable` and `brief-the-agent`; the national classification levels are FN-106's, applied in AE-207; Day 1 no longer says that viability is classification on Day 2.
- The specification's data constraint is measured by "a mask test on sampled reports", in `prototype/SPEC.md` and the solution of lab 2.1; the data record it named came from the removed lab 2.3.
- Practice bank: `q-value-04` has a fourth option; `q-handover-02`, `q-update-03` and `q-handover-05` no longer give the key away as the longest option.
- `.gitignore` ignores `labs/out/`, as the labs README already said.

## 2027.2.0 (2026-12-14)

- Day 2 Session 3 is now "Measurable criteria and honest results" (lab 2.3 "Results the owners can act on"): criteria named by instrument, threshold and data, for predictive and generative outputs; precision and recall said in counts a non-specialist can repeat; the overall figure and every segment that misses; two owners' limits that no threshold meets, put to them as one decision; an agreed error allowance. It replaces "Data, permissions and classification", which FN-106 and AE-207 teach; AE-207 is added to the prerequisites.
- New data: `labs/data/severity_scores.csv`, simulated scores of a stand-in model, written by `labs/prepare_scores.py` (seed 3112).
- Day 3 Session 4 adds the intended use and the scope of the evidence, and output format changes agreed with the systems that read the output.
- The specification's section 5 is now "Data" (levels as the data owner set them) and section 6 "Acceptance criteria and results"; the reference `prototype/SPEC.md` gains the measured form of AC3, its results and the owners' decision.
- Slides: eight slides removed or merged into neighbouring speaker notes and long callouts moved to the notes, to bring each day to 46 slides and about 2,500 words on the slides.
- Practice bank: two classification items removed; sixteen exam-style practice items added (36 in all).
- The case is named by description: "a regional water utility in three cities (the case organisation)", then "the utility"; the requested assistant is "the leak-report assistant", then "the assistant"; cities and districts are coded labels (City C1 to C3, District D-01 to D-12, short addresses DSTA to DSTL). The helper is now `labs/water_utility.py` and its settings `AE311_MODEL`, `AE311_STANDIN`, `AE311_QUICK` and `AE311_KEEP`. Data regenerated with the same seeds: every number is unchanged.
