# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "מסיליקון לשפה עילית"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/computer-systems-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]

# same order, names and icons as course.config.json "needHelp" (the order course-ui.js shows). The guided levels are
# C01.. in every course, so a video id is the course letter + the level number: B03 = boolean/C03.
COURSES = [
    ("ints", "בסיסים, unsigned ומשלים ל-2", "🔢"),
    ("ieee754", "נקודה צפה IEEE-754", "🔢"),
    ("boolean", "אלגברה בוליאנית ושקילויות", "🧮"),
    ("circuits", "רכיבי צירוף, מחברים ודלגלגים", "🔌"),
    ("mips_enc", "קידוד פקודות MIPS", "💾"),
    ("mips_trace", "מעקב MIPS ואסמבלי↔C", "🧭"),
    ("datapath", "נתיב נתונים ובקרה", "🖥️"),
]
LETTER = {"N": "ints", "I": "ieee754", "B": "boolean", "G": "circuits", "M": "mips_enc", "T": "mips_trace", "D": "datapath"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
REF = re.compile(r'"?bankId"?:\s*"([^"]+)"')   # also JSON-quoted keys


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and re.search(r"\bboss:\s*true", f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (I03) or the level id (C03). Goals may hold escaped quotes (\\") and TeX (\\\\)."""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = re.search(r'goal:\s*"((?:[^"\\]|\\.)*)"', f.read_text(encoding="utf-8")) if f.exists() else None
    return re.sub(r"\\(.)", r"\1", m.group(1)) if m else ""
