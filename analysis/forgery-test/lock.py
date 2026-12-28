"""Part 1 for LOCK.  python3 -I lock.py YUVDIR   (needs precision2.py to have run: it makes the nudged colours the forger starts from)"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fill import *; from checks import *; from PIL import Image
R = PROJECT + "/"; S = sys.argv[1]
P = np.asarray(Image.open(R + "sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(float); i = np.floor(np.arange(49342) * 19 / 15 + .35).astype(int)
V = np.zeros((62500, 3)); V[i] = np.load(S + "/nudged.npy"); V = V.reshape(250, 250, 3); known = np.zeros(62500, bool); known[i] = 1; known = known.reshape(250, 250); phase = (np.arange(62500) % 19).reshape(250, 250)
U = [p for p in range(19) if not known[phase == p].any()]; print("phases no video shows", U, " pixels", (~known).sum())
s = next(s for s in range(1, 19) if not {(u + s) % 19 for u in U} & set(U)); hid = np.isin(phase, [(u + s) % 19 for u in U]); print("hidden phases for the fair score: shift", s, " pixels", hid.sum())
seeds = range(1, 21); plain = ("N nearest", "I blend", "M model mean")
def line(n, d): print(f"  {n:16s} fit {d['fit']:.3f}  mean error {d['error']:5.1f}  lit or dark right {d['litdark']:.3f}  lit pixels with the colour right within 8: {d['close']:.4f}")
print("\n1. FAIR SCORE on the hidden pixels (truth = what the video shows)"); W = fills(V, known & ~hid, seeds)
print(f"  baseline, always dark: right about lit or dark {(V[hid].mean(1) <= 40).mean():.3f}; mean error of always guessing black {V[hid].mean():.1f}")
for n in plain: line(n, score(W[n], V, hid))
for n in ("G grain copy", "D model draw"): d = [score(W[f"{n} {k}"], V, hid) for k in seeds]; line(n, {k: np.mean([x[k] for x in d]) for k in d[0]})
real = fills(V, known, seeds); names = ("N nearest", "I blend", "M model mean", "G grain copy 1", "D model draw 1"); np.save(S + "/lockfills.npy", np.stack([real[k] for k in names]).astype(np.uint8)); gone = ~known
print("\n   the same fills of the real gaps, against the account's pixels (not a truth: it says how far a forger lands from the account)")
for n in names: line(n, score(real[n], P, gone))
print("\n2. CHECKS   shown average / unseen average / chance;  F = fails at 0.001"); rows = {"account": table(P, phase, U), **{n: table(real[n], phase, U) for n in names}}
for c in rows["account"][0]: print(f"  {c}\n" + "\n".join(f"      {n:16s} {r[0][c][0]:8.3f} {r[0][c][1]:8.3f}  {r[0][c][2]:.2g}{'  F' if not r[0][c][2] >= .001 else ''}" for n, r in rows.items()))
for n in ("G grain copy", "D model draw"):
    q = [table(real[f"{n} {k}"], phase, U)[0] for k in seeds]; print(f"  {n}, 20 seeds, times each check failed:", {c[0]: sum(not x[c][2] >= .001 for x in q) for c in q[0]})
print("  k in full (down, right, pairs, unseen link, shown link, z):"); [print("     ", n, [(a, b, c, round(float(d), 3), round(float(e), 3), round(float(f), 1)) for a, b, c, d, e, f in r[1]]) for n, r in rows.items()]
print("\n  l learned test: AUC for unseen against shown, then the controls", flush=True)
for n in ("account", *plain, "G grain copy 1", "G grain copy 2", "G grain copy 3", "D model draw 1", "D model draw 2", "D model draw 3"):
    a, c = learned(P if n == "account" else real[n], phase, U); print(f"      {n:16s} {a:.4f}   controls {min(c):.4f} to {max(c):.4f} ({len(c)}){'  F' if a > max(c) and a > .52 else ''}", flush=True)
