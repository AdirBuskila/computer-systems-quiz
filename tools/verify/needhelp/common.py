"""Shared helper for the needhelp checkers of ints / circuits / datapath.

check(course, SPEC): SPEC maps question id -> list of (needle, truth) where `needle` is a substring that
identifies exactly one option value and `truth` is the COMPUTED correctness of that option. Asserts that
every option of the question is covered, exactly one option is true, and it is the stored correctId.
"""
import json
import os
import subprocess

APP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))


def levels(course):
    out = subprocess.run(["node", os.path.join(APP, "tools", "course_load.js")], capture_output=True, check=True, cwd=APP)
    d = json.loads(out.stdout.decode("utf8"))
    assert not d["errors"], d["errors"]
    return [e["level"] for e in d["levels"] if e["courseId"] == course]


def check(course, SPEC):
    own = {}
    for L in levels(course):
        for q in L["questions"]:
            if "id" in q and "bankId" not in q:
                own[q["id"]] = q
    missing = sorted(set(own) - set(SPEC))
    assert not missing, ("no spec for", missing)
    for qid, rows in SPEC.items():
        q = own[qid]
        truth = {}
        for needle, t in rows:
            hits = [o["id"] for o in q["options"] if needle == o["value"]] or \
                   [o["id"] for o in q["options"] if needle in o["value"]]
            assert len(hits) == 1, (qid, needle, hits)
            truth[hits[0]] = bool(t)
        assert set(truth) == {o["id"] for o in q["options"]}, (qid, "options not all covered")
        good = [k for k, v in truth.items() if v]
        assert good == [q["correctId"]], (qid, good, q["correctId"])
    print(course, "own questions verified:", len(SPEC))
