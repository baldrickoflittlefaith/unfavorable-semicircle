"""Beginning and end of the record's music, and whether both videos wander from the record together. python ends.py SOUNDS DELOCK REDLOC > ends.txt"""
import sys, re, numpy as np, lib
A = __file__.rsplit("/", 1)[0]; y = lib.load(f"{sys.argv[1]}/h1.wav"); lv = lambda v, a, w=.5: 10 * np.log10((v[int(a * lib.SR):int((a + w) * lib.SR)] ** 2).mean() + 1e-12)
print("record, level by half seconds, 0 to 7 s:", *[f"{lv(y, a):.0f}" for a in np.arange(0, 7, .5)]); print("record, 175 to 185.5 s:", *[f"{lv(y, a):.0f}" for a in np.arange(175, 185.4, .5)])
for n, f in zip(("DELOCK", "REDLOC"), sys.argv[2:4]): x = lib.load(f); L = len(x) / lib.SR; print(f"{n}: first 6 half seconds", *[f"{lv(x, a):.0f}" for a in np.arange(0, 3, .5)], "| last 16 half seconds", *[f"{lv(x, a):.0f}" for a in np.arange(L - 8, L - .4, .5)])
def off(k):
    T = open(f"{A}/measure-{k}.txt").read(); s, c = map(float, re.search(r"first 100 s: record second = video second / ([\d.]+) \+ ([\d.]+)", T).groups()); s2, c2 = map(float, re.search(r"whole length .*? video second / ([\d.]+) \+ ([\d.]+)", T).groups())
    P = np.array([[float(v) for v in m] for m in re.findall(r"^ +([\d.]+) s +([+-][\d.]+) s +[+-][\d.]+ +([\d.]+)$", T, re.M)]); t = P[:, 0] / s + c + P[:, 1]; return t, t - P[:, 0] / s2 - c2, P[:, 2]
a, da, _ = off("D"); b, db, _ = off("R"); k = (np.abs(da) < .3); a, da = a[k], da[k]; e = np.interp(a, b, db); g = lambda n: np.corrcoef(da[n:] if n >= 0 else da[:n], e[:len(e) - n] if n >= 0 else e[-n:])[0, 1]
print(f"distance from the straight line, DELOCK against REDLOC at the same second of the record: correlation {g(0):.2f} over {len(a)} pieces; the same shifted by 4 to 12 pieces: {min(g(n) for n in range(4, 13)):.2f} to {max(g(n) for n in range(4, 13)):.2f}; typical difference {np.median(np.abs(da - e)):.3f} s")
a, da, la = off("D"); b, db, lb = off("R"); k = (np.abs(da) < .3) & (la >= .15); j = lb >= .1; a, da = a[k], da[k]; e = np.interp(a, b[j], db[j])     # added after the line above was seen: only pieces that fit well
print(f"the same without weak pieces (likeness under 0.15 in DELOCK, 0.10 in REDLOC): correlation {g(0):.2f} over {len(a)} pieces; shifted: {min(g(n) for n in range(4, 13)):.2f} to {max(g(n) for n in range(4, 13)):.2f}; typical difference {np.median(np.abs(da - e)):.3f} s")
