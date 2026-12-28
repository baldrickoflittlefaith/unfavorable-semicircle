"""The eight sounds labelled by hand on 22 and 23 December 2026, after fin.py ran. It does not know them.
python3 -I analysis/log-checks/hand_labels.py FROM_FIN.csv OUT.csv [SAVED.csv]      With SAVED.csv it also lists the rows that differ."""
import csv, sys, collections
NEW = {"8f19374a": ("odd music", "2"), "63577f5e": ("odd music + A", "odd music"), "38d8013a": ("odd music", ""), "991c371a": ("odd music", ""),
       "c4fe3560": ("odd music", ""), "4d5ae083": ("glitchy sounds", "3"), "b600c31c": ("glitchy sounds", "3"), "a24aace6": ("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", "")}  # start of audio_md5: (new label, label before)
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"))); n = collections.Counter()
for r in rows:
    k = r["audio_md5"][:8]
    if k in NEW and r["transcript"] != NEW[k][0]:
        assert r["transcript"] == NEW[k][1], r
        r["transcript"] = NEW[k][0]; r["status"] = "corrected" if r["old_transcript"] else "filled"; n[k] += 1
w = csv.DictWriter(open(sys.argv[2], "w", newline="", encoding="utf-8"), list(rows[0])); w.writeheader(); w.writerows(rows)
print("changed", sum(n.values()), dict(n)); print(collections.Counter(r["status"] for r in rows))
if len(sys.argv) > 3:
    old = list(csv.DictReader(open(sys.argv[3], encoding="utf-8")))
    d = [(a, b) for a, b in zip(rows, old) if a != b]; print("rows", len(rows), len(old), "| different", len(d))
    for a, b in d[:20]: print(" now", list(a.values()), "\n saved", list(b.values()))
