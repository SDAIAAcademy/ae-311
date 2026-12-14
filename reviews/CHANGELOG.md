# Changelog

## 2027.2.0 (2026-12-14)

- Day 2 Session 3 is now "Measurable criteria and honest results" (lab 2.3 "Results the owners can act on"): criteria named by instrument, threshold and data, for predictive and generative outputs; precision and recall said in counts a non-specialist can repeat; the overall figure and every segment that misses; two owners' limits that no threshold meets, put to them as one decision; an agreed error allowance. It replaces "Data, permissions and classification", which FN-106 and AE-207 teach; AE-207 is added to the prerequisites.
- New data: `labs/data/severity_scores.csv`, simulated scores of a stand-in model, written by `labs/prepare_scores.py` (seed 3112).
- Day 3 Session 4 adds the intended use and the scope of the evidence, and output format changes agreed with the systems that read the output.
- The specification's section 5 is now "Data" (levels as the data owner set them) and section 6 "Acceptance criteria and results"; the reference `prototype/SPEC.md` gains the measured form of AC3, its results and the owners' decision.
- Slides: eight slides removed or merged into neighbouring speaker notes and long callouts moved to the notes, to bring each day to 46 slides and about 2,500 words on the slides.
- Practice bank: two classification items removed; sixteen exam-style practice items added (36 in all).
- The case is named by description: "a regional water utility in three cities (the case organisation)", then "the utility"; the requested assistant is "the leak-report assistant", then "the assistant"; cities and districts are coded labels (City C1 to C3, District D-01 to D-12, short addresses DSTA to DSTL). The helper is now `labs/water_utility.py` and its settings `AE311_MODEL`, `AE311_STANDIN`, `AE311_QUICK` and `AE311_KEEP`. Data regenerated with the same seeds: every number is unchanged.
