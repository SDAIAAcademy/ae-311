# Pre-work

Guided self-study before Day 1. Plan about two hours; bring the results with you.

## 1 · Read the case brief (20 minutes)

Salsabil Water Utility is a fictional regional water utility in three cities. Its director of customer
operations has asked for Balagh, an AI assistant for leak reports. During the course you
are the AI engineer sent to build it. You will meet a call-centre agent, a field supervisor,
the finance lead, the data owner and the lead of the team that would run the system.

Do not open `labs/data/interviews.json` or anything under `labs/data/reference/` before the course: they
hold the answers of the Day 1 labs.

## 2 · Run the setup check (20 minutes)

Open `labs/00_setup_check.ipynb` from the course page in Google Colab, or locally:

```
git clone https://github.com/SDAIAAcademy/ae-311
cd ae-311/labs
uv sync
uv run jupyter lab
```

The labs use the Python standard library only. The last cell says whether a model key is set. A key is
optional: without one, the two labs that call a model use a scripted stand-in.

## 3 · A coding agent and a free model key (40 minutes)

For lab 2.4 you build a thin prototype with a coding agent. Install one and make sure it can edit a file in
a folder of yours:

- an open coding agent, such as OpenCode or goose, pointed at a free hosted model; or
- any commercial coding agent your employer's data rules allow.

Create a free model key (for example at openrouter.ai), copy `labs/.env.example` to `labs/.env` and paste
the key. Everything in the labs is synthetic, so nothing confidential is sent anywhere. Do not paste data
from your workplace into any of these tools.

## 4 · One past project (30 minutes)

Choose one application you built or helped to build. Write half a page, by hand or typed, without an
assistant:

1. Who asked for it, and in which words?
2. What did the people who were meant to use it do before it existed?
3. What happened after it was delivered? Give one number if you have one.
4. Which belief turned out to be wrong, and when did you find out?

You will use it in the first session of Day 1 and it can become your capstone case.

## 5 · Skim two readings (20 minutes)

- Nielsen Norman Group, "Interviewing Users": https://www.nngroup.com/articles/interviewing-users/
- Michael Nygard, "Documenting Architecture Decisions": https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
