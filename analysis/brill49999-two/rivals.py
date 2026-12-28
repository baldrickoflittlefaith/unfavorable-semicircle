"""rivals.py WORK READING.npy SEGMENTS.json CLIPS.pkl : the rivals of the 9s, CHECKS.txt 04:57. First half as voice.py. Scoring as in analysis/voice-hunt/slots49999.py. CLIPS.pkl: the known clips of other videos (made by analysis/transcription)."""
import sys, json, pickle, numpy as np
from scipy.signal import resample_poly
from scipy.fft import rfft, irfft
S = sys.argv[1] + "/"; AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; SR = 4000; N = 1 << 17; t = np.load(sys.argv[2]).astype(float); fr = np.fft.rfftfreq(N, 1 / SR); OUT = (fr < 90) | (fr > 1700)
def rs(x): m = len(x) // 4 * 4; F = np.fft.rfft(x[:m]); return np.fft.irfft(F[:m // 8 + 1], m // 4) / 4
def bp(F): F = F.copy(); F[..., OUT] = 0; return F
seg = json.load(open(sys.argv[3])); T = [rs(t[int((s["start"] - .03) * 16000):int((s["start"] + max(s["length"], .3) + .05) * 16000)]) for s in seg]; FT = [bp(rfft(x, N)) for x in T]; FA = np.array(FT, "c8"); LT = np.array([len(x) for x in T])
COP = {"WebM": np.load(S + "w.npy", mmap_mode="r"), "MP4": np.load(S + "m2.npy", mmap_mode="r"), "average": np.load(S + "v.npy", mmap_mode="r")}
FOUR = (103.77, 632.51, 999.10); PL = [("-2", -3.4), ("0", -1.86), ("4", 0)] + [("9" if k < 4 else "+%d" % k, 1.55 * k - .03) for k in range(1, 7)]
def cut(c, st): return resample_poly(np.array(COP[c][int(st * 44100):int((st + 20) * 44100)], float), 40, 441, axis=0) * 32768
def chans(q): return {"L": q[:, 0], "R": q[:, 1], "D": q[:, 0] - q[:, 1]}
def score(ch, at, wh):
    """best score of each character within 0.15 s of 6 + at, over the sides"""
    best = np.zeros(36); lo = int((6 + at - .15) * SR); hi = lo + int(.3 * SR); side = [""] * 36
    for c, a in ch.items():
        A = bp(rfft(a - a.mean(), N)); W = 1 / np.sqrt(np.convolve(abs(A) ** 2, np.ones(513) / 513, "same") + 1e-6 * (abs(A) ** 2).max()) if wh else 1.; B = A * W; y = irfft(B, N); cs = np.r_[0, np.cumsum(y * y)]; i = np.arange(lo, hi); E = len(a)
        F = FA * W; e = (abs(F) ** 2).sum(1) * 2 / N; r = np.abs(irfft((B.astype("c8") * np.conj(F)).astype("c8"), N, axis=1))[:, lo:hi]
        r = r / np.sqrt((cs[np.minimum(i + LT[:, None], N)] - cs[i] + cs[-1] / E * 50) * e[:, None]); m = r.max(1)
        for k in np.flatnonzero(m > best): best[k] = m[k]; side[k] = c
    return best, side
def named(b, drop=None):
    b = b.copy()
    if drop is not None: b[drop] = -1
    o = np.argsort(-b); return AL[o[0]], b[o[0]], AL[o[1]], b[o[1]]
# real clips of other videos, one a character, on the scale of the reading
A, lab, mem, path = pickle.load(open(sys.argv[4], "rb")); CL = {}; QL = {}
for h, a in A.items():
    if len(a) > 5 * 16000 or a.std() < 1e-4: continue
    x0 = rs(a - a.mean()); X = rfft(x0, N); bq = (0,)
    for k in range(36):
        r = irfft(X * np.conj(rfft(T[k], N)), N); s = int(np.abs(r).argmax()); s = s - N if s > N // 2 else s
        x = np.r_[np.zeros(max(0, -s)), x0[max(0, s):]][:len(T[k])]; x = np.r_[x, np.zeros(len(T[k]) - len(x))]; q = abs(x @ T[k]) / np.sqrt((x @ x + 1e-9) * (T[k] @ T[k]))
        if q > bq[0]: bq = (q, k, x / ((x @ T[k]) / (T[k] @ T[k])))
    if bq[0] >= .95 and bq[0] > QL.get(AL[bq[1]], 0): QL[AL[bq[1]]] = bq[0]; CL[AL[bq[1]]] = bq[2]
print("clips and their likeness with the reading:", " ".join(f"{l} {QL[l]:.3f}" for l in AL if l in QL))
print("\nclips from other videos:", len(CL), "missing:", [c for c in AL if c not in CL])
def bpt(x): return irfft(bp(rfft(x, N)), N)[:len(x)]

z = np.zeros((20 * SR, 2)); z[6 * SR:6 * SR + len(CL["9"]), 1] = CL["9"] * 1e4; b, _ = score({"R": z[:, 1]}, 0, 0); print("(a) clean clip of the 9, raw:", "%s %.3f, next %s %.3f" % named(b)); o = [(lambda b: (named(b)[1] - named(b)[3], l))(score({"R": np.r_[np.zeros(6 * SR), CL[l], np.zeros(14 * SR - len(CL[l]))]}, 0, 0)[0]) for l in AL]; print("    clean margins of all characters:", " ".join("%s %.2f" % (l, m) for m, l in sorted(o)))
for four in FOUR:
    q = cut("average", four - 6); k9 = AL.index("9"); Y = irfft(bp(rfft(q[:, 1], N)) * np.conj(FT[k9]), N); en = (abs(FT[k9]) ** 2).sum() * 2 / N; base = [cut("average", four - 6 + dt) for dt in (-20, -17, -14, -11, -8, 12, 15, 18, 21, 24)]
    for n in (1, 2, 3):
        at = 1.55 * n - .03; lo = int((6 + at - .15) * SR); g = np.abs(Y[lo:lo + int(.3 * SR)]).max() / en; b, _ = score(chans(q), at, 0); v = named(b); mar = v[1] - v[3]; R = []
        for q0 in base:
            for l, x in CL.items(): q1 = q0.copy(); q1[6 * SR:6 * SR + len(x), 1] += g * x; b, _ = score(chans(q1), 0, 0); m = named(b); R.append((l, m[0], m[1] - m[3], m[1]))
        n9 = [r for r in R if r[0] == "9"]; f = [r for r in R if r[0] != "9" and r[1] == "9"]
        print(f"{four + at:.2f} s: loudness {g:.0f}, margin {mar:.3f} for {v[0]}; planted 9 named 9: {sum(r[1] == '9' for r in n9)} of 10, score middle {np.median([r[3] for r in n9]):.2f}, margins {min(r[2] for r in n9):.3f} to {max(r[2] for r in n9):.3f}; other characters named 9: {len(f)} of 350 {[(r[0], round(float(r[2]), 3)) for r in f]}; all named rightly {sum(r[0] == r[1] for r in R)} of 360", flush=True)
