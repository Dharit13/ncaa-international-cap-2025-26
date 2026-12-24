"""Read a published hometown as us, foreign or unclear.

places.csv has the names. place_fixes.csv has texts and endings that mislead, such as "Tbilisi, Georgia". Most of them are the hometown of one athlete,
so that file has the SHA-256 of each text, as clean() leaves it and with ", " between the parts, and not the text.
That does not hide a text from anyone who has the roster file."""
import csv
import hashlib
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = {r["name"]: r["reading"] for r in csv.DictReader(open(HERE / "places.csv"))}
FIXES = {r["sha256"]: r["reading"] for r in csv.DictReader(open(HERE / "place_fixes.csv"))}
assert {*NAMES.values(), *FIXES.values()} <= {"us", "foreign", "unclear"}, "a reading is misspelled"
CLASS_YEAR = re.compile(r"^(r-?)?(rf|fr|so|jr|sr|gr|fy|freshman|sophomore|junior|senior|graduate)\b\.?\s*", re.I)


def clean(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower().replace(".", "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9& ]+", "", text)).strip()


@lru_cache(None)
def read(hometown, labelled_us=False):
    """Go backwards through the comma or slash parts and stop at the first one that names a place.

    A listing the file already labels US stays US unless place_fixes.csv has the text or its last two parts."""
    parts = re.split(r"[,/()]", hometown)
    named = [p for p in map(clean, parts) if p]
    for ending in (", ".join(named), ", ".join(named[-2:])):
        fix = FIXES.get(hashlib.sha256(ending.encode()).hexdigest())
        if fix:
            return fix
    if named and named[0].startswith("last school"):
        return "unclear"
    if labelled_us:
        return "us"
    if CLASS_YEAR.match(hometown) and "," in hometown:     # "Fr. Dayton, OH Example HS": the state comes before the school
        words = clean(hometown.split(",")[1]).split()
        for i in range(len(words), 0, -1):
            if " ".join(words[:i]) in NAMES:
                return NAMES[" ".join(words[:i])]
    for part in reversed(parts):
        rest = CLASS_YEAR.sub("", part.strip())
        aside = rest != part.strip()          # "Fr. Mechanical Engineering": a class year, not France
        name = clean(rest)
        if not name:
            continue
        if name in NAMES:
            return "unclear" if aside else NAMES[name]
        if aside:
            continue
        words = name.split()                  # "Brooklyn NY", "Kingston Jamaica", "St. Louis Mo"
        for i in range(1, len(words)):
            tail = " ".join(words[i:])
            if tail in NAMES:
                return NAMES[tail]
    return "unclear"


if __name__ == "__main__":
    for text, want in {
        "Toronto, Ontario": "foreign", "Paris, France": "foreign", "Lyon, Fr.": "unclear", "Austin, Tex.": "us",
        "Webster, N.Y., Jr. Webster Thomas": "us", "Rapid City, S.D., Fr. Mechanical Engineering": "us",
        "Jr. R/R": "unclear", "Port of Spain, Trinidad & Tobago": "foreign", "Albuquerque, New Mexico": "us",
        "Las Vegas NM": "us", "Mexico, Mo.": "us", "San Juan, Puerto Rico": "us", "Tortola, British Virgin Islands": "foreign",
        "Kingston Jamaica": "foreign", "": "unclear", "Quebec Canada": "foreign", "Atlanta, Georgia": "us",
        "Montréal, Québec": "foreign", "Springfield, Ill. / Glenwood HS": "us", "Bogota, Columbia": "foreign", "Columbia, S.C.": "us",
        "Winnipeg, Man.": "foreign", "Denver, Col.": "us", "Fr. Dayton, OH Example HS": "us", "London": "unclear", "Chelmsford, Essex": "foreign",
        "/Last School: Dayton, OH": "unclear", "So. Example HS / Penn State": "unclear",
    }.items():
        assert read(text) == want, (text, read(text), want)
    for text, want in {"Tbilisi, Georgia": "foreign", "Atlanta, Georgia": "us", "Toronto, ON, CA": "foreign", "Ontario, CA": "us",
                       "Kingston, Jamaica, WI": "foreign", "Madison, WI": "us", "Peru": "us"}.items():
        assert read(text, True) == want, (text, read(text, True), want)
    print("place reader: all checks pass")
