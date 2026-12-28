#!/usr/bin/env python3
"""check.py: "Every series at a glance" is built from the page headers. This checks those headers against the files we hold
(the player's manifest, the transcripts, the Twitter archive) and finds pages that lack a state. Exits 1 if something disagrees."""
import collections, csv, json, pathlib, re, sys
P = pathlib.Path(__file__).resolve().parents[2]
PAGES = {f.stem: f for f in (P / "wiki/pages").glob("*/*.md")}
NOT_VIDEOS = {"answers", "june-2022", "third-channel", "google-plus", "tweets-2017", "twitter", "stabilitory-newing", "bering",
              "answers-tested", "had-the-originals", "season-15-files", "sequence"}   # dated pages that are not a series or a video
OTHER = {"findings", "research", "creator"}   # sections whose dates are not posting dates
bad = []

def front(f):
    m = re.match(r"---\n(.*?)\n---", f.read_text(), re.S)
    return {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+): *(.*)$", m[1], re.M)} if m else {}

def number(s):
    m = re.search(r"\d[\d,]*", s)
    return int(m[0].replace(",", "")) if m else None

# what we hold, counted from files
man = json.load(open(P / "viewer/web/manifest.json"))
held = collections.Counter()
for v in man["videos"]:
    if v["coll"] in ("brother", "belt"): held["sn-brother" if v["coll"] == "brother" else "belt"] += 1
    elif v["coll"] == "brine": held["brine"] += 1
    elif v["coll"] == "series": held[{"numbered": "numbered-second-channel"}.get(v["group"].lower(), v["group"].lower())] += v["slug"] != "brother-2b"   # a second upload of the same video
    else:
        s = v["slug"]; s = re.sub(r"^(or|azo|form)-\d+$", r"\1", s)
        s = {"brill-49999-short": "brill-49999", "brill-49999-long": "brill-49999", "resqen": "sqen", "limit-short": None}.get(s, s)
        if s: held[s] += 1
rows = lambda f: sum(1 for _ in csv.reader(open(P / f))) - 1
for s in ("el", "ria", "lee", "april-10", "nil"): held[s] = rows(f"transcripts/twitter/{s}.csv")
held["point"] = rows("transcripts/twitter/point-positions.csv")
for s in ("cab", "mul"): held[s] = rows(f"transcripts/twitter/{s}-values.csv")
for x in csv.DictReader(open(P / "transcripts/retranscribed.csv")):
    if re.fullmatch(r"♐\s*\d+", x["title"]): held["original-series"] += 1
    if re.fullmatch(r"♐\s*BRILL \d+", x["title"]): held["brill"] += 1
held["brill"] += sum("BRILL 37067" in json.load(open(f)).get("title", "") for f in P.glob("sources/web-finds/youtube-reuploads/*.info.json"))   # the one later copy
held["fmi"] = len(list(P.glob("archive-org/unfavorable-semicircle-archive/extracted/*/Twitter/FMI series/*.mp4")))
titles = [json.load(open(f)).get("title", "") for f in P.glob("sources/web-finds/youtube-reuploads/*.info.json")]
for s in ("second", "strand"): held[s] = sum(t.startswith("♐" + s.upper()) for t in titles)

groups, states = {"first", "second", "stabilitory-newing", "twitter", "ot", "disputed"}, collections.Counter()
for name, f in sorted(PAGES.items()):
    fm = front(f)
    if "state" not in fm:
        if fm.get("date") and name not in NOT_VIDEOS and f.parent.name not in OTHER: bad.append(f"{name}: has a date but no state")
        continue
    states[fm["state"]] += 1
    if fm["state"] not in ("solved", "partly solved", "open"): bad.append(f"{name}: state {fm['state']}")
    if fm.get("group") not in groups: bad.append(f"{name}: group {fm.get('group')}")
    if not fm.get("shows"): bad.append(f"{name}: no shows")
    if name != "zoro" and not re.fullmatch(r"\d{4}-\d\d-\d\d", fm.get("date", "")): bad.append(f"{name}: date {fm.get('date')}")
    total, kept = number(fm.get("count", "1")), fm.get("held", "all")
    got = 0 if kept == "none" else total if kept == "all" else number(kept)
    if got is None: bad.append(f"{name}: held is {kept!r}")
    elif got != held[name]: bad.append(f"{name}: header says {got} held, files give {held[name]}")
    if got and got > total: bad.append(f"{name}: more held than posted")
print(*bad, sep="\n"); print(f"{sum(states.values())} pages:", dict(states), "| disagreements:", len(bad))
sys.exit(bool(bad))
