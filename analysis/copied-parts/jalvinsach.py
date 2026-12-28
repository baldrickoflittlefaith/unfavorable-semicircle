"""JALVINSACH, rows moved back: is the upside-down find (rows r and 66 - r alike) a copy?   -> jalvinsach.txt"""
import os, sys; os.environ["CUDA_VISIBLE_DEVICES"] = ""; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
f, ok, d = load()["JALVINSACH, rows moved back"]; w = ok.astype(np.float32); z = ((f > 30) - smooth((f > 30).astype(np.float32), w, 4)) * w; z -= z.sum() / w.sum() * w; out = open(OUT + "jalvinsach.txt", "w")
def say(*a): print(*a); print(*a, file=out)
def like(rows, other, dx=0, lo=0, hi=1000):
    a, b, k = z[rows, lo:hi], np.roll(z, dx, 1)[other, lo:hi], (w[rows, lo:hi] > 0) & (np.roll(w, dx, 1)[other, lo:hi] > 0); return float((a * b)[k].sum() / max(k.sum(), 1) / z[w > 0].var()), int(k.sum())
r = np.arange(0, 33)
say("all rows 0 to 32 against 66 - r:", like(r, 66 - r)); say("by the distance of the two rows:", [(int(66 - 2 * q), round(like(np.array([q]), np.array([66 - q]))[0], 3)) for q in r])
say("by columns:", [(c, round(like(r, 66 - r, 0, c, c + 100)[0], 3)) for c in range(0, 1000, 100)])
say("other axes (sum of the two rows), pairs of rows at least 10 apart:", sorted(((round(like(q := np.array([i for i in range(249) if i < s - i < 249 and s - 2 * i >= 10]), s - q)[0], 3), s) for s in range(40, 450)), reverse=True)[:8])
say("same columns, as it is, rows apart:", [(k, round(like(np.arange(0, 249 - k), np.arange(k, 249))[0], 3)) for k in (2, 4, 6, 8, 12, 16, 24, 33, 40, 60)])
say("same columns, rows 0 to 66 only:", [(k, round(like(np.arange(0, 67 - k), np.arange(k, 67))[0], 3)) for k in (1, 2, 3, 4, 6, 8, 12, 16, 24, 33, 40, 50)])
