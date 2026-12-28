"""Judges main-0.tsv and main-1.tsv.   python -B main_judge.py > main.txt"""
import csv; from pathlib import Path; D = Path(__file__).resolve().parent
R = [r for h in "01" for r in csv.DictReader(open(D / ("main-%s.tsv" % h)), delimiter="\t")]; v = lambda r: float(r["likeness"]); B = max(v(r) for r in R if r["direction"] == "backwards" and "\u2295" not in r["soundtrack"] and "RATE" not in r["soundtrack"])
print("%d soundtracks; highest backwards outside Stabilitory Newing %.3f; bound %.3f" % (len({r["soundtrack"] for r in R}), B, 1.25 * B)); [print("%.3f %s %s %s at %s s x%s" % (v(r), r["soundtrack"], r["side"], r["direction"], r["start"], r["speed"])) for r in sorted(R, key=v, reverse=True)[:40]]
