"""Question 3, step 3b: stretches in which one of the two sounds stands still.   PY -B layers_two.py WORK > layers_two.txt"""
import sys, subprocess, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfiltfilt
from layers import dec, flat, pairs, SC, S, H
W = Path(sys.argv[1]); hp = butter(2, 20, "high", fs=S, output="sos"); w = 2205
for n, f in (("SQEN", "SQEN.mp4"), ("RESQEN", "RESQEN-GG5xjCIIaEE.webm"), ("WINGSET", "WINGSET-AFsdkATR-Jk.webm"), ("LANYARD", "♐LANYARD-s-H9-8YWU9c.mp4")):
    x = dec(SC / f)[:, 0]; fl = flat(x); p = pairs(x); p = p[np.abs(p[:, 2] - p[:, 1] - .95) < .06]; mid = (p[:, 1] + p[:, 2]) / 2; r = []; i = 0
    while i < len(p):
        k = i
        while k + 1 < len(p) and p[k + 1, 0] - p[k, 0] == w and abs(mid[k + 1] - mid[i]) < .1: k += 1
        if k - i + 1 >= 10: r.append((int(p[i, 0]), int(p[k, 0]) + w, float(np.median(mid[i:k + 1]))))
        i = k + 1
    q = np.where(fl, x, np.nan); lev = q[~np.isnan(q)]; three = [(np.abs(q[a:a + 22050]) < .12).mean() > .08 and (q[a:a + 22050] < -.8).mean() > .08 and (q[a:a + 22050] > .8).mean() > .08 for a in range(0, len(x) - 22050, 22050)]
    print("%s: windows with two heights 0.95 apart %d (%.1f s); unbroken stretches of 0.5 s or more: %d (%.1f s); half seconds with three heights %d of %d" % (n, len(p), len(p) * .05, len(r), sum(b - a for a, b, _ in r) / S, sum(three), len(three))); bad = tot = wb = 0
    for a, b, m in r:
        h = (a + b) // 2; u = x[a:h][fl[a:h]]; v = x[h:b][fl[h:b]]; lo, hi = np.median(u[u < m]), np.median(u[u >= m]); g = lambda s: np.minimum(np.abs(v - lo - s), np.abs(v - hi - s)) > .12; bad += g(0).sum(); wb += min(g(.475).sum(), g(-.475).sum()); tot += len(v); print("   %7.2f to %7.2f s, middle %+.2f, heights %+.3f %+.3f, contradictions in the second half %.1f%%" % (a / S, b / S, m, lo, hi, 100 * g(0).mean()))
    if not r: continue
    print("   all: contradictions %.2f%% of %d rests; with the other pair of heights %.1f%%" % (100 * bad / tot, tot, 100 * wb / tot)); r = sorted(r, key=lambda z: z[0] - z[1])[:6]; out = []
    for a, b, m in sorted(r): out += [.3 * sosfiltfilt(hp, np.where(x[a:b] > m, .475, -.475)), np.zeros(S // 3)]
    (W / "o.f32").write_bytes(np.concatenate(out).astype("<f4").tobytes()); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / "o.f32"), "-b:a", "128k", str(H / f"{n.lower()}-one-sound-alone.mp3")], stdin=subprocess.DEVNULL); print("   saved: the six longest, in order of time:", [(round(a / S, 2), round(b / S, 2)) for a, b, _ in sorted(r)])
