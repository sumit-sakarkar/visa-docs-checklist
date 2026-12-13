#!/usr/bin/env python3
"""Checks visa_deadlines.py against hand-computed dates. Run: python3 tests/run_tests.py"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "visa_deadlines.py")
TODAY = "2026-12-12"


def run(profile, *extra):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(profile, f)
    try:
        r = subprocess.run([sys.executable, SCRIPT, f.name, "--json", "--today", TODAY, *extra],
                           capture_output=True, text=True)
    finally:
        os.unlink(f.name)
    data = json.loads(r.stdout) if r.stdout.strip() else {}
    return r.returncode, data, r.stderr


def find(data, needle):
    return [e for e in data.get("events", []) if needle.lower() in e["event"].lower()]


CASES = [
    # (name, profile, [(event substring, expected date, expected flag or None)], expected exit code)
    ("grace 60 days", {"status": "H-1B", "employment_end": "2026-12-01", "i94_expiry": "2028-09-30"},
     [("grace period", "2027-01-30", "SOON")], 0),
    ("grace capped by I-94", {"status": "H-1B", "employment_end": "2026-12-01", "i94_expiry": "2026-12-20"},
     [("capped by I-94", "2026-12-20", "URGENT")], 1),
    ("240-day rule", {"status": "H-1B", "status_expiry": "2026-09-30", "extension_filed": "2026-08-01"},
     [("240-day", "2027-05-28", "")], 0),
    ("6-year limit with recapture", {"status": "H-1B", "h1b_first_start": "2021-10-01", "days_outside_us": 30},
     [("6-year limit", "2027-10-31", ""), ("PERM or I-140", "2026-10-31", "PAST")], 1),
    ("OPT window", {"status": "F-1", "program_end": "2027-05-15"},
     [("OPT filing window opens", "2027-02-14", ""), ("OPT filing window closes", "2027-07-14", "")], 0),
    ("STEM OPT window + 180 days", {"status": "F-1", "opt_ead_end": "2027-01-31", "stem_filed": "2026-12-01"},
     [("STEM OPT filing window opens", "2026-11-02", "OPEN"), ("OPT EAD expires", "2027-01-31", "SOON"),
      ("180-day", "2027-07-30", "")], 0),
    ("OPT unemployment", {"status": "F-1", "unemployment_days_used": 70, "currently_unemployed": True},
     [("unemployment limit", "2027-01-01", "URGENT")], 1),
    ("cap-gap to April 1", {"status": "F-1", "h1b_requested_start": "2027-10-01"},
     [("cap-gap", "2028-04-01", "")], 0),
    ("PERM 180 days", {"perm_certified": "2026-11-01"}, [("PERM certification expires", "2027-04-30", "")], 0),
    ("I-751 window", {"status": "LPR", "conditional_gc_expiry": "2027-02-20"},
     [("I-751 filing window opens", "2026-11-22", "OPEN"), ("Conditional green card expires", "2027-02-20", "SOON")], 0),
    ("N-400 5-year from leap day", {"status": "LPR", "lpr_since": "2024-02-29"},
     [("N-400 can be filed", "2028-11-30", ""), ("5 years", "2029-02-28", "")], 0),
    ("N-400 3-year route", {"status": "LPR", "lpr_since": "2024-06-15", "married_to_usc": True},
     [("N-400 can be filed (3-year", "2027-03-17", "")], 0),
    ("I-90 and EAD", {"green_card_expiry": "2027-08-31", "ead_expiry": "2027-03-01"},
     [("I-90", "2027-02-28", ""), ("EAD renewal", "2026-09-02", "OPEN")], 0),
]


def main():
    fails = 0
    for name, profile, expects, want_rc in CASES:
        rc, data, err = run(profile)
        problems = []
        if rc != want_rc:
            problems.append(f"exit {rc} want {want_rc} {err.strip()}")
        for needle, date, flag in expects:
            hits = find(data, needle)
            if not hits:
                problems.append(f"missing '{needle}'")
            elif hits[0]["date"] != date:
                problems.append(f"'{needle}' date {hits[0]['date']} want {date}")
            elif flag is not None and hits[0]["flag"] != flag:
                problems.append(f"'{needle}' flag '{hits[0]['flag']}' want '{flag}'")
        fails += bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {name}" + (": " + "; ".join(problems) if problems else ""))

    # notes and input validation
    rc, data, _ = run({"status": "F-1", "employment_end": "2026-12-01"})
    ok = rc == 0 and any("60-day grace" in n for n in data.get("notes", []))
    fails += not ok
    print(f"{'ok  ' if ok else 'FAIL'} grace period not applied to F-1")
    rc, data, _ = run({"status": "H-1B", "status_expiry": "2026-09-30", "extension_filed": "2026-10-05"})
    ok = any("filed after" in n for n in data.get("notes", [])) and not find(data, "240-day")
    fails += not ok
    print(f"{'ok  ' if ok else 'FAIL'} late extension gets no 240-day date")
    for bad in ({"i94_expiry": "30/09/2027"}, {"passport_number": "X1"}, {"days_outside_us": -3}):
        rc, _, err = run(bad)
        ok = rc == 2 and "error" in err
        fails += not ok
        print(f"{'ok  ' if ok else 'FAIL'} rejects bad input {list(bad)[0]}")

    rc, data, _ = run({"status": "LPR", "lpr_since": "2023-07-01", "married_to_usc": True})
    hit = find(data, "3 years as a permanent resident")
    ok = rc == 0 and hit and hit[0]["flag"] == "REACHED"
    fails += not ok
    print(f"{'ok  ' if ok else 'FAIL'} past milestone is REACHED, not an overdue deadline")

    # calendar export
    with tempfile.TemporaryDirectory() as d:
        ics = os.path.join(d, "v.ics")
        run({"status": "H-1B", "employment_end": "2026-12-01", "passport_expiry": "2027-03-01"}, "--ics", ics)
        text = open(ics, encoding="utf-8").read() if os.path.exists(ics) else ""
        ok = text.startswith("BEGIN:VCALENDAR") and text.count("BEGIN:VEVENT") == 3 and "TRIGGER:-P30D" in text
        fails += not ok
        print(f"{'ok  ' if ok else 'FAIL'} writes a valid .ics with alarms")

    print("\n" + ("all tests passed" if not fails else f"{fails} test(s) failed"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
