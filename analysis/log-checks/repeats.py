#!/usr/bin/env python3
"""Are the characters in a transcript spread evenly, and how often does one come twice running?
python3 -I analysis/log-checks/repeats.py transcripts/twitter/el.csv ...      Two clips are neighbours if their numbers follow on."""
import collections, csv, sys
for f in sys.argv[1:]:
    rows = list(csv.DictReader(open(f, encoding="utf-8"))); by = {}
    for r in rows: by.setdefault(int(r["number"]), r["transcript"])
    one = {n: t for n, t in by.items() if len(t) == 1}; k = collections.Counter(one.values()); n = len(one); e = n / 36
    pairs = [(one[i], one[i + 1]) for i in one if i + 1 in one]; p = 1 / 36
    print(f.rsplit("/", 1)[-1], len(rows), "clips,", len(by), "different numbers,", n, "with one clear character,", len(k), "different | chi-square",
          round(sum((v - e) ** 2 / e for v in k.values()) + (36 - len(k)) * e, 1), "(35 expected) | neighbours", len(pairs), "| same twice running", sum(a == b for a, b in pairs), "| expected", round(len(pairs) * p, 1), "| lowest score", min(float(r["score"]) for r in rows))
