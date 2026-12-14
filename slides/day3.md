---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.1.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-311/slides/day3.html"
---

# Shaping the Build: Product Sense and Delivery Practice

## Day 3: Decide, communicate and hand over

Decide with numbers and ranges, tell leaders plainly, and leave a system others can run

#### [day3#title] Decide, communicate and hand over

*SDAIA Academy · Shaping the Build: Product Sense and Delivery Practice*

Day 3: Decide with numbers and ranges, tell leaders plainly, and leave a system others can run

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-311

#### [day3#agenda] Decide, communicate and hand over

*Today*

- **Session 1 · Minimum viable decisions**: Decide late what is cheap to change, decide carefully what is not, and write down why
- **Session 2 · The value case**: Cost per successful task, benefit per task, ranges for what is uncertain and the volume at which it pays
- **Session 3 · Talking to leaders**: One page a director can act on: the answer first, what works, what does not, and the ask
- **Session 4 · Hand-over**: A system is handed over when its new owners can run it, check it and switch it off

#### [day3#review-day-2] What can she report?

*Review of Day 2*

**Question:** The engineer's prototype failed the dialect case. She rewrote the instructions four times while looking at the three cases. Now all three pass. What can she report?

- A. Go: the riskiest assumption held
- B. Balagh now reads dialect with full accuracy
- C. It passes three cases it was tuned on; a finding needs cases it has not seen
- D. Stop: a prototype that needed tuning has failed

### Session 1: Minimum viable decisions

#### [day3#s1] Minimum viable decisions

*Session 1*

- Tell a reversible decision from an irreversible one
- Name who decides each kind
- Write a decision record with options and a trigger to revisit

#### [day3#not-all-decisions-equal] Decisions differ in what it costs to be wrong, and deserve different care

*Deciding under uncertainty*

- **Cheap to change.** Which model the prototype calls. Decide in five minutes, write one line, change it next week if the cases say so.
- **Costly or impossible to change.** Sending unmasked reports to a service outside the Kingdom. Data that has left cannot be recalled.

> **What goes wrong, both ways.** A week of meetings about a setting; a shrug about a choice nobody can undo.

#### [day3#three-tests-of-reversibility] Three questions tell you which kind of decision you are facing

*Reversible or irreversible*

| Question | Reversible | Irreversible |
| --- | --- | --- |
| What does undoing it cost? | Hours or days of the team's work | Months, a contract, or it cannot be undone |
| Who is affected before you undo it? | Nobody outside the team | Customers, staff, another organisation |
| Would you find out that it was wrong? | Yes: a test fails | Late, or only when harm appears |

> **One "irreversible" answer is enough.** Technical ease does not make a decision reversible: a schema change is one line of code and four months of vendor work.

#### [day3#five-decisions-sorted] Two are yours to take today; three are not yours to take alone

*Balagh's five decisions*

| Decision | Kind | Cost of reversing | Who decides |
| --- | --- | --- | --- |
| Which hosted model the assistant calls | reversible | hours: one setting, rerun the cases | the engineer |
| The words that make a report escalate | reversible | hours: edit a list, rerun the cases | the field supervisor |
| Unmasked text to a model outside the Kingdom | irreversible | cannot be undone | the data owner |
| Closing duplicate tickets with no person | irreversible | a leak nobody is sent to | the director |
| Three new fields in the ticket record | irreversible | months and a vendor contract | the applications team lead |

#### [day3#buy-reversibility] Good early design turns irreversible choices into reversible ones

*Design for changing your mind*

- **One function for the model:** the provider becomes a setting, not an architecture
- **Lists and rules in files:** the escalation words are edited by the person who knows them
- **A proposal beside the form, not inside the ticket:** no vendor change until the pilot has earned it
- **A switch:** severity proposals can be turned off for one kind of report without turning Balagh off

> **The minimum viable decision** is the smallest commitment that lets you learn the next thing.

#### [day3#decide-at-the-right-time] Decide the irreversible late enough to know, and early enough to still have the choice

*When to decide*

1. **Now** What must we learn first, and how?
2. **The pilot** Eight weeks of measured results
3. **The decision** Taken by its owner, on the record

- Name the **decider** and the **evidence they will want** today, even when the decision is months away
- A decision postponed without an owner is taken by default, by whoever acts first

#### [day3#decision-record-anatomy] A decision record is half a page: why the system is the way it is

*Decision records*

1. **Context:** the facts that force the decision
2. **Options:** at least two, each with its cost and its risk
3. **Decision:** what we do, and who decided
4. **Consequences:** what gets harder, what reversing would cost
5. **Revisit when:** the measured event that reopens it

- **Revisit when.** "The mask test finds any readable number, or names remain in more than 5% of sampled reports for 2 weeks running, or an internal model passes 80% of the evaluation cases."

> **Kept as Markdown files in the repository,** numbered, never deleted: a replaced record points to its successor.

#### [day3#record-only-what-matters] Write a record for what a newcomer would otherwise undo by accident

*How many records*

- **Deserves a record.** "An agent confirms every proposal." In a year somebody will propose removing the click to save time. The record tells them what the click is for.
- **Does not.** The name of a function, the model used this week, the wording of an instruction. The repository's history already says it.

> **What goes wrong.** Forty records nobody reads. Three that matter are read.

#### [day3#check-which-record] Which decision gets a record today?

*Checkpoint*

**Question:** Four decisions are open on Balagh this morning. Which one deserves a written decision record with a named decider?

- A. Whether masked report text may go to a model hosted outside the Kingdom
- B. Which free hosted model the prototype calls this week
- C. How the instruction that asks for a severity is worded
- D. What the function in the prototype file is called

#### [day3#lab-3-1] Five decisions, one record

Lab 3.1 · 25 min

Sort five design decisions into reversible and irreversible, name who decides each, and write a decision record for one.

[D3_1_decisions.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb)

- [ ] Read the five decisions (3 min)
- [ ] Sort them and name who decides (7 min)
- [ ] Write the decision record (10 min)
- [ ] Check the record (3 min)
- [ ] Save the record (2 min)
- [ ] ✱ Stretch: Write the record of the decision you would refuse to take alone

### Session 2: The value case

#### [day3#s2] The value case

*Session 2*

- Compute the cost per successful task
- Give ranges and a break-even point instead of one number
- Decide whether to proceed, with the assumptions stated

#### [day3#what-finance-asks] "Is it worth it?" has an answer in four numbers, not in one

*The question from finance*

- **Cost per successful task.** What one useful result costs
- **Net value, with a range.** What a month returns, low to high
- **Break-even.** The volume at which it pays
- **What it depends on.** The two inputs that move the answer

> **A spreadsheet is enough.** One row per input, three columns: low, base, high. The lab does the same in a notebook.

#### [day3#cost-per-successful-task] Divide the month's cost by the tasks that succeeded, not by the reports processed

*The unit that matters*

**SAR 20.67** per successful task, base case

- Month's cost: 1,303 reports at SAR 0.303 each, plus SAR 19,000 fixed
- Successes: 72% of reports, 938 a month
- A proposal the agent has to correct costs the same and produces nothing

> **What goes wrong.** "Cost per request" flatters a system that is often wrong. Per report, Balagh costs SAR 14.88; per useful result, SAR 20.67.

#### [day3#where-the-cost-is] The model's price is the smallest cost on the page

*Reading the cost*

| Item | Value |
| --- | --- |
| Running the system (fixed) | SAR 14.58 |
| The agent's review | SAR 0.30 |
| The model's tokens | SAR 0.003 |

Cost per report in the base case. Fixed: SAR 19,000 a month over 1,303 reports. Prices are the case's own price sheet.

> **Ask what the fixed cost holds:** hosting, somebody on call, the weekly review, keeping the evaluation set alive. That is the system; the model is a part.

#### [day3#benefit-per-task] The benefit is wasted trips avoided and minutes saved, and only successes earn it

*The other side*

| Part | Per report, base case | From |
| --- | --- | --- |
| Wasted trips avoided | 0.227 wasted trips per report × 72% success × 45% addressable × SAR 280 | measured · uncertain · uncertain · uncertain |
| Agent minutes saved | 72% success × 1.0 minute × SAR 0.90 | uncertain · uncertain · measured |
| **Benefit per report** | **SAR 21.24** |  |

> **Label every input** as measured or uncertain. The uncertain ones are where the range comes from, and what a pilot is for.

#### [day3#ranges-not-points] One number hides what you do not know; three show it

*Ranges instead of point estimates*

| Case | Reports a month | Success rate | Monthly net |
| --- | --- | --- | --- |
| Low | 1,108 | 55% | SAR -23,587 |
| Base | 1,303 | 72% | SAR 8,283 |
| High | 1,694 | 85% | SAR 60,934 |

> **What goes wrong.** "It saves SAR 8,283 a month" becomes a promise. "Between a loss of 23,587 and a gain of 60,934, most likely near 8,000" is a forecast.

#### [day3#break-even-and-simulation] It breaks even at 907 reports a month, and is positive in 82% of simulated cases

*Two more readings of the same model*

- **Break-even volume:** 907 reports a month; Salsabil has 1,303
- **Payback** of the SAR 160,000 one-off cost: 19.3 months at the base case
- **Break-even success rate:** 50%; the base case assumes 72%

- **5,000 draws.** Each uncertain input drawn between its low and high. Monthly net positive in **82%** of draws; from SAR -5,072 (5th percentile) to SAR 19,674 (95th), median 6,589.

> **Break-even turns an argument into a check:** nobody can verify "it will be worth it"; anybody can count whether reports exceed 907 a month.

#### [day3#what-it-depends-on] Two inputs move the answer most, and the reviewers' time hardly moves it

*Sensitivity*

| Item | Value |
| --- | --- |
| Addressable share | 20,870 |
| Fixed monthly cost | 18,000 |
| Cost of a crew trip | 15,333 |
| Reports a month | 12,270 |
| Success rate | 11,532 |
| Minutes saved | 1,435 |
| Review seconds | 586 |

Change in monthly net (SAR) when one input moves from its low to its high value and the others stay at base.

#### [day3#proceed-pilot-stop] The value case ends in a decision with its assumptions and a stop line

*The decision*

- **Proceed.** Build and roll out. Not here: the low case loses money and payback is over a year.
- **Pilot.** Eight weeks that measure the two inputs the answer depends on. The reference decision.
- **Stop.** Not here: the base case is positive and most draws are too.

> **Stop if:** after 8 weeks agents accept fewer than 60% of proposals unchanged and right, or fewer than 35% of wasted trips had a cause Balagh flagged.

#### [day3#check-cost-per-task] What does one successful task cost?

*Checkpoint*

**Question:** An assistant handles 1,000 requests a month. 70% succeed. Each request costs SAR 0.30 in model and review time, and running the system costs SAR 13,700 a month. What is the cost per successful task?

- A. SAR 0.30
- B. SAR 14.00
- C. SAR 19.57
- D. SAR 20.00

#### [day3#lab-3-2] The value case with ranges

Lab 3.2 · 25 min

Cost the value case with cost per successful task, ranges and a break-even point, find the inputs the result depends on, and decide whether to proceed.

[D3_2_value_case.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb)

- [ ] Read the inputs: measured and uncertain (3 min)
- [ ] Cost per successful task (6 min)
- [ ] Monthly net and break-even (6 min)
- [ ] Low, base, high and the simulation (5 min)
- [ ] Decide, state assumptions, save (5 min)
- [ ] ✱ Stretch: Find the success rate at which the base case breaks even

### Session 3: Talking to leaders

#### [day3#s3] Talking to leaders

*Session 3*

- Lead with the recommendation and the ask
- Say plainly what the system cannot do
- Use only numbers a reader can trace

#### [day3#answer-first] You found it in one order; a leader needs it in the opposite one

*The order of the page*

- **The order you lived it.** The memo, the interviews, the map, the candidates, the specification, the prototype, the value case and, at the end, the recommendation.
- **The order she reads it.** The recommendation. The ask. What works. What does not. What happens next. The method only if she asks.

> **She may read two lines.** Those two lines must be enough to decide, or to know what to ask.

#### [day3#works-does-not-ask] An update says what works, what does not, and what you need

*The three parts*

- **What works.** Three points at most. Each one claim, one or two numbers, a source.
- **What does not.** The failed test and the uncertainty, in the same size of type as the successes.
- **The ask.** One decision: an amount, a duration, an owner, and the result at which you stop.

> **What goes wrong.** An update with no ask is a report. The reader thanks you and nothing happens.

#### [day3#the-ask] A good ask is a decision the reader can take today and knows how to end

*The ask*

Prompt for From the reference update:

```text
Approve SAR 60,000 and 8 weeks
for a pilot on one shift, owned by the applications team,
and agree now that we stop if agents accept fewer than 60% of proposals unchanged and right.
```

Amount and duration · Scope and owner · Stop line

> **The stop line is what makes yes easy.** The most she can lose and the day she will know are both on the page.

#### [day3#say-what-it-cannot-do] State the limits yourself, before somebody promises them away

*Saying what the system cannot do*

- "It read a burst described in dialect in a voice note as medium."
- "Balagh cannot decide alone. It does not reply to customers, close tickets or send crews."
- "It cannot run on real reports yet: where the model may run is the data owner's decision."
- "The value is uncertain: in the low case it loses SAR 23,587 a month."

> **A limit stated is a design.** A limit discovered by a customer is an incident.

#### [day3#plain-words] Write in the words of the reader's job, not of yours

*The reader's words*

| You would say | She needs to read |
| --- | --- |
| The model misclassified an out-of-distribution dialect sample | It read a burst described in dialect as a medium leak |
| 67% pass rate on the evaluation set | 2 of 3 test cases passed; the one that failed matters most |
| Human-in-the-loop with a confidence threshold | An agent confirms every proposal before a ticket is saved |
| P(net > 0) = 0.82 under triangular priors | Across the range of what we do not yet know, it pays in about four cases out of five |

> **The test:** could she repeat your sentence to the chief executive?

#### [day3#numbers-they-can-trace] Every number on the page is one the reader could trace

*Numbers*

- Take numbers from the **evidence pack**, never from memory
- Give a count with its whole: "272 of 861", not "about a third"
- One or two numbers per point; the rest stay in the appendix
- A range where there is one: low, base, high

- **What the lab does.** It lists every number in your page and looks each one up in `data/evidence.json`. A number it cannot find is a typing error, a rounding nobody approved, or an invention.

#### [day3#three-readers] Three leaders read the same page with three different questions

*The panel on capstone day*

- **The director.** What exactly am I deciding, and what do I tell people who expected a chatbot?
- **The finance lead.** What is the most we can lose, and what has to be true for it to pay?
- **The data owner.** What leaves the utility, what survives the mask, and who signed for it?

> **Write the answers before the questions are asked.** The stretch of the lab does it for finance.

#### [day3#check-opening-line] Which opening line?

*Checkpoint*

**Question:** The engineer's one-page update to the director starts with one sentence. Which should it be?

- A. Over three days we interviewed staff, mapped the workflow and built a prototype.
- B. Run an eight-week pilot of Balagh as a triage assistant for your agents, not as a chatbot for customers.
- C. Balagh reached 67% accuracy on the evaluation set with an open-weight model.
- D. Unfortunately the chatbot you asked for is not feasible.

#### [day3#lab-3-3] One page for the director

Lab 3.3 · 25 min

Write a one-page update for the utility's director stating what works, what does not and the ask, with every number traced to the evidence pack.

[D3_3_leader_update.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb)

- [ ] Read the evidence pack (3 min)
- [ ] Headline and ask (6 min)
- [ ] What works, with numbers (6 min)
- [ ] What does not, and what it cannot do (6 min)
- [ ] Trace the numbers and save (4 min)
- [ ] ✱ Stretch: Write the three questions the finance lead will ask, with your answers

### Session 4: Hand-over

#### [day3#s4] Hand-over

*Session 4*

- Write runbook entries with a trigger, a first action and an owner
- Assign owners inside the receiving team
- Write exit criteria and state when a person must review

#### [day3#handed-over-means] A system is handed over when its new owners can run it, check it and switch it off without you

*What hand-over means*

- **Run it.** A runbook: what to do when something goes wrong, and who does it.
- **Check it.** The evaluation set and a weekly review: is it still good enough?
- **Switch it off.** Exit criteria agreed in advance, and a form that works without it.

> **What goes wrong.** A demonstration, a repository link and a phone number. Six months later nobody dares to touch it and nobody dares to stop it.

#### [day3#planned-from-the-start] Most of the hand-over pack was written on Day 1 and Day 2

*Hand-over starts on the first day*

| In the pack | Where it came from |
| --- | --- |
| Who operates it | The "operates" row of the users section (lab 2.1) |
| The evaluation set | The acceptance criteria as cases (lab 2.2) |
| What may leave, and the mask test | The data record (lab 2.3) |
| What it never does | The non-goals (lab 2.1) and the harm marks (lab 1.3) |
| Why it is built this way | The decision records (lab 3.1) |
| Runbook, owners, exit criteria | Today |

#### [day3#runbook-entry] A runbook entry is read during a shift, by somebody who did not build the system

*Runbooks*

| When this happens | First action | Owner | Escalate to | A person reviews |
| --- | --- | --- | --- | --- |
| Agents correct the severity on more than a third of dialect reports in a week | Switch severity proposals off for dialect and voice-note reports; keep location and duplicate proposals on | Call-centre agent | Field supervisor | yes |
| The model key appears in a screenshot in a chat group | Revoke the key and issue a new one within the hour; the form works without Balagh meanwhile | Applications team lead | Data owner | no |

> **The first action is something to do,** not something to study. "Investigate the cause" comes after the system is safe.

#### [day3#evaluation-set-is-an-asset] The evaluation set is run on every change and grows with every surprise

*The evaluation set after hand-over*

1. **A change** A new model version, a new instruction, a new escalation word
2. **Run the set** Every escalation passes; 80% overall; no language below 70%
3. **A surprise** A wrong proposal in the pilot becomes a new case, with its reason

> **The provider will change the model.** When it does, the team that owns the set knows within an hour whether Balagh still works. The team without one finds out from customers.

#### [day3#owners-in-the-receiving-team] Every asset has one named owner who stays

*Ownership*

| Asset | Owner |
| --- | --- |
| Evaluation set | Field supervisor: he decides the expected records |
| Instructions, escalation list, runbook, model key, link to the work-order system | Applications team lead |
| Weekly quality review | Call-centre agent |
| Classification register entry | Data owner |

> **Not owners:** "the vendor", "the project", "IT", and the engineer who built it. An owner is a person who has said yes, in person.

#### [day3#exit-criteria] Agree on the results that pause or end the system before anybody has something to defend

*Exit criteria*

- **Pause** severity proposals if agents correct more than 33% of them on dialect or voice-note reports in any 1 week
- **Switch off** if fewer than 60% of proposals are accepted unchanged and right over 4 consecutive weeks
- **Switch off at once** if 1 wrong duplicate link leaves a severe leak without a crew
- **Retire** if the monthly net value is negative for 3 months running

> **Each has a number, a period and an owner.** Switching off is then a result of the plan, not a defeat.

#### [day3#when-a-person-reviews] Say when a person must look, in words an agent on shift can apply

*Human review*

- Every proposal, before the ticket is saved
- Every report that mentions danger: the supervisor, day and night
- Every proposed duplicate link for a report marked high
- A weekly sample of 20 accepted proposals

- **A confirmation is not a review.** In the session of lab 2.4 the agent confirmed an easy-looking proposal in seconds, without checking it. The weekly sample exists because of that.

#### [day3#train-the-receiving-team] Train on the failures, with the real form, before the first shift

*Training the receiving team*

- **10 minutes.** What Balagh does and the three things it never does.
- **25 minutes.** Twelve reports on the real form; four carry a wrong proposal to catch.
- **15 minutes.** The two runbook entries an agent owns, played once each.
- **10 minutes.** How to report a wrong proposal so that it becomes a case.

> **The applications team gets a different hour:** run the evaluation set, rotate the key, switch one kind of proposal off.

#### [day3#check-who-owns-the-set] Who owns the evaluation set?

*Checkpoint*

**Question:** The pilot is over and the engineer leaves next week. Who should own Balagh's evaluation set?

- A. The engineer, who wrote the cases and knows them best
- B. The model provider, who knows when the model changes
- C. The field supervisor, who decides what the expected record of a case is
- D. Nobody: the cases served the prototype and are finished

#### [day3#lab-3-4] Runbook, owners, exit criteria

Lab 3.4 · 25 min

Draft the runbook, owners and exit criteria for the supplied prototype, state when a person must review its output, then choose the capstone engagement.

[D3_4_handover.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb)

- [ ] Read the incidents and the team (3 min)
- [ ] Runbook entries (8 min)
- [ ] Owners (4 min)
- [ ] Exit criteria and human review (6 min)
- [ ] Choose the capstone engagement and save (4 min)
- [ ] ✱ Stretch: Plan a one-hour training session for the agents

#### [day3#day-3-recap] A decision, a number with its range, a page and a pack

*Day 3 recap*

- **Decisions.** Take the reversible ones; record the irreversible ones with their decider.
- **Value.** Cost per successful task, a range, a break-even point, the two inputs that matter.
- **Leaders.** The recommendation first; the failure and the limits stated; one ask.
- **Hand-over.** A runbook, owners who stay, exit criteria, when a person reviews.

#### [day3#capstone-kickoff] Tomorrow: ten minutes to recommend, five to answer

*Capstone kickoff*

1. The recommendation and the ask (1 minute)
2. The problem, from evidence (2 minutes)
3. What you specified and tested, as it went (3 minutes)
4. The value case and what it depends on (2 minutes)
5. Limits, owners and the stop line (2 minutes)

- **The repository.** The specification with ten cases or more, the prototype with its finding, the value model, the hand-over pack. Public, with no real personal data and no secret. The structure is in `labs/capstone/README.md`.

> **Starting points.** Your own documents from the twelve labs, or the reference versions in `labs/data/reference/` and `labs/prototype/`.

#### [day3#tomorrow-capstone] Bring a recommendation you would sign

*Tomorrow · Capstone*

Prepare the repository and the ten minutes. Rehearse once aloud with a timer. Write down the three questions you least want to be asked, and answer them.
