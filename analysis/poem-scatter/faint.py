"""faint.py SCRATCH   Are there characters between 33 and 37, which the search for marks (over 38) cannot see?   After read_page.py. Same command form.
Subtracts the marks found, and averages what is left at every blank place over the three copies (sampling instants from analysis/poem-page/facts.txt)."""
import sys, numpy as np, collections
sys.path.insert(0, "analysis/poem-page"); sys.path.insert(0, "analysis/poem-scatter"); from read_one import *
import glob; A = "archive-org/unfavorablesemicircle_201912/youtube2/"; N = 121784
COPY = {"FEND 12": (A + "FEND 12-aHdHjDQxbOo.webm", 0, .98), "FOND": (A + "FOND 0-3a9LSIXuKNc.webm", 87.31, .99), "MAX TEND": (glob.glob("one-offs/second-channel/*MAX_TEND*")[0], 87.35, .51)}
R = []; M = []
for n, (f, t, s) in COPY.items():
    w, _ = sound(f, t); lev, _, _, v = solve(w, s, N); sm = learn(lev, v); lev, _, _, v = solve(w, s, N, sm); left = v - np.convolve(lev - 32, sm, "same"); R.append(np.convolve(left, sm[::-1], "same") / (sm @ sm) * .967); M.append(lev != 32)
R = np.array(R); blank = ~np.any(M, 0); blank[:300] = blank[-300:] = False; m = R.mean(0); sd = m[blank].std(); core = 1.4826 * np.median(np.abs(m[blank])); print("blank places %d; what is left there, average of three copies: robust sd %.3f bytes; each copy %s" % (blank.sum(), core, np.round(R[:, blank].std(1), 3)))
peak = blank & (m >= np.roll(m, 1)) & (m >= np.roll(m, -1)); i = np.flatnonzero(peak & (m > .6) & (R.min(0) > .3)); print("places over 0.6 in the average and 0.3 in every copy: %d" % len(i)); print(sorted(collections.Counter(np.round(m[i], 1).tolist()).items()))
print("the same below a blank: %d" % np.sum(blank & (m < -.6) & (R.max(0) < -.3)))
np.savez(sys.argv[1] + "/faint.npz", place=i, value=32 + m[i], near=np.array([min(abs(k) for k in range(-3, 4) if not blank[j + k]) if any(not blank[j + k] for k in range(-3, 4)) else 9 for j in i]))
z = np.load(sys.argv[1] + "/faint.npz"); print("byte number, character number:", [(int(p), round(float(q), 2), int(r)) for p, q, r in zip(z["place"], z["value"], z["near"])][:80])
