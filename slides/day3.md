---
course: "Shaping the Build: Product Sense and Delivery Practice"
code: "AE-311"
version: "2027.4.0"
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
- **Session 4 · Hand-over**: A system is handed over when its new owners can run it, check it and switch it off, and know what its evidence covers

#### [day3#review-day-2] What can she report?

*Review of Day 2*

**Question:** The engineer's prototype failed the dialect case. She rewrote the instructions four times while looking at the three cases. Now all three pass. What can she report?

- A. Go: the riskiest assumption held
- B. The leak-report assistant now reads dialect with full accuracy
- C. It passes three cases it was tuned on; a finding needs cases it has not seen
- D. Stop: a prototype that needed tuning has failed

### Session 1: Minimum viable decisions

#### [day3#s1] Minimum viable decisions

*Session 1*

- Tell a reversible decision from an irreversible one
- Name who decides each kind
- Write a decision record with options and a trigger to revisit

Course map: Day 3 of 3, session 1 of 4

#### [day3#not-all-decisions-equal] How long do you give each of these decisions?

*Two decisions this morning*

- **Which model the prototype calls.** **Five minutes.** Write one line; change it next week if the cases say so.
- **Sending unmasked reports abroad.** **As long as its owner needs.** Data that has left cannot be recalled.

> What it costs to be wrong sets how much care a decision deserves.

#### [day3#three-tests-of-reversibility] Three questions tell you which kind of decision you are facing

*Which kind is it?*

| Question | Reversible | Irreversible |
| --- | --- | --- |
| What does undoing it cost? | Hours or days of the team's work | Months, a contract, or it cannot be undone |
| Who is affected before you undo it? | Nobody outside the team | Customers, staff, another organisation |
| Would you find out that it was wrong? | Yes: a test fails | Late, or only when harm appears |

> One "irreversible" answer is enough.

#### [day3#five-decisions-sorted] Which of these may you take today, alone?

*The assistant's five decisions*

| Decision | Kind | Cost of reversing | Who decides |
| --- | --- | --- | --- |
| Which hosted model the assistant calls | reversible | hours: one setting, rerun the cases | the engineer |
| The words that make a report escalate | reversible | hours: edit a list, rerun the cases | the field supervisor |
| Unmasked text to a model outside the Kingdom | irreversible | cannot be undone | the data owner |
| Closing duplicate tickets with no person | irreversible | a leak nobody is sent to | the director |
| Three new fields in the ticket record | irreversible | months and a vendor contract | the applications team lead |

#### [day3#buy-reversibility] Good early design turns irreversible choices into reversible ones

*Design for changing your mind*

- **One function for the model:** the provider becomes a setting
- **Lists and rules in files,** edited by the person who knows them
- **A proposal beside the form, not inside the ticket,** until a pilot, a short trial on real reports, has earned the vendor change
- **A switch:** severity proposals can be turned off for one kind of report

> Each is a minimum viable decision: the smallest commitment that lets you learn the next thing.

#### [day3#decide-at-the-right-time] Decide the irreversible late enough to know, and early enough to still have the choice

*When to decide*

1. **Now** What must we learn first?
2. **The pilot** Eight weeks of measured results
3. **The decision** Taken by its owner, on the record

- Today, name the **decider** and the **evidence they will want**
- A decision postponed without an owner is taken by whoever acts first

#### [day3#decision-record-anatomy] A decision record says why the system is the way it is

*Half a page*

1. **Context:** the facts that force the decision
2. **Options:** at least two, each with its cost and its risk
3. **Decision:** what we do, and who decided
4. **Consequences:** what gets harder, what reversing would cost
5. **Revisit when:** the measured event that reopens it

- **From the reference record.** "The mask test finds any readable number, ... or an internal model passes 80% of the evaluation cases."

#### [day3#check-which-record] Which decision gets a record today?

*Checkpoint*

**Question:** Four decisions are open on the assistant this morning. Which one deserves a written decision record with a named decider?

- A. Whether masked report text may go to a model hosted outside the Kingdom
- B. Which free hosted model the prototype calls this week
- C. How the instruction that asks for a severity is worded
- D. What the function in the prototype file is called

#### [day3#lab-3-1] Five decisions, one record

Lab 3.1 · 25 min

Sort five design decisions into reversible and irreversible, name who decides each, and write a decision record for one.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_1_decisions.ipynb)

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

Course map: Day 3 of 3, session 2 of 4

#### [day3#what-finance-asks] "Is it worth it?" has an answer in four numbers, not in one

*The question from finance*

- **Cost per successful task.** What one useful result costs
- **Net value, with a range.** What a month returns, low to high
- **Break-even.** The volume at which it pays
- **What it depends on.** The inputs that move the answer

#### [day3#cost-per-successful-task] Divide the month's cost by the tasks that succeeded, not by the reports processed

*The unit that matters*

**SAR 20.67** per successful task in the base case, our best estimate of every input

- **Cost:** 1,303 reports at SAR 0.303 each, plus SAR 19,000 fixed
- **Successes:** 72% of reports, 938 a month, accepted unchanged and right
- A proposal the agent corrects costs the same and produces nothing

#### [day3#where-the-cost-is] Where does the money go for one report?

*Reading the cost*

| Item | Value |
| --- | --- |
| The model's price | SAR 0.003 |
| The agent's review | SAR 0.30 |
| Running the system (fixed) | SAR 14.58 |

Base case: SAR 19,000 fixed a month over 1,303 reports. Prices are the case's own.

> The price everybody argues about is the smallest cost on the page.

#### [day3#benefit-per-task] The benefit is wasted trips avoided and minutes saved, and only successes earn it

*The other side*

| Part | Per report, base case | Measured by anybody? |
| --- | --- | --- |
| Wasted trips avoided | 0.227 wasted trips per report × 72% success × 45% addressable × SAR 280 | only the 0.227 |
| Agent minutes saved | 72% success × 1.0 minute × SAR 0.90 | only the SAR 0.90 |
| **Benefit per report** | **SAR 21.24** |  |

Addressable: wasted trips whose cause the assistant flags before a crew leaves.

#### [day3#ranges-not-points] One number hides what you do not know; three show it

*Ranges instead of point estimates*

| Case | Reports a month | Success rate | Monthly net |
| --- | --- | --- | --- |
| Base | 1,303 | 72% | SAR 8,283 |
| Low | 1,108 | 55% | SAR -23,587 |
| High | 1,694 | 85% | SAR 60,934 |

#### [day3#break-even-and-simulation] How many reports does it need, and how sure are we?

*Two more readings of the same model*

- **Break-even volume:** 907 reports a month; the utility has 1,303
- **Break-even success rate:** 50%; the base case assumes 72%
- **Payback:** the SAR 160,000 one-off cost returns in 19.3 months

- **5,000 simulated cases.** Each uncertain input drawn between its low and high. The net is positive in **82%**; nine in ten fall between SAR -5,072 and 19,674, the median at 6,589.

#### [day3#what-it-depends-on] Which input moves the answer most?

*What to measure next*

| Item | Value |
| --- | --- |
| Addressable share | 20,870 |
| Fixed monthly cost | 18,000 |
| Cost of a crew trip | 15,333 |
| Reports a month | 12,270 |
| Success rate | 11,532 |
| Minutes saved | 1,435 |
| Review seconds | 586 |

Sensitivity: the change in monthly net (SAR) when one input moves from low to high and the others stay at base.

#### [day3#proceed-pilot-stop] The value case ends in a decision

*What you recommend*

- **Proceed.** Build it and roll it out. **Not here:** the low case loses money and payback takes over a year.
- **Stop.** Spend nothing more. **Not here:** the base case is positive, and so are most simulated cases.
- **Pilot.** Pay to learn what is uncertain. **Here:** eight weeks that measure the two inputs the answer depends on.

> **Stop line,** the result that ends it: after 8 weeks, under 60% of proposals accepted unchanged and right.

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

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_2_value_case.ipynb)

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

Course map: Day 3 of 3, session 3 of 4

#### [day3#answer-first] You found it in one order; a leader needs it in another

*The order of the page*

- **The order you lived it.** The memo, the interviews, the map, the candidates, the specification, the prototype, the value case, the recommendation.
- **The order she reads it.** The recommendation. The ask. What works. What does not. What happens next. The method only if she asks.

#### [day3#works-does-not-ask] An update says what works, what does not, and what you need

*The three parts*

- **What works.** Three points at most: one claim each, one or two numbers, a source.
- **What does not.** The failed test and the uncertainty, in the same size of type as the successes.
- **The ask.** One decision for her to take.

#### [day3#the-ask] What is missing from this ask?

*The third part*

"We would like your support to continue exploring this promising direction."

Prompt for From the reference update:

```text
Approve SAR 60,000 and 8 weeks
for a pilot on one shift, owned by the applications team,
and agree now that we stop if agents accept fewer than 60% of proposals unchanged and right.
```

Amount and duration · Scope and owner · Stop line

> A good ask is a decision she can take today, and knows how to end.

#### [day3#say-what-it-cannot-do] State the limits yourself, before somebody promises them away

*Saying what the system cannot do*

- "It read a burst described in dialect in a voice note as medium."
- "The assistant cannot decide alone. It does not reply to customers, close tickets or send crews."
- "It cannot run on real reports yet: where the model may run is the data owner's decision."
- "The value is uncertain: in the low case it loses SAR 23,587 a month."

#### [day3#plain-words] Write in the words of the reader's job, not of yours

*The reader's words*

| You would say | She needs to read |
| --- | --- |
| 67% pass rate on the evaluation set | 2 of 3 test cases passed; the one that failed matters most |
| Human in the loop with a confidence threshold | An agent confirms every proposal before a ticket is saved |
| 82% of simulated draws have a positive net | Across what we do not yet know, it pays in about four cases out of five |

#### [day3#numbers-they-can-trace] Every number on the page is one the reader could trace

*Numbers*

- Take numbers from the evidence pack, the list of approved numbers with their sources, never from memory
- Give a count with its whole: "272 of 861", not "about a third"
- One or two numbers per point; a range where there is one

- **What the lab does.** It looks up every number in your page in the evidence pack and the reference figures behind it. One it cannot find is a typing error, an unapproved rounding or an invention.

#### [day3#check-opening-line] Which opening line?

*Checkpoint*

**Question:** The engineer's one-page update to the director starts with one sentence. Which should it be?

- A. Over three days we interviewed staff, mapped the workflow and built a prototype.
- B. Run an eight-week pilot of the leak-report assistant as a triage aid for your agents, not as a chatbot for customers.
- C. The assistant reached 67% accuracy on the evaluation set with a free hosted model.
- D. Unfortunately the chatbot you asked for is not feasible.

#### [day3#lab-3-3] One page for the director

Lab 3.3 · 25 min

Write a one-page update for the utility's director stating what works, what does not and the ask, with every number traced to the evidence pack.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_3_leader_update.ipynb)

- [ ] Read the evidence pack (3 min)
- [ ] Headline and ask (6 min)
- [ ] What works, with numbers (6 min)
- [ ] What does not, and what it cannot do (6 min)
- [ ] Trace the numbers and save (4 min)
- [ ] ✱ Stretch: Write the three questions the finance lead will ask, with your answers

### Session 4: Hand-over

#### [day3#s4] Hand-over

*Session 4*

- Write runbook entries with a trigger, a first action and an owner inside the receiving team
- State the intended use and what the evidence does not cover, and agree output format changes with the systems that read it
- Write exit criteria and state when a person must review

Course map: Day 3 of 3, session 4 of 4

#### [day3#handed-over-means] A system is handed over when its new owners can run it, check it and switch it off without you

*What hand-over means*

- **Run it.** A runbook: what to do when something goes wrong, and who does it.
- **Check it.** The evaluation set and a weekly review: is it still good enough?
- **Switch it off.** Exit criteria, the results that end it, and a form that works without it.

#### [day3#runbook-entry] A runbook entry is read during a shift, by somebody who did not build the system

*Two entries*

| When this happens | First action | Owner | Escalate to |
| --- | --- | --- | --- |
| Agents correct the severity on more than a third of dialect reports in a week | Switch severity proposals off for dialect and voice notes; keep the others on | Call-centre agent | Field supervisor |
| The model's access key appears in a screenshot in a chat group | Revoke the key and issue a new one within the hour | Applications team lead | Data owner |

> The first action is something to do, not something to study.

#### [day3#evaluation-set-is-an-asset] The evaluation set is run on every change and grows with every surprise

*After hand-over*

1. **A change** A new model version, instruction or escalation word
2. **Run the set** Every escalation passes; 80% overall; no language below 70%
3. **A surprise** A wrong proposal becomes a new case, with its reason

#### [day3#owners-in-the-receiving-team] Every asset has one named owner who stays

*Ownership*

| Asset | Owner |
| --- | --- |
| Evaluation set | Field supervisor |
| Instructions, escalation list, runbook, access key, link to the work-order system | Applications team lead |
| Weekly quality review | Call-centre agent |
| Classification register entry | Data owner |

#### [day3#exit-criteria] Agree on the results that pause or end the system before anybody has something to defend

*Switching it off*

- **Pause** severity proposals if agents correct more than 33% of them on dialect or voice-note reports in any 1 week
- **Switch off** if fewer than 60% of proposals are accepted unchanged and right over 4 consecutive weeks
- **Switch off at once** if 1 wrong duplicate link leaves a severe leak without a crew

#### [day3#when-a-person-reviews] Say when a person must look, in words an agent on shift can apply

*Human review*

- Every proposal, before the ticket is saved
- Every report that mentions danger: the supervisor, day and night
- Every proposed duplicate link for a report marked high

- **A confirmation is not a review.** In yesterday's session the agent confirmed a proposal in seconds, without checking it.

> **So also:** a weekly sample of 20 accepted proposals.

#### [day3#intended-use-and-evidence] What is the assistant for, and what has been tested?

*The last page of the pack*

| In the pack | For the assistant |
| --- | --- |
| Intended use | Proposals that an agent confirms, for leak reports in four kinds of text |
| Scope of evidence | 1,200 October reports, the evaluation cases, one user session |
| Not covered | Use without an agent; voice notes from another transcription service; replies to customers |
| Before any new use | Run the evaluation set on the new reports, and update this section |

#### [day3#format-change-with-readers] We rename one value in the output and in the cases, and every case still passes. What breaks?

*Changing the output*

Severity `none` becomes `no_crew`.

**The weekly report's count drops to zero.** The output is an interface: other systems read it.

1. **List the readers** The ticket form, the medium queue, the weekly report
2. **Announce, then run both** A version field; old and new values for two weeks
3. **Retire the old** Once each reader's owner confirms

#### [day3#check-who-owns-the-set] Who owns the evaluation set?

*Checkpoint*

**Question:** The pilot is over and the engineer leaves next week. Who should own the assistant's evaluation set?

- A. The engineer, who wrote the cases and knows them best
- B. The model provider, who knows when the model changes
- C. The field supervisor, who decides what the expected record of a case is
- D. Nobody: the cases served the prototype and are finished

#### [day3#lab-3-4] Runbook, owners, exit criteria

Lab 3.4 · 25 min

Draft the runbook, owners and exit criteria for the supplied prototype, state when a person must review its output, then choose the capstone engagement.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-311/blob/main/labs/D3_4_handover.ipynb)

- [ ] Read the incidents and the team (3 min)
- [ ] Runbook entries (8 min)
- [ ] Owners (4 min)
- [ ] Exit criteria and human review (6 min)
- [ ] Choose the capstone engagement and save (4 min)
- [ ] ✱ Stretch: Plan a one-hour training session for the agents

#### [day3#day-3-recap] A decision, a number with its range, a page and a pack

*Day 3 recap*

- **Decisions.** Take the reversible ones; record the irreversible ones with their decider.
- **Value.** Cost per successful task, a range, a break-even, the inputs that matter.
- **Leaders.** The recommendation first; the failure and the limits stated; one ask.
- **Hand-over.** A runbook, owners who stay, exit criteria, the scope of evidence.

#### [day3#tomorrow-capstone] Bring a recommendation you would sign

*Tomorrow · Capstone*

Ten minutes to recommend, five to answer: the ask, the problem, what you tested, the value case, limits and owners. Rehearse once aloud with a timer, and answer the three questions you least want to be asked.

The repository's structure is in `labs/capstone/README.md`.
