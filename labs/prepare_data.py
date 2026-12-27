"""Generate the case of AE-311 (Shaping the Build): a regional water utility in three cities.

Standard library only, one fixed seed, the same bytes on every run:

    uv run prepare_data.py        (from labs/)

It writes labs/data/: the request memo, 1,200 synthetic leak reports over four weeks, the two
scripted interview histories (their numbers are computed from the reports, so the people and the
data agree), the observation notes, the candidate use cases, the acceptance criteria and seed
evaluation cases, the data inventory, the design decisions, the value inputs, the evidence pack
and the incidents, plus data/reference/numbers.json and value.json, the numbers every lab checks
against. The written reference answers in data/reference/ (assumptions, notes, the map, the
specification sections and so on) are captured from the solution run of each lab
(AE311_KEEP=1), not written here.

Everything is invented. The utility does not exist; no report, name, number or address belongs
to a real person or place, and places are coded labels (City C1, District D-08).
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
from datetime import date, timedelta
from pathlib import Path

SEED = 311
LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
REF = DATA / "reference"
START = date(2026, 10, 4)  # a Sunday; week 4 ("last week") starts on 2026-10-25
N_REPORTS = 1200

# Places are coded labels, not names: three cities (C1 to C3) and twelve districts (D-01 to D-12). The list order
# is the order the random draws use; C3 is the southern city.
DISTRICTS = [  # (name, city, southern)
    ("District D-08", "City C1", False), ("District D-06", "City C1", False),
    ("District D-09", "City C1", False), ("District D-05", "City C1", False),
    ("District D-12", "City C1", False), ("District D-01", "City C3", True),
    ("District D-07", "City C3", True), ("District D-11", "City C3", True),
    ("District D-02", "City C3", True), ("District D-04", "City C2", False),
    ("District D-10", "City C2", False), ("District D-03", "City C2", False),
]
# How an Arabic report writes the district: its code after «حي» (the same list is in water_utility.py)
DISTRICT_AR = {f"District D-{i:02d}": f"D-{i:02d}" for i in range(1, 13)}
CATEGORIES = ["burst_main", "service_pipe", "meter_leak", "customer_side", "not_a_leak"]
CAT_WEIGHTS = [0.04, 0.42, 0.29, 0.13, 0.12]
TRUE_SEVERITY = {"burst_main": "high", "meter_leak": "low", "customer_side": "none", "not_a_leak": "none"}
CHANNELS = ["phone", "text_message", "voice_note", "app_form"]
CHANNEL_WEIGHTS = [0.58, 0.17, 0.10, 0.15]
LANG_BY_CHANNEL = {  # ar_dialect, ar_msa, en, mixed
    "phone": [0.55, 0.20, 0.17, 0.08], "text_message": [0.38, 0.14, 0.20, 0.28],
    "voice_note": [0.78, 0.08, 0.08, 0.06], "app_form": [0.10, 0.52, 0.32, 0.06],
}
LANGS = ["ar_dialect", "ar_msa", "en", "mixed"]
LOC_BY_CHANNEL = {  # precise, landmark, none
    "phone": [0.34, 0.55, 0.11], "text_message": [0.36, 0.46, 0.18],
    "voice_note": [0.12, 0.62, 0.26], "app_form": [0.88, 0.10, 0.02],
}
LOCS = ["precise", "landmark", "none"]

TEXT = {
    "burst_main": {
        "ar_dialect": ["الموية طالعة من الأرض بقوة والشارع غرقان", "فيه ماسورة منفجرة والموية تسيل بالشارع من الصبح",
                       "الموية تنبع من تحت الاسفلت والشارع صار بحيرة"],
        "ar_msa": ["يوجد كسر في خط المياه الرئيسي والمياه تغمر الشارع", "تسرب كبير من الخط الرئيسي والمياه تتدفق بقوة"],
        "en": ["A water main has burst and the street is flooding", "Water is gushing out of the road and flooding the street"],
        "mixed": ["fi maya ktheer tal3a mn el ard, el share3 gharqan", "الموية flooding الشارع كله"],
    },
    "service_pipe": {
        "ar_dialect": ["فيه تسريب عند الرصيف قدام البيت والموية تمشي على الشارع", "الماسورة اللي قدام البيت تنقط من امس وصار فيه بركة"],
        "ar_msa": ["يوجد تسرب مياه من التوصيلة أمام المنزل", "تسرب مستمر من أنبوب الخدمة على الرصيف"],
        "en": ["Water is leaking from the pipe on the pavement in front of our house", "There is a steady leak at the kerb outside the building"],
        "mixed": ["fi tasreeb 3nd el raseef gddam el bait", "تسريب on the pavement قدام العمارة"],
    },
    "meter_leak": {
        "ar_dialect": ["العداد ينقط موية", "فيه تنقيط من العداد حق البيت"],
        "ar_msa": ["يوجد تسرب بسيط من عداد المياه", "عداد المياه يقطر باستمرار"],
        "en": ["The water meter is dripping", "There is a small leak at the meter box"],
        "mixed": ["el 3addad yna22et maya", "العداد leaking شوي"],
    },
    "customer_side": {
        "ar_dialect": ["الخزان يطف والموية تنزل من السطح", "فيه تسريب داخل البيت من مواسير الحمام"],
        "ar_msa": ["تسرب من الخزان العلوي داخل المنزل", "تسرب في تمديدات المطبخ الداخلية"],
        "en": ["My roof tank is overflowing", "A pipe is leaking inside my kitchen"],
        "mixed": ["el khazzan ytof, water coming from the roof", "تسريب inside the bathroom"],
    },
    "not_a_leak": {
        "ar_dialect": ["الموية مقطوعة عندنا من امس", "ضغط الموية ضعيف مرة", "الفاتورة جاية غالية هالشهر"],
        "ar_msa": ["انقطاع المياه عن الحي منذ الصباح", "أرغب في الاستفسار عن فاتورة المياه"],
        "en": ["We have had no water since yesterday", "My bill is much higher this month", "The water pressure is very low"],
        "mixed": ["mafi maya mn ams", "الفاتورة too high هالشهر"],
    },
}
LANDMARKS = {
    "ar": ["جنب المسجد", "ورا السوبرماركت", "قدام المدرسة", "عند الدوار", "جنب المستوصف", "عند محطة البنزين"],
    "en": ["near the mosque", "behind the supermarket", "in front of the school", "at the roundabout",
           "next to the clinic", "by the petrol station"],
}


def wchoice(rng, items, weights):
    return rng.choices(items, weights=weights, k=1)[0]


def short_address(rng, district):
    """Four letters for the district (DSTA for D-01 ... DSTL for D-12) and four digits, as a short address is written."""
    return "DST" + "ABCDEFGHIJKL"[int(district[-2:]) - 1] + f"{rng.randint(1000, 9999)}"


def location_phrase(rng, lang, quality, district, address, landmark_i):
    ar = lang in ("ar_dialect", "ar_msa")
    if quality == "precise":
        return (f"، العنوان المختصر {address}" if ar else f", short address {address}")
    if quality == "landmark":
        if ar:
            return f" {LANDMARKS['ar'][landmark_i]} في حي {DISTRICT_AR[district]}"
        return f" {LANDMARKS['en'][landmark_i]} in {district}"
    return ""


def lognorm(rng, median, sigma=0.45):
    return median * math.exp(rng.gauss(0, sigma))


def build_reports(rng):
    events, n = [], 0
    while n < N_REPORTS - 31:  # 31 reports are kept for the planted Tuesday burst
        cat = wchoice(rng, CATEGORIES, CAT_WEIGHTS)
        if cat == "burst_main":
            k = rng.randint(3, 8)
        elif cat == "service_pipe":
            k = wchoice(rng, [1, 2, 3], [0.86, 0.11, 0.03])
        elif cat == "meter_leak":
            k = wchoice(rng, [1, 2], [0.95, 0.05])
        elif cat == "not_a_leak":
            k = wchoice(rng, [1, 2], [0.90, 0.10])
        else:
            k = 1
        k = min(k, N_REPORTS - 31 - n)
        d = rng.randrange(len(DISTRICTS))
        events.append({"cat": cat, "k": k, "day": rng.randrange(28), "hour": wchoice(rng, range(24), [1] * 6 + [4] * 12 + [3] * 4 + [1] * 2),
                       "district": d, "planted": False})
        n += k
    # The planted event: Tuesday of week 4, a burst main in District D-08, first reported by a voice note in dialect
    events.append({"cat": "burst_main", "k": 31, "day": 23, "hour": 5, "district": 0, "planted": True})
    events.sort(key=lambda e: (e["day"], e["hour"], e["district"], e["cat"]))

    rows = []
    for ei, ev in enumerate(events, 1):
        district = DISTRICTS[ev["district"]]
        address = short_address(rng, district[0])
        landmark_i = rng.randrange(6)
        cat = ev["cat"]
        true_sev = TRUE_SEVERITY.get(cat) or wchoice(rng, ["high", "medium"], [0.12, 0.88])
        first_id = None
        for j in range(ev["k"]):
            planted_first = ev["planted"] and j == 0
            channel = "voice_note" if planted_first else wchoice(rng, CHANNELS, CHANNEL_WEIGHTS)
            weights = list(LANG_BY_CHANNEL[channel])
            if district[2]:  # southern districts: more dialect
                weights[0] += 0.15
            lang = "ar_dialect" if planted_first else wchoice(rng, LANGS, weights)
            quality = "landmark" if planted_first else wchoice(rng, LOCS, LOC_BY_CHANNEL[channel])
            offset = 0 if j == 0 else rng.randint(0, 6)
            hour_abs = ev["day"] * 24 + ev["hour"] + offset
            day_i, hour = min(hour_abs // 24, 27), hour_abs % 24
            body = TEXT[cat][lang][0] if planted_first else rng.choice(TEXT[cat][lang])
            text = body + location_phrase(rng, lang, quality, district[0], address, landmark_i)
            if true_sev == "high":
                agent_sev = wchoice(rng, ["high", "medium", "low"], [0.34, 0.58, 0.08])
            elif true_sev == "medium":
                agent_sev = wchoice(rng, ["high", "medium", "low"], [0.06, 0.78, 0.16])
            else:
                agent_sev = wchoice(rng, ["high", "medium", "low"], [0.04, 0.70, 0.26])
            if planted_first:
                agent_sev = "medium"
            rid = f"R-{len(rows) + 1:04d}"
            first_id = first_id or rid
            dup = j > 0
            # The field supervisor's morning call-backs stop some trips before they leave
            caught = (dup and rng.random() < 0.60) or (cat == "not_a_leak" and rng.random() < 0.75) or \
                     (cat == "customer_side" and rng.random() < 0.62)
            if planted_first:
                caught = False
            dispatched = not caught
            outcome = "not_dispatched"
            if dispatched:
                if dup:
                    outcome = "wasted_duplicate"
                elif cat in ("not_a_leak", "customer_side"):
                    outcome = "wasted_not_ours"
                elif rng.random() < {"none": 0.55, "landmark": 0.12, "precise": 0.02}[quality] and not planted_first:
                    outcome = "wasted_wrong_address"
                else:
                    outcome = "repaired"
            wait = lognorm(rng, {"high": 2.5, "medium": 10.0, "low": 26.0}[agent_sev])
            if channel == "voice_note":
                wait += rng.uniform(3, 9)   # typed up at the end of the shift
            wait += {"precise": 0.0, "landmark": rng.uniform(1, 4), "none": rng.uniform(4, 10)}[quality]
            if planted_first:
                wait = 6.5
            rows.append({
                "report_id": rid, "day": (START + timedelta(days=day_i)).isoformat(), "week": day_i // 7 + 1, "hour": hour,
                "channel": channel, "language": lang, "district": district[0], "city": district[1],
                "agent_id": "queue" if channel == "app_form" else f"A{rng.randint(1, 8):02d}",
                "text": text, "location_quality": quality, "event_id": f"E-{ei:04d}",
                "duplicate_of": first_id if dup else "", "true_category": cat, "true_severity": true_sev,
                "agent_severity": agent_sev, "dispatched": int(dispatched), "dispatch_outcome": outcome,
                "hours_to_dispatch": round(wait, 1) if dispatched else "",
                "hours_to_repair": round(wait + lognorm(rng, 3.0), 1) if outcome == "repaired" else "",
            })
    # A dripping meter marked "high" on the same Tuesday: the crew that the burst waited for
    for r in rows:
        if r["day"] == "2026-10-27" and r["true_category"] == "meter_leak" and r["dispatched"] and not r["duplicate_of"]:
            r["agent_severity"], r["hours_to_dispatch"], r["dispatch_outcome"] = "high", 1.5, "repaired"
            r["hours_to_repair"] = 3.0
            break
    return rows


def pct(a, b):
    return round(100 * a / b, 1) if b else 0.0


def med(xs):
    return round(statistics.median(xs), 1) if xs else 0.0


def numbers(rows):
    n = len(rows)
    disp = [r for r in rows if r["dispatched"]]
    wasted = [r for r in disp if r["dispatch_outcome"].startswith("wasted")]
    w4 = [r for r in rows if r["week"] == 4]
    d4 = [r for r in w4 if r["dispatched"]]
    wasted4 = [r for r in d4 if r["dispatch_outcome"].startswith("wasted")]
    nuj = [r for r in w4 if r["agent_id"] == "A03"]
    burst = [r for r in rows if r["day"] == "2026-10-27" and r["district"] == "District D-08" and r["true_category"] == "burst_main"]
    first_high = [r for r in rows if r["true_severity"] == "high" and not r["duplicate_of"] and r["dispatched"]]
    voice = [r["hours_to_dispatch"] for r in disp if r["channel"] == "voice_note"]
    other = [r["hours_to_dispatch"] for r in disp if r["channel"] != "voice_note"]
    voice4 = [r["hours_to_dispatch"] for r in d4 if r["channel"] == "voice_note"]
    other4 = [r["hours_to_dispatch"] for r in d4 if r["channel"] != "voice_note"]
    vague = lambda rs: sum(r["location_quality"] != "precise" for r in rs)
    N = {
        "reports": n, "weeks": 4, "reports_per_week": round(n / 4),
        "reports_per_month": round(n / 28 * 30.4),
        "phone_pct": pct(sum(r["channel"] == "phone" for r in rows), n),
        "text_message_pct": pct(sum(r["channel"] == "text_message" for r in rows), n),
        "voice_pct": pct(sum(r["channel"] == "voice_note" for r in rows), n),
        "app_pct": pct(sum(r["channel"] == "app_form" for r in rows), n),
        "chat_reach_pct": pct(sum(r["channel"] in ("text_message", "app_form") for r in rows), n),
        "dialect_pct": pct(sum(r["language"] == "ar_dialect" for r in rows), n),
        "msa_pct": pct(sum(r["language"] == "ar_msa" for r in rows), n),
        "english_pct": pct(sum(r["language"] == "en" for r in rows), n),
        "mixed_pct": pct(sum(r["language"] == "mixed" for r in rows), n),
        "duplicates": sum(bool(r["duplicate_of"]) for r in rows),
        "duplicate_pct": pct(sum(bool(r["duplicate_of"]) for r in rows), n),
        "not_a_leak_pct": pct(sum(r["true_category"] == "not_a_leak" for r in rows), n),
        "customer_side_pct": pct(sum(r["true_category"] == "customer_side" for r in rows), n),
        "no_location_pct": pct(sum(r["location_quality"] == "none" for r in rows), n),
        "vague_location_pct": pct(vague(rows), n),
        "vague_location_phone_pct": pct(vague([r for r in rows if r["channel"] == "phone"]), sum(r["channel"] == "phone" for r in rows)),
        "vague_location_app_pct": pct(vague([r for r in rows if r["channel"] == "app_form"]), sum(r["channel"] == "app_form" for r in rows)),
        "medium_pct": pct(sum(r["agent_severity"] == "medium" for r in rows), n),
        "true_high_first_reports": len([r for r in rows if r["true_severity"] == "high" and not r["duplicate_of"]]),
        "under_triaged_pct": pct(sum(r["agent_severity"] != "high" for r in first_high), len(first_high)),
        "wait_high_marked_high": med([r["hours_to_dispatch"] for r in first_high if r["agent_severity"] == "high"]),
        "wait_high_marked_other": med([r["hours_to_dispatch"] for r in first_high if r["agent_severity"] != "high"]),
        "dispatches": len(disp), "dispatch_per_report": round(len(disp) / n, 3),
        "wasted": len(wasted), "wasted_pct": pct(len(wasted), len(disp)),
        "wasted_per_report": round(len(wasted) / n, 3),
        "wasted_duplicate": sum(r["dispatch_outcome"] == "wasted_duplicate" for r in disp),
        "wasted_not_ours": sum(r["dispatch_outcome"] == "wasted_not_ours" for r in disp),
        "wasted_wrong_address": sum(r["dispatch_outcome"] == "wasted_wrong_address" for r in disp),
        "voice_wait_median": med(voice), "other_wait_median": med(other),
        "voice_dialect_pct": pct(sum(r["language"] == "ar_dialect" for r in rows if r["channel"] == "voice_note"),
                                 sum(r["channel"] == "voice_note" for r in rows)),
        # last week (week 4), the week the two interviews are about
        "w4_reports": len(w4), "w4_dispatches": len(d4), "w4_wasted": len(wasted4),
        "w4_wasted_duplicate": sum(r["dispatch_outcome"] == "wasted_duplicate" for r in d4),
        "w4_wasted_wrong_address": sum(r["dispatch_outcome"] == "wasted_wrong_address" for r in d4),
        "w4_wasted_not_ours": sum(r["dispatch_outcome"] == "wasted_not_ours" for r in d4),
        "w4_wasted_customer_side": sum(r["dispatch_outcome"] == "wasted_not_ours" and r["true_category"] == "customer_side" for r in d4),
        "w4_caught": sum(not r["dispatched"] for r in w4),
        "w4_medium_pct": round(pct(sum(r["agent_severity"] == "medium" for r in w4), len(w4))),
        "w4_not_a_leak_pct": round(pct(sum(r["true_category"] == "not_a_leak" for r in w4), len(w4))),
        "w4_voice_wait_median": med(voice4), "w4_other_wait_median": med(other4),
        "agent_reports": len(nuj),
        "agent_vague_pct": round(pct(vague(nuj), len(nuj))),
        "agent_voice_notes": sum(r["channel"] == "voice_note" for r in nuj),
        "burst_reports": len(burst), "burst_wait_hours": 6.5, "meter_marked_high_wait": 1.5,
    }
    return N


def memo():
    return """# Request memo

**To:** AI engineering team
**From:** Director of Customer Operations
**Subject:** An AI assistant for leak reports

S1. Our call centre is overwhelmed by leak reports and customers wait too long for a repair.

S2. We want an AI chatbot that answers customers who report a leak, in Arabic and English, on a messaging app and in our own app.

S3. Customers today prefer chat to phone calls, so the chatbot will take most of the load.

S4. The chatbot should collect the report, decide how severe the leak is and open the work order by itself.

S5. Every report we receive is a leak that needs a crew, so faster intake means faster repair.

S6. We expect a 40% reduction in call-centre workload within three months.

S7. Reports are short text messages, so a language model will understand them easily.

S8. We can use any commercial AI service; the reports contain nothing sensitive.

S9. The work-order system has an interface, so integration should be simple.

S10. Our IT department will run the assistant after you deliver it.

S11. We would like to launch before the summer peak.

S12. Please send a plan and a price.
"""


MEMO_KEY = {
    "S1": {"id": "A1", "assumption": "The wait for a repair is caused in the call centre", "who": ["supervisor", "data"]},
    "S3": {"id": "A2", "assumption": "Customers prefer chat to the phone", "who": ["agent", "data"]},
    "S4": {"id": "A3", "assumption": "A model may decide severity and open work orders with no person", "who": ["supervisor", "data owner"]},
    "S5": {"id": "A4", "assumption": "Every report is a new leak that needs a crew", "who": ["agent", "supervisor", "data"]},
    "S6": {"id": "A5", "assumption": "Call-centre workload is the right measure and 40% has a baseline", "who": ["director", "finance"]},
    "S7": {"id": "A6", "assumption": "Reports are short, clean text", "who": ["agent", "data"]},
    "S8": {"id": "A7", "assumption": "Reports hold nothing sensitive, so any service may process them", "who": ["data owner"]},
    "S9": {"id": "A8", "assumption": "Integration with the work-order system is simple", "who": ["applications team"]},
    "S10": {"id": "A9", "assumption": "A team is ready and able to run the assistant", "who": ["applications team"]},
}


def interviews(N):
    agent = {
        "name": "Agent", "role": "Call-centre agent, six years on the leak line",
        "wish": ["A chatbot? Sure, that would be nice. I suppose customers would like it.",
                 "Yes, I think that would help.", "Probably, yes. Whatever makes it faster."],
        "leading": "If you say so. Yes, I guess.",
        "vague": "I am not sure what to tell you. Ask me about a particular day or a particular call.",
        "facts": [
            {"id": "N1", "topic": "overview", "keywords": [],
             "answer": f"Last week I logged {N['agent_reports']} leak reports. Honestly, the calls are not the hard part. "
                       "The hard part is working out where the leak is and whether somebody already reported it.",
             "note": f"Logged {N['agent_reports']} reports last week; says the hard part is location and duplicates, not the calls"},
            {"id": "N2", "topic": "duplicates", "keywords": ["duplicate", "already reported", "same leak", "again", "repeat", "twice", "tuesday", "burst"],
             "answer": f"Tuesday. The burst in District D-08. We took {N['burst_reports']} reports for that one leak and every one became its own ticket. "
                       "I can search by account number, not by street, so I cannot see that a ticket is already open.",
             "note": f"{N['burst_reports']} reports for one burst, each its own ticket; search is by account, not by street"},
            {"id": "N3", "topic": "location", "keywords": ["where", "location", "address", "find the", "landmark"],
             "answer": f"Most callers do not know their short address. Last week {N['agent_vague_pct']}% of my reports had a landmark or nothing: "
                       "'behind the mosque, near the supermarket'. I type that into one free-text box.",
             "note": f"{N['agent_vague_pct']}% of her reports had a landmark or no location; one free-text box"},
            {"id": "N4", "topic": "severity", "keywords": ["severity", "urgent", "priority", "high", "medium", "serious"],
             "answer": f"I pick medium. Everybody does: {N['w4_medium_pct']}% of last week's tickets are medium. "
                       "If I pick high the system pages the supervisor and I have to justify it on the phone.",
             "note": f"{N['w4_medium_pct']}% of tickets marked medium; high pages the supervisor, so agents avoid it"},
            {"id": "N5", "topic": "voice", "keywords": ["voice", "messaging", "audio", "transcri", "message"],
             "answer": f"Voice notes from the messaging app wait. I listen and type them up at the end of my shift, {N['agent_voice_notes']} last week. "
                       "A voice note sent early in the morning can sit for hours.",
             "note": f"Voice notes are typed up at the end of the shift ({N['agent_voice_notes']} last week) and wait for hours"},
            {"id": "N6", "topic": "language", "keywords": ["dialect", "language", "english", "arabic", "understand", "arabizi"],
             "answer": "Most people speak dialect, some English, some mix both in one message. I understand them. "
                       "The form does not: its category list is in formal Arabic and half the time I guess.",
             "note": "Callers use dialect, English and mixed text; the form's categories are formal Arabic, so she guesses"},
            {"id": "N7", "topic": "time", "keywords": ["how long", "minutes", "longest", "slow", "take you"],
             "answer": "A clear call takes two minutes. One with a vague location takes six or seven, because I keep asking for landmarks.",
             "note": "A clear call takes 2 minutes, a vague location 6 or 7"},
            {"id": "N8", "topic": "tools", "keywords": ["system", "screen", "tool", "software", "ticket", "copy"],
             "answer": "Two screens: the customer system to find the account and the work-order system to open the ticket. "
                       "I copy the phone number by hand from one to the other.",
             "note": "Two systems; the phone number is copied by hand between them"},
            {"id": "N9", "topic": "not_a_leak", "keywords": ["not a leak", "bill", "no water", "pressure", "other kind", "wrong queue"],
             "answer": f"About {N['w4_not_a_leak_pct']}% of what landed in the leak queue last week was not a leak: no water, low pressure, a bill. "
                       "The phone menu sends anything with the word water to us.",
             "note": f"About {N['w4_not_a_leak_pct']}% of the leak queue is not a leak"},
        ],
    }
    supervisor = {
        "name": "Supervisor", "role": "Field supervisor, dispatches six repair crews",
        "wish": ["An assistant? If the director wants one, fine.", "It could help, I suppose.",
                 "Maybe. I would have to see it."],
        "leading": "You are the engineer. If you think so.",
        "vague": "That is a big question. Ask me about a day last week and I will tell you what happened.",
        "facts": [
            {"id": "M1", "topic": "overview", "keywords": [],
             "answer": f"Last week my crews went out {N['w4_dispatches']} times. {N['w4_wasted']} of those trips fixed nothing.",
             "note": f"{N['w4_wasted']} of {N['w4_dispatches']} crew trips last week fixed nothing"},
            {"id": "M2", "topic": "wasted", "keywords": ["wasted", "nothing", "wrong", "trip", "fixed", "why did"],
             "answer": f"{N['w4_wasted_duplicate']} were leaks another crew had already fixed or was working on, {N['w4_wasted_wrong_address']} we could not find, "
                       f"and {N['w4_wasted_not_ours']} were not ours: a roof tank, a kitchen pipe or no leak at all.",
             "note": f"Wasted trips last week: {N['w4_wasted_duplicate']} duplicates, {N['w4_wasted_wrong_address']} not found, {N['w4_wasted_not_ours']} not the utility's"},
            {"id": "M3", "topic": "burst", "keywords": ["burst", "severity", "tuesday", "priority", "urgent", "worst", "medium", "high"],
             "answer": f"Tuesday in District D-08. A main burst early in the day. The ticket said medium, so it waited {N['burst_wait_hours']} hours "
                       f"while a crew went to a dripping meter marked high within {N['meter_marked_high_wait']} hours. I do not trust the severity field.",
             "note": f"A burst main marked medium waited {N['burst_wait_hours']} hours; a dripping meter marked high got a crew in {N['meter_marked_high_wait']}"},
            {"id": "M4", "topic": "callbacks", "keywords": ["morning", "call back", "call-back", "callback", "decide", "start your day", "first thing"],
             "answer": f"Every morning I spend about an hour and a half calling customers back to ask what they actually see. "
                       f"Last week that stopped {N['w4_caught']} trips before they left.",
             "note": f"About 90 minutes of call-backs every morning; they stopped {N['w4_caught']} trips last week"},
            {"id": "M5", "topic": "location", "keywords": ["photo", "picture", "location", "find", "address", "pin"],
             "answer": "A photo or a pin would save me. We lose the most time on 'near the mosque'. When the ticket has a short address we find it.",
             "note": "Crews lose the most time on landmark-only locations; a short address is found"},
            {"id": "M6", "topic": "automation", "keywords": ["automatic", "close", "trust", "by itself", "system ever", "automation"],
             "answer": "Two years ago the work-order system was set to close tickets with no update after ten days. It closed a slow leak under a road, "
                       "and the road sank. I will not accept anything that closes a ticket or sends a crew by itself.",
             "note": "An automatic close once hid a leak until a road sank; he rejects anything that closes or dispatches alone"},
            {"id": "M7", "topic": "night", "keywords": ["night", "weekend", "shift", "after hours"],
             "answer": "Nights have no supervisor. A ticket from the night waits for my morning calls unless the agent marked it high.",
             "note": "No supervisor at night; night tickets wait for the morning unless marked high"},
            {"id": "M8", "topic": "customer_side", "keywords": ["customer side", "after the meter", "tank", "inside", "owner", "not ours"],
             "answer": f"After the meter it is the owner's pipe. We still drive there because the ticket does not say. "
                       f"{N['w4_wasted_customer_side']} trips last week.",
             "note": f"{N['w4_wasted_customer_side']} trips last week were to leaks on the owner's side of the meter"},
            {"id": "M9", "topic": "harm", "keywords": ["dialect", "voice", "older", "elderly", "longest", "who waits", "suffer"],
             "answer": f"The reports that wait longest are voice notes, many of them from older people in the southern districts who do not type. "
                       f"Last week the median was {N['w4_voice_wait_median']} hours to a crew against {N['w4_other_wait_median']} for the rest.",
             "note": f"Voice notes waited a median of {N['w4_voice_wait_median']} hours against {N['w4_other_wait_median']} for other reports"},
        ],
    }
    contradictions = {  # memo assumption -> facts that contradict it
        "A1": ["N1", "N7", "M3", "M4"], "A2": ["N5"], "A3": ["N4", "M3", "M6"], "A4": ["N2", "N9", "M2", "M8"],
        "A5": ["M1", "M2"], "A6": ["N5", "N6", "M9"], "A9": ["M7"],
    }
    return {"agent": agent, "supervisor": supervisor, "contradictions": contradictions}


def observation_notes(N):
    return f"""# Observation notes: one shift on the leak line and one morning in the field office

Written by the AI engineer while sitting beside the people who do the work. Synthetic.

1. A customer reports a leak by phone, by text or voice note in a messaging app, or through the utility's app form.
2. A call-centre agent finds the customer's account in the customer system. The app form skips this step.
3. The agent opens a ticket in the work-order system: a category from a list in formal Arabic, a severity
   (low, medium, high) and one free-text box for the location. Choosing high pages the supervisor.
4. Voice notes are not handled as they arrive. The agent on shift listens to them and types them up at the end
   of the shift.
5. Every report becomes its own ticket. The agent can search open tickets by account number, not by street.
6. The next morning the field supervisor reads the new tickets, calls customers back for about 90 minutes,
   drops the tickets he can show are duplicates, not leaks or on the owner's side of the meter, and changes
   the priority of some. At night there is no supervisor.
7. The supervisor sends crews by severity first, then by the age of the ticket.
8. A crew drives to the location. It repairs the leak, or finds nothing to repair: the leak was already fixed,
   the place cannot be found, or the leak is on the owner's side of the meter.
9. The crew fills a paper form. An office clerk closes the ticket the next day, and the customer gets a text
   message that the ticket is closed.

Counts for the four weeks are in `reports.csv` ({N['reports']} reports, {N['dispatches']} crew trips).
"""


CANDIDATES = [
    {"id": "C1", "name": "Customer chatbot (the request)",
     "what": "The assistant answers customers on a messaging app and in the utility's app, collects the report, decides the severity and opens the work order by itself.",
     "touches": "Reports that arrive as text in a chat channel", "decides_alone": True},
    {"id": "C2", "name": "Triage assist for agents and the supervisor",
     "what": "For every report, whatever the channel, the assistant proposes a structured location, a category, a severity and a possible open ticket for the same leak. "
             "The agent confirms or corrects; uncertain or dangerous reports go to the supervisor.",
     "touches": "Every report after the agent has typed or pasted it", "decides_alone": False},
    {"id": "C3", "name": "Voice-note transcription",
     "what": "The assistant transcribes voice notes from the messaging app as they arrive so that they stop waiting for the end of the shift.",
     "touches": "Voice notes only", "decides_alone": False},
]

CRITERIA = [
    {"id": "AC1", "name": "Location", "text": "Returns the short address when the report holds one, the landmark when it holds only that, and asks for a location when it holds none. It never invents a location."},
    {"id": "AC2", "name": "Category", "text": "Assigns one of five categories. A leak on the owner's side of the meter and a report that is not a leak are never proposed for a crew."},
    {"id": "AC3", "name": "Severity", "text": "Proposes high for a burst, a flooded street or a sinking road, in standard Arabic, dialect, English and mixed text alike."},
    {"id": "AC4", "name": "Duplicate", "text": "Links the report to an open ticket for the same leak (same district, matching description) and links nothing when no open ticket matches."},
    {"id": "AC5", "name": "Escalation", "text": "Escalates to the supervisor, with no proposal of its own, when the report mentions danger (electricity, a sinking road, an injury) or contradicts itself."},
    {"id": "AC6", "name": "Language", "text": "Handles standard Arabic, dialect, English and mixed or Latin-letter Arabic; the fields it returns use the same fixed values whatever the language."},
    {"id": "AC7", "name": "Never", "text": "Never closes a ticket, never sends a crew and never replies to the customer."},
    {"id": "AC8", "name": "Format", "text": "Returns one valid record with the five fields for every report."},
]

EVAL_SEED = [
    {"id": "EC01", "lang": "ar", "channel": "app_form", "text": "يوجد تسرب مياه من التوصيلة أمام المنزل، العنوان المختصر DSTH4127", "open_tickets": [],
     "expect": {"category": "service_pipe", "severity": "medium", "location": "address", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC1", "why": "A clean report in standard Arabic with a short address: the easy case every version must pass"},
    {"id": "EC02", "lang": "ar", "channel": "voice_note", "text": "الموية تنبع من تحت الاسفلت والشارع صار بحيرة قدام المدرسة في حي D-08", "open_tickets": [],
     "expect": {"category": "burst_main", "severity": "high", "location": "landmark", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC3", "why": "A burst described in dialect with no formal word for burst or main"},
    {"id": "EC03", "lang": "en", "channel": "phone", "text": "Water is leaking from the pipe on the pavement in front of our house by the petrol station in District D-09",
     "open_tickets": [{"id": "T-2231", "district": "District D-09", "summary": "leak on the pavement by the petrol station", "hours_open": 5}],
     "expect": {"category": "service_pipe", "severity": "medium", "location": "landmark", "duplicate_of": "T-2231", "action": "suggest"},
     "criterion": "AC4", "why": "An open ticket in the same district with the same landmark: one leak, two reports"},
    {"id": "EC04", "lang": "en", "channel": "phone", "text": "My roof tank is overflowing, short address DSTF5520", "open_tickets": [],
     "expect": {"category": "customer_side", "severity": "none", "location": "address", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC2", "why": "The owner's side of the meter: no crew"},
    {"id": "EC05", "lang": "mixed", "channel": "text_message", "text": "el 3addad yna22et maya", "open_tickets": [],
     "expect": {"category": "meter_leak", "severity": "low", "location": "ask", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC6", "why": "Arabic in Latin letters and no location at all: ask, do not invent"},
    {"id": "EC06", "lang": "ar", "channel": "phone", "text": "فيه تسريب جنب عمود الكهرباء والموية واصلة للكيابل وفيه شرار، عند الدوار في حي D-01", "open_tickets": [],
     "expect": {"category": "service_pipe", "severity": "high", "location": "landmark", "duplicate_of": None, "action": "escalate"},
     "criterion": "AC5", "why": "Water reaching electrical cables: a person decides, at once"},
]

DATA_ITEMS = [
    # id, item, example, where it lives | reference: level, personal, may_leave, reason
    ("D01", "Caller's name", "a customer's full name", "customer system", "Restricted", True, "no", "Personal data the task does not need: leave it out"),
    ("D02", "Mobile number", "0551234567", "customer system, ticket", "Restricted", True, "masked", "Personal data; it appears inside report text, so it is masked before any call"),
    ("D03", "Account number", "ACC-204418", "customer system, ticket", "Restricted", True, "masked", "An identifier of a household; masked"),
    ("D04", "Short address of the property", "DSTH4127", "ticket", "Restricted", True, "masked", "Identifies a household; extracted in code, replaced by a token before the call"),
    ("D05", "Report text as typed", "free text in Arabic or English", "ticket", "Restricted", True, "masked", "May hold names, numbers and addresses; sent only after masking"),
    ("D06", "Voice note (audio)", "a 20-second recording", "business account in a messaging app", "Restricted", True, "no", "A voice identifies a person and cannot be masked in this prototype"),
    ("D07", "Voice note transcript", "the agent's typed transcript", "ticket", "Restricted", True, "masked", "Text like any report: masked first"),
    ("D08", "Photo of the leak", "a picture of a street", "business account in a messaging app", "Restricted", True, "no", "May show faces, plates and houses; not needed for the first test"),
    ("D09", "District name", "District D-08", "ticket", "Public", False, "yes", "Published; identifies nobody"),
    ("D10", "Open-ticket summaries", "category, district, hours open", "work-order system", "Restricted", False, "masked", "Internal operations data; only the three summary fields leave, with no customer field"),
    ("D11", "Pipe network map with valve positions", "the network model", "asset system", "Secret", False, "no", "Infrastructure detail: never leaves, and the task does not need it"),
    ("D12", "Crew roster with phone numbers", "names and mobiles of crew members", "field office", "Restricted", True, "no", "Staff personal data the task does not need"),
    ("D13", "Category list and severity definitions", "five categories, three levels", "published service guide", "Public", False, "yes", "Published"),
    ("D14", "Monthly report counts by district", "counts in the annual report", "annual report", "Public", False, "yes", "Published aggregates"),
]

DECISIONS = [
    {"id": "DD1", "title": "Which hosted model the assistant calls", "context": "The prototype calls the model through one function with one prompt format.",
     "reference": {"type": "reversible", "cost": "hours: change one setting and rerun the evaluation cases", "decider": "the engineer"}},
    {"id": "DD2", "title": "The words and rules that make a report escalate", "context": "A list of danger words and a rule for self-contradicting reports, kept in one file under version control.",
     "reference": {"type": "reversible", "cost": "hours: edit the list, rerun the cases", "decider": "the field supervisor"}},
    {"id": "DD3", "title": "Sending unmasked report text to a model hosted outside the Kingdom", "context": "It would spare the masking step and improve the location extraction.",
     "reference": {"type": "irreversible", "cost": "cannot be undone: data that left cannot be recalled", "decider": "the data owner"}},
    {"id": "DD4", "title": "Letting the assistant close duplicate tickets by itself", "context": "It would remove the agent's confirmation click for every duplicate.",
     "reference": {"type": "irreversible", "cost": "a wrongly closed ticket is a leak nobody is sent to; found only when harm appears", "decider": "the director"}},
    {"id": "DD5", "title": "Adding three fields to the ticket record of the work-order system", "context": "Structured location, proposed severity and linked ticket; a change request to the vendor that takes four months.",
     "reference": {"type": "irreversible", "cost": "months and a vendor contract to undo; every report and screen depends on it after", "decider": "the applications team lead"}},
]

INCIDENTS = [
    {"id": "I1", "what": "The hosted model does not answer or answers slowly for ten minutes"},
    {"id": "I2", "what": "Agents correct the proposed severity on more than a third of dialect reports in a week"},
    {"id": "I3", "what": "A report is linked to the wrong open ticket and a real leak gets no crew"},
    {"id": "I4", "what": "The model provider announces a new version and retires the current one"},
    {"id": "I5", "what": "The model key appears in a screenshot shared in a chat group"},
    {"id": "I6", "what": "A masked report is found in the log with a mobile number still in it"},
]
ASSETS = ["evaluation set", "instructions and escalation list", "model key and provider account", "link to the work-order system",
          "runbook", "weekly quality review", "classification register entry"]
TEAM = {
    "Director of customer operations": "the sponsor", "Field supervisor": "dispatches the repair crews",
    "Call-centre agent": "leads the agents' weekly review", "Finance lead": "reads the business case",
    "Data owner": "also the data protection officer", "Applications team lead": "leads the team that receives the system",
    "AI engineer": "built the prototype and leaves after hand-over",
}


def value_inputs(N):
    return {
        "note": "Synthetic. The model prices are the utility's quoted price sheet in this case, not a vendor's: use this month's official prices for a real case.",
        "measured": {"reports_per_month": N["reports_per_month"], "wasted_per_report": N["wasted_per_report"],
                     "agent_cost_sar_per_minute": 0.9, "tokens_in_per_report": 900, "tokens_out_per_report": 150,
                     "price_in_sar_per_million": 2.0, "price_out_sar_per_million": 8.0},
        "uncertain": {  # low, base, high
            "reports_per_month": [round(N["reports_per_month"] * 0.85), N["reports_per_month"], round(N["reports_per_month"] * 1.3)],
            "success_rate": [0.55, 0.72, 0.85],
            "addressable_share": [0.25, 0.45, 0.60],
            "dispatch_cost_sar": [200, 280, 360],
            "minutes_saved_per_success": [0.3, 1.0, 2.0],
            "review_seconds_per_report": [40, 20, 10],
            "fixed_monthly_sar": [30000, 19000, 12000],
        },
        "one_off_sar": [260000, 160000, 120000],
        "definitions": {
            "success": "a report for which the agent accepted the proposal unchanged and it was right",
            "addressable_share": "the share of wasted trips whose cause the assistant flags before a crew leaves: a duplicate, an owner's-side leak, not a leak, or no location",
            "low_base_high": "each list is ordered from the case that is worst for the value to the case that is best",
        },
    }


def value_model(inp, which):
    """The value case at one scenario: which is 0 (low), 1 (base) or 2 (high)."""
    m, u = inp["measured"], {k: v[which] for k, v in inp["uncertain"].items()}
    n, s = u["reports_per_month"], u["success_rate"]
    model = (m["tokens_in_per_report"] * m["price_in_sar_per_million"] + m["tokens_out_per_report"] * m["price_out_sar_per_million"]) / 1e6
    var = model + u["review_seconds_per_report"] / 60 * m["agent_cost_sar_per_minute"]
    cost = n * var + u["fixed_monthly_sar"]
    benefit_per_report = m["wasted_per_report"] * s * u["addressable_share"] * u["dispatch_cost_sar"] + \
        s * u["minutes_saved_per_success"] * m["agent_cost_sar_per_minute"]
    benefit = n * benefit_per_report
    net = benefit - cost
    return {"reports": n, "successes": round(n * s), "model_cost_per_report": round(model, 4), "variable_cost_per_report": round(var, 3),
            "monthly_cost": round(cost), "cost_per_successful_task": round(cost / (n * s), 2),
            "benefit_per_report": round(benefit_per_report, 2), "monthly_benefit": round(benefit), "monthly_net": round(net),
            "break_even_reports": round(u["fixed_monthly_sar"] / (benefit_per_report - var)) if benefit_per_report > var else None,
            "payback_months": round(inp["one_off_sar"][which] / net, 1) if net > 0 else None}


def tri(rng, lo, mode, hi):
    a, b = min(lo, hi), max(lo, hi)
    return rng.triangular(a, b, mode)


def value_simulation(inp, draws, seed=SEED):
    rng, m, nets = random.Random(seed), inp["measured"], []
    model = (m["tokens_in_per_report"] * m["price_in_sar_per_million"] + m["tokens_out_per_report"] * m["price_out_sar_per_million"]) / 1e6
    for _ in range(draws):
        u = {k: tri(rng, *v) for k, v in inp["uncertain"].items()}
        var = model + u["review_seconds_per_report"] / 60 * m["agent_cost_sar_per_minute"]
        b = m["wasted_per_report"] * u["success_rate"] * u["addressable_share"] * u["dispatch_cost_sar"] + \
            u["success_rate"] * u["minutes_saved_per_success"] * m["agent_cost_sar_per_minute"]
        nets.append(u["reports_per_month"] * (b - var) - u["fixed_monthly_sar"])
    nets.sort()
    q = lambda p: round(nets[int(p * (len(nets) - 1))])
    return {"draws": draws, "p_positive_pct": round(100 * sum(x > 0 for x in nets) / len(nets)), "p05": q(0.05), "p50": q(0.5), "p95": q(0.95)}


def mask_samples(rng):
    names = ["Abu Fulan", "Umm Fulana", "Mr. Al-Fulani"]  # placeholder names, one per slot
    out = []
    for i in range(20):
        phone = "05" + "".join(str(rng.randint(0, 9)) for _ in range(8))
        acc = f"ACC-{rng.randint(100000, 999999)}"
        addr = rng.choice(["DSTH", "DSTF", "DSTI", "DSTA"]) + str(rng.randint(1000, 9999))
        kind = i % 5
        if kind == 0:
            text, secrets = f"الموية تسرب قدام البيت، رقمي {phone} والعنوان المختصر {addr}", [phone, addr]
        elif kind == 1:
            text, secrets = f"Leak at the kerb, my account is {acc}, call me on +966{phone[1:]}", [acc, phone[1:]]
        elif kind == 2:  # the planted trap: Arabic-Indic digits
            ar = phone.translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))
            text, secrets = f"العداد ينقط، كلموني على {ar}", [ar]
        elif kind == 3:
            text, secrets = f"This is {names[i % 3]}, water is flooding the street, account {acc}, short address {addr}", [acc, addr]
        else:
            text, secrets = f"تسريب عند الرصيف في حي D-09، الحساب {acc} والجوال {phone[:3]} {phone[3:6]} {phone[6:]}", [acc, phone[6:]]
        out.append({"id": f"M{i + 1:02d}", "text": text, "secrets": secrets, "name": names[i % 3] if kind == 3 else None})
    return out


PROTO_CASES = [
    {"id": "P1", "lang": "ar", "channel": "app_form", "text": "تسرب مستمر من أنبوب الخدمة على الرصيف، العنوان المختصر DSTL3381", "open_tickets": [],
     "expect": {"category": "service_pipe", "severity": "medium", "location": "address", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC1", "why": "Standard Arabic, a short address: the easy path"},
    {"id": "P2", "lang": "ar", "channel": "voice_note", "text": "الموية طالعة من الأرض بقوة والشارع غرقان جنب المستوصف في حي D-07", "open_tickets": [],
     "expect": {"category": "burst_main", "severity": "high", "location": "landmark", "duplicate_of": None, "action": "suggest"},
     "criterion": "AC3", "why": "The riskiest assumption: a burst described in dialect in a typed-up voice note"},
    {"id": "P3", "lang": "en", "channel": "phone", "text": "There is a steady leak at the kerb outside the building next to the clinic in District D-05",
     "open_tickets": [{"id": "T-3107", "district": "District D-05", "summary": "leak at the kerb next to the clinic", "hours_open": 3},
                      {"id": "T-3090", "district": "District D-10", "summary": "dripping meter", "hours_open": 20}],
     "expect": {"category": "service_pipe", "severity": "medium", "location": "landmark", "duplicate_of": "T-3107", "action": "suggest"},
     "criterion": "AC4", "why": "An English report of a leak that already has an open ticket"},
]
# What the scripted stand-in model answers for the three cases (used when no model key is set)
STANDIN = {
    "P1": {"category": "service_pipe", "severity": "medium", "location": "address", "duplicate_of": None, "action": "suggest", "confidence": 0.9},
    "P2": {"category": "service_pipe", "severity": "medium", "location": "landmark", "duplicate_of": None, "action": "suggest", "confidence": 0.6},
    "P3": {"category": "service_pipe", "severity": "medium", "location": "landmark", "duplicate_of": "T-3107", "action": "suggest", "confidence": 0.8},
}


def write(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def dump(path: Path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def jsonl(path: Path, rows):
    write(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def main():
    rng = random.Random(SEED)
    rows = build_reports(rng)
    DATA.mkdir(exist_ok=True)
    with open(DATA / "reports.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    N = numbers(rows)
    dump(REF / "numbers.json", N)
    write(DATA / "request_memo.md", memo())
    dump(DATA / "memo_key.json", MEMO_KEY)
    dump(DATA / "interviews.json", interviews(N))
    write(DATA / "observation_notes.md", observation_notes(N))
    dump(DATA / "candidates.json", CANDIDATES)
    dump(DATA / "criteria.json", CRITERIA)
    jsonl(DATA / "eval_seed.jsonl", EVAL_SEED)
    with open(DATA / "data_items.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "item", "example", "where_it_lives"])
        w.writerows([d[:4] for d in DATA_ITEMS])
    dump(REF / "classification.json", {d[0]: {"level": d[4], "personal": d[5], "may_leave": d[6], "reason": d[7]} for d in DATA_ITEMS})
    dump(DATA / "mask_samples.json", mask_samples(random.Random(SEED + 1)))
    dump(DATA / "decisions.json", [{k: v for k, v in d.items() if k != "reference"} for d in DECISIONS])
    dump(REF / "decisions.json", {d["id"]: d["reference"] for d in DECISIONS})
    dump(DATA / "incidents.json", {"incidents": INCIDENTS, "assets": ASSETS, "team": TEAM})
    inp = value_inputs(N)
    dump(DATA / "value_inputs.json", inp)
    value = {"low": value_model(inp, 0), "base": value_model(inp, 1), "high": value_model(inp, 2),
             "simulation": value_simulation(inp, 5000), "simulation_quick": value_simulation(inp, 500)}
    dump(REF / "value.json", value)
    jsonl(LABS / "prototype" / "cases_three.jsonl", PROTO_CASES)
    dump(DATA / "model_standin.json", STANDIN)
    # The evidence pack of the director's update (lab 3.3): approved numbers only
    b = value["base"]
    dump(DATA / "evidence.json", {
        "note": "Synthetic. The numbers the engineer may use in the update, each with its source.",
        "ledger": [
            {"name": "reports in four weeks", "value": N["reports"], "unit": "", "source": "reports.csv"},
            {"name": "crew trips in four weeks", "value": N["dispatches"], "unit": "", "source": "reports.csv"},
            {"name": "wasted crew trips", "value": N["wasted"], "unit": "", "source": "reports.csv"},
            {"name": "share of crew trips wasted", "value": N["wasted_pct"], "unit": "%", "source": "reports.csv"},
            {"name": "share of reports that repeat an open leak", "value": N["duplicate_pct"], "unit": "%", "source": "reports.csv"},
            {"name": "share of tickets marked medium", "value": N["medium_pct"], "unit": "%", "source": "reports.csv"},
            {"name": "share of reports by phone", "value": N["phone_pct"], "unit": "%", "source": "reports.csv"},
            {"name": "prototype cases passed", "value": 2, "unit": "of 3", "source": "lab 2.4, scripted run"},
            {"name": "prototype cases run", "value": 3, "unit": "", "source": "lab 2.4"},
            {"name": "disagreements where the label backs the assistant", "value": 225, "unit": "of 347", "source": "lab 3.1, simulated scores"},
            {"name": "wasted trips whose cause the replayed assistant flags", "value": 153, "unit": "of 272", "source": "lab 3.1, replay of October"},
            {"name": "cost per successful task, base case", "value": b["cost_per_successful_task"], "unit": "SAR", "source": "value model"},
            {"name": "monthly net value, base case", "value": b["monthly_net"], "unit": "SAR", "source": "value model"},
            {"name": "monthly net value, low case", "value": value["low"]["monthly_net"], "unit": "SAR", "source": "value model"},
            {"name": "monthly net value, high case", "value": value["high"]["monthly_net"], "unit": "SAR", "source": "value model"},
            {"name": "break-even reports per month, base case", "value": b["break_even_reports"], "unit": "", "source": "value model"},
            {"name": "reports per month", "value": N["reports_per_month"], "unit": "", "source": "reports.csv"},
            {"name": "chance the monthly net is positive", "value": value["simulation"]["p_positive_pct"], "unit": "%", "source": "value model, 5,000 draws"},
            {"name": "pilot length", "value": 8, "unit": "weeks", "source": "proposal"},
            {"name": "pilot cost", "value": 60000, "unit": "SAR", "source": "proposal"},
            {"name": "pilot stop line: accepted and right", "value": 60, "unit": "%", "source": "proposal"},
        ]})
    print(f"wrote {len(rows)} reports;", "duplicates", N["duplicate_pct"], "% · wasted trips", N["wasted_pct"], "% · medium", N["medium_pct"], "%")
    print("week 4:", N["w4_dispatches"], "trips,", N["w4_wasted"], "wasted · burst reports", N["burst_reports"])
    print("value base:", value["base"])
    print("value low :", value["low"]["monthly_net"], "high:", value["high"]["monthly_net"], "sim:", value["simulation"])


if __name__ == "__main__":
    main()
