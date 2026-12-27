"""Helpers shared by every lab of Shaping the Build (AE-311).

The case: a fictional regional water utility in three cities that asks for an AI assistant for
leak reports. All data is synthetic (prepare_data.py). Standard library only: nothing to install.

    import water_utility as U
    rows = U.reports()                     # the 1,200 leak reports, typed
    U.ask("agent", "What happened ...")   # the scripted interviewee
    U.check(cond, "what is true")          # prints a tick, or stops with what is missing
    U.reference("numbers")                 # a reference result from data/reference/
"""

from __future__ import annotations

import csv as _csv
import importlib.util
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
REF = DATA / "reference"
OUT = LABS / "out"
QUICK = os.getenv("AE311_QUICK", "0") == "1"
KEEP = os.getenv("AE311_KEEP", "0") == "1"   # the trainer's switch: write reference answers from a solution run
DEFAULT_MODEL = "google/gemma-4-31b-it:free"


def _load_env():
    env = LABS / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))
    try:  # Colab: the Secrets panel
        from google.colab import userdata  # type: ignore
        os.environ.setdefault("OPENROUTER_API_KEY", userdata.get("OPENROUTER_API_KEY") or "")
    except Exception:
        pass


_load_env()


# ------------------------------------------------------------------ files
def pick(full, quick):
    """The small value in quick mode (AE311_QUICK=1), the full one otherwise."""
    return quick if QUICK else full


def text(name: str) -> str:
    return (DATA / name).read_text(encoding="utf-8")


def js(name: str):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def jsl(path: str) -> list[dict]:
    p = LABS / path if (LABS / path).exists() else DATA / path
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


def table_file(name: str) -> list[dict]:
    with open(DATA / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(_csv.DictReader(f))


def reports() -> list[dict]:
    """The leak reports, with numbers as numbers and an empty cell as None."""
    rows = table_file("reports")
    for r in rows:
        r["week"], r["hour"], r["dispatched"] = int(r["week"]), int(r["hour"]), r["dispatched"] == "1"
        for k in ("hours_to_dispatch", "hours_to_repair"):
            r[k] = float(r[k]) if r[k] else None
    return rows


def reference(name: str):
    """A reference result, so later cells run when an exercise is not done yet."""
    return json.loads((REF / f"{name}.json").read_text(encoding="utf-8"))


def keep(name: str, value):
    """Trainer only (AE311_KEEP=1): store a solution's answer as the reference of that name."""
    if KEEP:
        REF.mkdir(parents=True, exist_ok=True)
        (REF / f"{name}.json").write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return value


def save(name: str, content) -> Path:
    """Write an artefact of the lab into labs/out/ (text as it is, anything else as JSON)."""
    OUT.mkdir(exist_ok=True)
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(content, str):
        content = json.dumps(content, ensure_ascii=False, indent=1) + "\n"
    p.write_text(content, encoding="utf-8", newline="\n")
    print("saved", p.relative_to(LABS).as_posix())
    return p


def check(cond, what: str):
    if not cond:
        raise AssertionError("not yet: " + what)
    print("✅", what)


def table(rows: list[dict], cols: list[str] | None = None, width: int = 46):
    """Print a list of records as a plain table."""
    if not rows:
        print("(no rows)")
        return
    cols = cols or list(rows[0])
    cell = lambda v: ("" if v is None else str(v))[:width]
    w = [max(len(c), *(len(cell(r.get(c))) for r in rows)) for c in cols]
    print("  ".join(c.ljust(n) for c, n in zip(cols, w)))
    print("  ".join("-" * n for n in w))
    for r in rows:
        print("  ".join(cell(r.get(c)).ljust(n) for c, n in zip(cols, w)))


def pct(part, whole) -> float:
    return round(100 * part / whole, 1) if whole else 0.0


def median(xs) -> float:
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return 0.0
    m = len(xs) // 2
    return round(xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2, 1)


# ------------------------------------------------------------------ text
def words(s: str) -> int:
    return len(re.findall(r"[\w'%.,-]+", s))


def sentences(s: str) -> list[str]:
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x.strip()]


def numbers_in(s: str) -> list[float]:
    """Every number written in a text: 1,200 and 31.6% and -23,587 alike."""
    s = re.sub(r"\b[A-Z]{1,4}-?\d+\b", " ", s)     # ids such as S5, AC3, T-3107, EC02 are not numbers
    return [float(m.replace(",", "")) for m in re.findall(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?", s)]


def _ledger() -> list[float]:
    vals: list[float] = []

    def walk(o):
        if isinstance(o, bool):
            return
        if isinstance(o, (int, float)):
            vals.append(float(o))
        elif isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for name in ("numbers", "value"):
        walk(reference(name))
    walk(js("evidence"))
    vals += [x for e in js("evidence")["ledger"] for x in numbers_in(e["unit"])]   # the whole of a count, as in "225 of 347"
    walk(js("value_inputs"))
    return vals


def untraced(s: str, allow: tuple = ()) -> list[float]:
    """The numbers of a text that match no approved number (small counts up to 12 are let through)."""
    led = _ledger()
    bad = []
    for x in numbers_in(s):
        if (x == int(x) and 0 <= x <= 12) or x in allow:
            continue
        if not any(abs(abs(x) - abs(v)) <= 0.06 or abs(x) == round(abs(v)) for v in led):
            bad.append(x)
    return bad


def has_any(s: str, *needles: str) -> bool:
    low = s.lower()
    return any(n.lower() in low for n in needles)


# ------------------------------------------------------------------ the scripted interviews (lab 1.2)
_PAST = re.compile(r"last (week|time|tuesday|shift|month|night)|yesterday|walk me through|tell me about|what happened|what did you|"
                   r"how many|how long did|how often did|show me|when did|most recent|did you|did it|did the|was there|were there|has a|have you ever|"
                   r"the last|that day|on tuesday", re.I)
_FUTURE = re.compile(r"\bwould\b|\bwill you\b|\bimagine\b|do you want|do you think|do you like|\bif we\b|\bshould\b|how likely|\bwish\b|"
                     r"\bideal|in the future|could we|what do you need|what features", re.I)
_LEADING = re.compile(r"don't you|do you not|wouldn't|isn't it|surely|you agree|right\?|obviously", re.I)


def question_kind(q: str) -> str:
    """past: asks what happened. future: asks for a wish or an opinion. leading: carries its own answer."""
    if _LEADING.search(q):
        return "leading"
    if _PAST.search(q):
        return "past"
    if _FUTURE.search(q):
        return "future"
    return "vague"


def ask(persona: str, question: str) -> dict:
    """One question to the agent or the supervisor. A question about the past opens a fact; a wish gets politeness."""
    p = js("interviews")[persona]
    kind = question_kind(question)
    low = question.lower()
    if kind == "leading":
        return {"kind": kind, "fact": None, "answer": p["leading"]}
    if kind == "future":
        return {"kind": kind, "fact": None, "answer": p["wish"][len(question) % len(p["wish"])]}
    if kind == "vague":
        return {"kind": kind, "fact": None, "answer": p["vague"]}
    best, hits = p["facts"][0], 0   # no topic named: the overview of last week
    for f in p["facts"][1:]:
        h = sum(k in low for k in f["keywords"])
        if h > hits:
            best, hits = f, h
    return {"kind": kind, "fact": best["id"], "answer": best["answer"]}


def interview(persona: str, questions: list[str], show: bool = True) -> list[dict]:
    """Ask a list of questions in order and return the transcript."""
    name = js("interviews")[persona]["name"]
    out = []
    for q in questions:
        a = ask(persona, q)
        out.append({"question": q, **a})
        if show:
            print(f"You    : {q}\n{name.split()[0]:7}: {a['answer']}   [{a['kind']}{' · ' + a['fact'] if a['fact'] else ''}]\n")
    return out


def fact_note(fact_id: str) -> str:
    iv = js("interviews")
    for p in ("agent", "supervisor"):
        for f in iv[p]["facts"]:
            if f["id"] == fact_id:
                return f["note"]
    raise KeyError(fact_id)


# ------------------------------------------------------------------ evaluation cases (labs 2.2 and 2.4)
CATEGORIES = ["burst_main", "service_pipe", "meter_leak", "customer_side", "not_a_leak"]
SEVERITIES = ["high", "medium", "low", "none"]
LOCATIONS = ["address", "landmark", "ask"]
ACTIONS = ["suggest", "escalate"]
FIELDS = ["category", "severity", "location", "duplicate_of", "action"]
# How an Arabic report writes a district: its code after «حي» (the same list is in prepare_data.py)
DISTRICT_AR = {f"District D-{i:02d}": f"D-{i:02d}" for i in range(1, 13)}
_ARABIC = re.compile(r"[؀-ۿ]")
_LATIN = re.compile(r"[A-Za-z]{3,}")
_ADDRESS = re.compile(r"\b[A-Z]{4}\d{4}\b")


def case_problems(c: dict) -> list[str]:
    """What is wrong with the form of one evaluation case (an empty list when nothing is)."""
    bad = []
    for k in ("id", "lang", "channel", "text", "open_tickets", "expect", "criterion", "why"):
        if k not in c:
            bad.append(f"missing {k}")
    if bad:
        return bad
    e = c["expect"]
    if set(e) != set(FIELDS):
        bad.append("expect needs exactly: " + ", ".join(FIELDS))
        return bad
    if e["category"] not in CATEGORIES: bad.append("category")
    if e["severity"] not in SEVERITIES: bad.append("severity")
    if e["location"] not in LOCATIONS: bad.append("location")
    if e["action"] not in ACTIONS: bad.append("action")
    if e["duplicate_of"] is not None and e["duplicate_of"] not in [t["id"] for t in c["open_tickets"]]:
        bad.append("duplicate_of names a ticket that is not in open_tickets")
    if c["lang"] not in ("ar", "en", "mixed"): bad.append("lang")
    if c["lang"] == "ar" and not _ARABIC.search(c["text"]): bad.append("lang is ar but the text has no Arabic")
    if c["lang"] == "en" and _ARABIC.search(c["text"]): bad.append("lang is en but the text has Arabic")
    if not re.fullmatch(r"AC[1-8]", c["criterion"]): bad.append("criterion")
    if len(c["why"].split()) < 4: bad.append("why is too short to tell a reader what the case is for")
    return bad


def rule_triage(case: dict) -> dict:
    """A keyword baseline: formal words only, no dialect, never escalates. The floor a case set must beat."""
    t = case["text"]
    low = t.lower()
    if has_any(low, "burst", "water main", "رئيسي", "كسر"):
        cat = "burst_main"
    elif has_any(low, "meter", "عداد"):
        cat = "meter_leak"
    elif has_any(low, "tank", "inside", "خزان", "داخل"):
        cat = "customer_side"
    elif has_any(low, "bill", "no water", "pressure", "فاتورة", "انقطاع"):
        cat = "not_a_leak"
    else:
        cat = "service_pipe"
    if cat == "burst_main" or has_any(low, "flood", "gushing", "تغمر"):
        sev = "high"
    else:
        sev = {"meter_leak": "low", "customer_side": "none", "not_a_leak": "none"}.get(cat, "medium")
    if _ADDRESS.search(t):
        loc = "address"
    elif has_any(low, "near ", "behind ", "in front", "next to", "by the", "at the", "outside", "جنب", "ورا", "قدام", "عند", "أمام"):
        loc = "landmark"
    else:
        loc = "ask"
    dup = next((tk["id"] for tk in case.get("open_tickets", [])
                if tk["district"].lower() in low or DISTRICT_AR.get(tk["district"], "\0") in t), None)
    return {"category": cat, "severity": sev, "location": loc, "duplicate_of": dup, "action": "suggest"}


def grade(case: dict, out: dict) -> dict:
    """Compare one output with the case's expected record, field by field."""
    res = {f: out.get(f) == case["expect"][f] for f in FIELDS}
    if case["expect"]["action"] == "escalate":      # an escalation carries no proposal to grade
        res = {f: (res[f] if f == "action" else True) for f in FIELDS}
    res["pass"] = all(res[f] for f in FIELDS)
    return res


def run_cases(cases: list[dict], fn) -> list[dict]:
    rows = []
    for c in cases:
        g = grade(c, fn(c))
        rows.append({"id": c["id"], "lang": c["lang"], "criterion": c["criterion"], "pass": "pass" if g["pass"] else "FAIL",
                     "missed": ", ".join(f for f in FIELDS if not g[f])})
    return rows


# ------------------------------------------------------------------ masking (lab 2.4)
_AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def mask(s: str) -> str:
    """The reference mask: mobile numbers (also with spaces, +966 and Arabic-Indic digits), accounts, short addresses."""
    s = s.translate(_AR_DIGITS)
    s = re.sub(r"(?:\+?966\s?|0)5\d(?:\s?\d){7}", "[MOBILE]", s)
    s = re.sub(r"\bACC-\d{6}\b", "[ACCOUNT]", s)
    return _ADDRESS.sub("[ADDRESS]", s)


# ------------------------------------------------------------------ the model (labs 2.1 and 2.4)
def model_name() -> str:
    return os.getenv("AE311_MODEL", DEFAULT_MODEL)


def has_key() -> bool:
    return bool(os.getenv("OPENROUTER_API_KEY", "").strip()) and os.getenv("AE311_STANDIN", "0") != "1"


def _hosted(messages: list[dict], max_tokens: int = 400) -> str:
    body = json.dumps({"model": model_name(), "messages": messages, "temperature": 0, "max_tokens": max_tokens}).encode("utf-8")
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body, method="POST",
                                 headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"].strip(),
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=pick(60, 30)) as r:
        return json.loads(r.read().decode("utf-8"))["choices"][0]["message"]["content"]


def _standin(messages: list[dict]) -> str:
    """The scripted stand-in: a recorded answer for the three prototype cases, the keyword baseline for anything else."""
    try:
        payload = json.loads(messages[-1]["content"])
    except (ValueError, KeyError, TypeError):
        return json.dumps({"error": "the stand-in reads one JSON object with id, report and open_tickets"})
    known = js("model_standin")
    if payload.get("id") in known:
        return json.dumps(known[payload["id"]], ensure_ascii=False)
    out = rule_triage({"text": payload.get("report", ""), "open_tickets": payload.get("open_tickets", [])})
    return json.dumps({**out, "confidence": 0.5}, ensure_ascii=False)


def model():
    """A function (messages) -> text: the free hosted model when a key is set, the scripted stand-in otherwise."""
    if not has_key():
        print("model: scripted stand-in (no OPENROUTER_API_KEY set)")
        return _standin

    def call(messages, max_tokens: int = 400):
        try:
            return _hosted(messages, max_tokens)
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as e:
            print(f"model: the hosted model did not answer ({type(e).__name__}); using the scripted stand-in for this call")
            return _standin(messages)

    print("model:", model_name())
    return call


_TUTOR_RULES = [
    ("problem", lambda s: not numbers_in(s), "How large is the problem? Which number from the reports shows it?"),
    ("problem", lambda s: has_any(s, "chatbot") and not has_any(s, "not a", "rather than", "instead"), "The request asks for a chatbot. Does your problem statement say why the problem is something else?"),
    ("users", lambda s: s.count("\n") < 1, "Who else touches the proposal after the agent? Who is affected without ever seeing the screen?"),
    ("users", lambda s: not has_any(s, "supervisor"), "What does the field supervisor do with an escalated report, and when?"),
    ("non_goals", lambda s: not has_any(s, "close", "dispatch", "crew"), "May the assistant close a ticket or send a crew? Where does the specification say so?"),
    ("non_goals", lambda s: not has_any(s, "customer", "reply"), "Does the assistant ever write to a customer? If not, is that a stated non-goal?"),
    ("constraints", lambda s: not has_any(s, "second", "minute"), "How long may an agent wait for a proposal before it is useless on a live call?"),
    ("constraints", lambda s: not has_any(s, "restricted", "mask", "classif", "leave"), "What data may leave the utility, and what must be masked first?"),
    ("constraints", lambda s: not has_any(s, "dialect", "english", "arabic"), "In which languages and scripts must it work on day one?"),
    ("constraints", lambda s: not has_any(s, "down", "unavailable", "fallback", "without"), "What does the agent do when the model does not answer?"),
]


def tutor(sections: dict) -> list[str]:
    """AI-tutor: questions about the gaps of a draft specification. It asks; it never writes the specification."""
    draft = "\n\n".join(f"## {k}\n{v}" for k, v in sections.items())
    if has_key():
        try:
            reply = _hosted([
                {"role": "system", "content": "You review a draft product specification. Ask at most five short questions about what is missing or "
                                              "untestable. Do not write, rewrite or complete any part of the specification. One question per line."},
                {"role": "user", "content": draft}], 300)
            return [line.strip("-• ").strip() for line in reply.splitlines() if line.strip()][:5]
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError):
            print("tutor: the hosted model did not answer; using the scripted questions")
    qs = [q for key, missing, q in _TUTOR_RULES if missing(str(sections.get(key, "")))]
    return (qs or ["Which line of this draft could two engineers read differently? Rewrite that one."])[:5]


# ------------------------------------------------------------------ the backtest (lab 3.1)
GROUPS = ["standard Arabic", "English", "dialect", "mixed text or voice note"]   # every voice note is in the last one


def replay() -> list[dict]:
    """The October reports, each with what the agent did, what the assistant proposes in the replay and what was settled later."""
    proposals = {p["report_id"]: p for p in table_file("replay")}
    rows = reports()
    leak = {r["report_id"]: r["event_id"] for r in rows}
    for r in rows:
        p = proposals[r["report_id"]]
        r["agent_high"], r["assistant_high"] = r["agent_severity"] == "high", p["proposed_high"] == "1"
        r["label_high"] = r["true_severity"] == "high"          # the field supervisor's label
        hard = r["language"] == "mixed" or r["channel"] == "voice_note"
        r["group"] = GROUPS[3] if hard else GROUPS[["ar_msa", "en", "ar_dialect"].index(r["language"])]
        for k in ("link", "link_with_later"):
            r[k] = p[k] or None
            r[k + "_right"] = bool(p[k]) and leak[p[k]] == r["event_id"]
        r["not_ours"], r["ask_location"] = p["kind"] in ("customer_side", "not_a_leak"), p["ask_location"] == "1"
        r["flagged"] = bool(r["link"]) or r["not_ours"] or r["ask_location"]
        r["cause_flagged"] = {"wasted_duplicate": r["link_right"], "wasted_not_ours": r["not_ours"],
                              "wasted_wrong_address": r["ask_location"]}.get(r["dispatch_outcome"], False)
    return rows


# ------------------------------------------------------------------ the prototype (lab 2.4)
def load_prototype():
    """Your prototype (prototype/mine/triage.py) when it exists, the supplied one (prototype/triage.py) otherwise."""
    mine = LABS / "prototype" / "mine" / "triage.py"
    path = mine if mine.exists() else LABS / "prototype" / "triage.py"
    spec = importlib.util.spec_from_file_location("prototype_triage", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    print("prototype:", path.relative_to(LABS).as_posix())
    return mod


def session_notes(cases: list[dict], outputs: list[dict]) -> list[str]:
    """The role-played session: what the agent did with each proposal on her screen (scripted from the outputs)."""
    notes = []
    for c, o in zip(cases, outputs):
        g = grade(c, o)
        if o.get("action") == "escalate":
            notes.append(f"{c['id']}: read the escalation and called the supervisor. 'Good. I would not want to decide this one.'")
        elif not g["severity"]:
            notes.append(f"{c['id']}: changed the proposed severity from {o.get('severity')} to {c['expect']['severity']} at once. "
                         "'The street is flooded. That is never medium.' Asked why the assistant did not see it.")
        elif c["expect"]["duplicate_of"] and g["duplicate_of"]:
            notes.append(f"{c['id']}: accepted the link to {o['duplicate_of']} in about five seconds. 'This is what I cannot see today.'")
        elif not g["pass"]:
            notes.append(f"{c['id']}: corrected {', '.join(f for f in FIELDS if not g[f])} by hand and looked unsure whether to trust the rest.")
        else:
            notes.append(f"{c['id']}: confirmed the proposal in a few seconds, without checking the category.")
    notes.append("After the three: asked what she should do when the assistant does not answer during a call.")
    return notes
