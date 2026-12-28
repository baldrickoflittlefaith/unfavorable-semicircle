"""python3 verdict.py > verdict.tsv: the marks of CHECKS.txt for the sound of every copy against the copy in use (S1 as amended, S2, S5, S7)."""
import csv
from pathlib import Path
H = Path(__file__).resolve().parent; G = {}
for r in csv.DictReader(open(H / "sound.tsv", encoding="utf-8"), delimiter="\t"): G.setdefault(r["video"], []).append(r)
L = {}
for r in csv.DictReader(open(H / "pairs.tsv", encoding="utf-8"), delimiter="\t"): L[r["video"], r["A"], r["B"]] = r
print("video\tother_copy\tlikeness\tleft_over_dB\tother_better\tused_better\tedge_used\tedge_other\terror_used\terror_other\tlength_other_minus_used")
two = lambda r: int(r["channels"]) > 1 and float(r["unlike"]) > .001 and float(r["L-R_dB"]) > -60 and float(r["L-R_dB"]) > float(r["loud_dB"]) - 40
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
D = {r["file"]: num(r["a_seconds"]) for r in csv.DictReader(open(H / "groups.tsv", encoding="utf-8"), delimiter="\t")}
for v, C in G.items():
    u = C[0]
    for r in C[1:]:
        p = L.get((v, u["file"], r["file"])) or {}; good, bad = [], []
        if two(r) != two(u): (good if two(r) else bad).append("S1")
        e = int(r["edge"]) - int(u["edge"]); wav = r["file"].endswith((".wav", ".flac"))
        if abs(e) >= 500 and not wav: (good if e > 0 else bad).append(f"S2 {e:+d} Hz")
        x, y = num(u["error3_dB"]), num(r["error3_dB"])
        if x is not None and y is not None and abs(x - y) >= 1: (good if y < x else bad).append(f"S5 {y - x:+.1f} dB")
        d = D[r["file"]] - D[u["file"]]
        if d >= 1: good.append(f"S7? {d:+.1f} s at {r['tail_dB']} dB")
        if d <= -1: bad.append(f"S7? {d:+.1f} s")
        print(v, r["file"], p.get("likeness", ""), p.get("left_over_dB", ""), "; ".join(good), "; ".join(bad), u["edge"], r["edge"], u["error3_dB"], r["error3_dB"], f"{d:.1f}", sep="\t")
