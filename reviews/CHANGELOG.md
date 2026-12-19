# Changelog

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
