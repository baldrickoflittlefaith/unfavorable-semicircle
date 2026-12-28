"""slots49999.py FILE TEMPLATE.npy SEGMENTS.json: BRILL 49999, one place at a time. The 4 fixes the clock (the others found lie 1.86 s before it and every 1.55 s after it).
Scores all 36 characters within 0.15 s of each position from two before the 4 to six after it. Rule, from spell49999.py: a character counts if it scores over 0.33 (whitened) or 0.6 (raw) and 1.15 times the next."""
import sys; F0, TP, SG = sys.argv[1:4]; src = open(__file__.replace("slots", "spell")).read().split("for st in")[0]; exec(src)
for four in (103.77, 632.51, 999.10):
    print("4 at", four); st = four - 6; q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-i", F0, "-t", "20", "-ar", "4000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).reshape(-1, 2).astype(float); N = 1 << 17
    for name, at in [("-2", -3.4), ("-1", -1.86), ("4", 0)] + [("+%d" % k, 1.55 * k - .03) for k in range(1, 7)]:
        out = []
        for w in (0, 1):
            V = []
            for c, a in (("L", q[:, 0]), ("R", q[:, 1]), ("D", q[:, 0] - q[:, 1])):
                A = bp(np.fft.rfft(a - a.mean(), N), N); W = 1 / np.sqrt(np.convolve(abs(A) ** 2, np.ones(513) / 513, "same") + 1e-6 * (abs(A) ** 2).max()) if w else 1; B = A * W; y = np.fft.irfft(B, N); cs = np.r_[0, np.cumsum(y * y)]; lo = int((6 + at - .15) * SR); hi = lo + int(.3 * SR)
                for k, x in enumerate(T):
                    F = bp(np.fft.rfft(x, N), N) * W; r = np.abs(np.fft.irfft(B * np.conj(F), N))[:len(a)]; e = np.minimum(np.arange(len(a)) + len(x), N); r /= np.sqrt((cs[e] - cs[:len(a)] + cs[-1] / len(a) * 50) * (abs(F) ** 2).sum() * 2 / N); V.append((r[lo:hi].max(), AL[k], c))
            V.sort(reverse=True); u = next(v for v in V if v[1] != V[0][1]); nine = max(v for v in V if v[1] == "9"); ok = V[0][0] > (.33 if w else .6) and V[0][0] > 1.15 * u[0]
            out.append("%s %.2f %s next %s %.2f, 9: %.2f %s" % (V[0][1], V[0][0], V[0][2], u[1], u[0], nine[0], "COUNTS" if ok else ""))
        print("  %3s | raw %-40s | whitened %s" % (name, *out))
