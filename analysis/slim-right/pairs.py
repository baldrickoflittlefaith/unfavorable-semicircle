"""pairs.py VDIR: are neighbouring numbers of SLIM's right side equal in pairs (two equal channels)? Mark in CHECKS.txt."""
import sys, numpy as np; from words16 import wave, M
for nm in ("SLIM 0", "SLIM 1"):
    w, k = wave(nm); v = w[::M]; off = (k+2) % 4; Q = v[off:]; Q = Q[:len(Q)//4*4].reshape(-1, 4); full = Q.max(1) > 124; top = np.abs(Q-np.median(Q[(np.abs(Q-np.median(Q[:150], 0)).max(1) < 9)], 0)).max(1) < 9; ramp = np.ptp(Q, axis=1) < 6
    i = np.arange(len(Q)-1); ok = ~(top | ramp | full)[:-1] & ~(top | ramp | full)[1:]; d = np.abs(Q[1:]-Q[:-1]).mean(1)
    for name, h in (("first half", i < len(i)//2), ("second half", i >= len(i)//2)): a, b = (d[ok & h & (i % 2 == p)] for p in (0, 1)); print(nm, name, "middle difference: pairs 0-1 %.2f, pairs 1-2 %.2f" % (np.median(a), np.median(b)), "| under 3 units: %.3f and %.3f of" % ((a < 3).mean(), (b < 3).mean()), len(a), len(b))
print("\nstretches of the highest number (tone at full size) of 6 numbers or more:")
for nm in ("SLIM 0", "SLIM 1"):
    v = np.load(f"{sys.argv[1]}/{nm.replace(' ', '')}.v.npy"); t = v >= 32512-512; e = np.diff(np.r_[0, t.astype(int), 0]); a = np.flatnonzero(e == 1); b = np.flatnonzero(e == -1); k = b-a >= 6; T = "".join("01"[int(q)] for q in t); alt = sum(T[max(0, i-6):i].endswith("0101"[:4][::1]) or T[max(0, i-6):i].endswith("1010") for i in a[k])
    print(nm, k.sum(), "stretches: start at even places %.2f, end at even places %.2f" % ((a[k] % 2 == 0).mean(), (b[k] % 2 == 0).mean()), "| start after an alternation:", alt, "| even length: %.2f" % ((b-a)[k] % 2 == 0).mean())
