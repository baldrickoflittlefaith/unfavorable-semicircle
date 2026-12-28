"""Where does the plain text not fit, and which small change would mend it?   PYTHON -B places.py VIDEO EMPTYFOLDER   (after layouts.py and rivals.py)
A stretch between two well-explained parts is tried with every text made of the pieces below; the misses are compared."""
import sys; sys.dont_write_bytecode = True
import numpy as np
from quot_text import *
f = np.load(S+"/fit.npz"); val = np.load(S+"/val.npy"); s = open(S+"/text.txt", newline="").read(); n = len(val)
a = np.array([ord(c) if c != "?" else np.nan for c in s]); r = val-a[3::4]-a[2::4]/256
q_ = np.array([s[4*j:4*j+4].count("?") > 0 or not abs(r[j]) < 1.3 for j in range(n)])
t = UNIT+"\r\n"
for i in range(1, len(s)):                                                # letters left out
    x, y = s[i-1], s[i]
    if "?" not in x+y and not any(t[p] == x and ((p+1) % 14 < 14 and (t[(p+1) % 14] == y or (p == 11 and y == "E"))) for p in range(14)): q_[i//4] = True
idx = np.flatnonzero(q_); G = np.split(idx, np.flatnonzero(np.diff(idx) > 7)+1)
print("values:", n, "| characters:", len(s), "| places:", len(G))
clean = np.ones(n, bool)
for g in G: clean[g[0]:g[-1]+1] = False
print("values in clean stretches", clean.sum(), "| their misses: typical", round(float(1.48*np.median(np.abs(r[clean]))), 2), "over 0.5:", round(float(np.mean(np.abs(r[clean]) > .5)), 3), "worst", round(float(np.abs(r[clean]).max()), 2))
print("clean stretches of more than 100 values:", [(int(p[0]), int(p[-1])) for p in np.split(np.flatnonzero(clean), np.flatnonzero(np.diff(np.flatnonzero(clean)) > 1)+1) if len(p) > 100])
for g in G: i, j = max(0, g[0]-3), min(n, g[-1]+4); print(f"{i/100:.2f} to {j/100:.2f} s:", " ".join(f"{z:.1f}" for z in val[i:j]), "|", repr(s[4*i:4*j]))
