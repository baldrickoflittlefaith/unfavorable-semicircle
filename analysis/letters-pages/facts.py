"""Counts used on the wiki pages about the letters, the seasons and the missing videos.
Run from the project folder: nice python3 -I analysis/letters-pages/facts.py > analysis/letters-pages/facts.txt
Season, count, sound: analysis/original-series/parts.tsv and analysis/videos.csv. Three season 10 rows of videos.csv hold the time their
files were rewritten (analysis/README.md); listed upload times are used for dates and pauses."""
import csv, re, statistics as S, collections as C, datetime as D
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8")))
P = list(csv.DictReader(open("analysis/original-series/parts.tsv", encoding="utf-8"), delimiter="\t"))
L = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t")}
U = [v for v in V if v["series"] == "unnamed"]; B = [v for v in V if v["series"] == "brill"]
by = C.defaultdict(list); [by[v["season"]].append(v) for v in U]; by["7a"], by["7b"] = by["7"][:270], by.pop("7")[270:]
print("1. COUNTS. videos.csv:", len(V), "original", len(U), "BRILL", len(B)); tot = C.Counter()
kind = lambda c: "one character" if len(c) == 1 else "whole reading" if len(c) == 36 else "A, B, C" if c == "ABC" else "silence" if c == "silence" else "other"
for p in P:
    v = by[p["part"]]; k = C.Counter(kind(x["char"]) for x in v); tot.update(k); print("  ", p["part"], len(v), "OK" if len(v) == int(p["count"]) else "DIFFERS", p["start_utc"], p["end_utc"], dict(k), len({x["char"] for x in v if len(x["char"]) in (1, 36)}), "sounds of the voice")
print("   original:", dict(tot), "| BRILL:", dict(C.Counter(kind(x["char"]) for x in B)))
ten = [x["char"] for s in "2 3 4 5 7b 8 11 13 14 16".split() for x in by[s] if x["char"]]; print("   ten seasons with every character:", len(ten), "; season 4:", C.Counter(x["char"] for x in by["4"] if len(x["char"]) == 1).most_common()[0::35])
print("   only 0 and 1 (6, 7a, 9, 10):", sum(len(by[s]) for s in ("6", "7a", "9", "10")))
b4 = [x for s in "2 3 4 5 6 7a 7b 8 9 10".split() for x in by[s] if len(x["char"]) == 1]; print("   characters before 12 June 2015:", len(b4), "not 0 or 1:", sum(x["char"] not in "01" for x in b4))
n = C.Counter(int(x["number"]) for x in U); print("   titles", min(n), "to", max(n), "| used more than once", sum(k > 1 for k in n.values()), "| equal pairs", sum(k * (k - 1) // 2 for k in n.values()), "| even draws give", round(len(U) * (len(U) - 1) / 2e6))
print("2. PACE AND PAUSES, by listed upload time")
T = lambda x: D.datetime.fromisoformat(L[x["youtube_id"]][:19]) if L.get(x["youtube_id"]) else None
for s in ("7b", "16", "17"):
    t = sorted(filter(None, map(T, by[s]))); d = [(b - a).total_seconds() for a, b in zip(t, t[1:])]; long = [(str(t[i])[5:16], round(x / 60, 1)) for i, x in enumerate(d) if x >= 300]
    print("  ", s, "median interval", S.median(d), "s; most common", C.Counter(d).most_common(4), "| pauses of 5 minutes or more:", len(long), long)
e = {}
for s in by:
    t = sorted(filter(None, map(T, by[s]))); e[s] = sum(480 <= (b - a).total_seconds() < 660 for a, b in zip(t, t[1:]))
print("   pauses of 8 to 11 minutes in each season:", e)
print("3. BLACK VIDEOS of season 11, in file order:", "".join(x["char"] if len(x["char"]) == 1 else "*" for x in by["11"] if x["r"] == x["g"] == x["b"] == "0"))
q = {x["title"]: x for x in by["9"]}; a, b = q["♐662055"], q["♐458615"]; print("   season 9's one exact pair:", a["char"], b["char"], "file times", abs(int(a["time_utc_epoch"]) - int(b["time_utc_epoch"])), "s apart, listed", abs((T(a) - T(b)).total_seconds()))
t = open("analysis/dots-survey/pairs.txt").read(); f = lambda k: [float(x) for x in re.search(k + r".*?same picture +(\d+) +same sound too +(\d+) +luck +([\d.]+)", t).groups()]; c, s9 = f("C dot visible, same place"), f(r"season  9:.*?; C")
print("4. SAME COLOUR AND DOT: all seasons", c, "| season 9", s9, "| all but season 9", [round(x - y, 1) for x, y in zip(c, s9)])
print("5. LABELS MADE BY EAR IN 2016 against the place in the reading, videos of the original series and BRILL"); o = C.defaultdict(C.Counter)
for r in csv.DictReader(open("transcripts/retranscribed.csv", encoding="utf-8")):
    if len(r["transcript"]) == 1 and r["old_transcript"]: o[r["transcript"]][r["old_transcript"]] += 1
print("   always the same:", "".join(c for c in A if set(o[c]) == {c})); [print("  ", c, dict(o[c])) for c in A if set(o[c]) != {c}]
g = sum(o[c][c] for c in A); print("   agree", g, "of", sum(sum(x.values()) for x in o.values()))
print("6. FIRST 100 of season 2:", "".join(x["char"] if len(x["char"]) == 1 else "*" for x in by["2"])[:100])
