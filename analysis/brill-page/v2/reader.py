"""Two counts asked for by a fresh reader. 1: how many BRILL videos would share colour and sound with another if there were no dots. 2: how complete the numbers were that people heard live after 29273.
nice PYTHON -B analysis/brill-page/v2/reader.py > analysis/brill-page/v2/reader.txt"""
import csv, collections as C, numpy as np
z = np.load("analysis/layout/tab.npz", allow_pickle=True); m = z["season"] == 99
ch = {int(x["number"]): x["char"] for x in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if x["series"] == "brill"}
for q, name in ((None, "colours as measured"), (1, "colours rounded to whole levels")):
    col = {n: tuple(c if q is None else np.round(c)) for n, c in zip(z["num"][m].tolist(), z["rgb"][m])}; c = C.Counter((tuple(col[k]), ch[k]) for k in col)
    print(f"1. {name}: {len(set(map(tuple, col.values())))} colours, {len(c)} kinds of colour and sound among {len(col)} videos; {len(col) - len(c)} ({1 - len(c) / len(col):.0%}) repeat an earlier one")
n = {int(l.split("\t")[0]) for l in list(open("sources/web-finds/reddit/lost_brill_transcripts_by_ear.tsv"))[1:]}
for a, b in ((39448, 39548), (40173, 40220)): print(f"2. numbers {a} to {b}: {len([k for k in range(a, b + 1) if k in n])} of {b - a + 1} written down; absent {[k for k in range(a, b + 1) if k not in n]}")
