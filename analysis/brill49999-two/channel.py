"""channel.py WORK READING.npy SEGMENTS.json CLIPS.pkl : CHECKS.txt 05:08, speed and filter of the voice. First half as voice.py. Scoring as in analysis/voice-hunt/slots49999.py. CLIPS.pkl: the known clips of other videos (made by analysis/transcription)."""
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

AT = [(f, 1.55 * n - .03) for f in FOUR for n in (1, 2, 3)]; Q = {c: {f: cut(c, f - 6) for f in FOUR} for c in COP}
def one(y, x, at): # likeness of template x near 6 + at in y (right side)
    F = bp(rfft(x, N)); B = bp(rfft(y - y.mean(), N)); z = irfft(B, N); cs = np.r_[0, np.cumsum(z * z)]; lo = int((6 + at - .15) * SR); i = np.arange(lo, lo + int(.3 * SR)); r = np.abs(irfft(B * np.conj(F), N))[i] / np.sqrt((cs[i + len(x)] - cs[i]) * (abs(F) ** 2).sum() * 2 / N); return r.max(), int(i[r.argmax()])
print("(a) speed: likeness, average, right side"); sp = np.arange(.96, 1.0401, .0025)
for l, places in (("4", [(f, 0) for f in FOUR]), ("9", AT), ("U", AT), ("Z", AT)):
    x = T[AL.index(l)]; R = []
    for v in sp: n = int(len(x) / v); y = np.interp(np.arange(n) * v, np.arange(len(x)), x); R.append(np.mean([one(Q["average"][f][:, 1], y, at)[0] for f, at in places]))
    k = int(np.argmax(R)); print(f"   {l}: at speed 1 {R[int(np.argmin(abs(sp - 1)))]:.3f}, best {R[k]:.3f} at {sp[k]:.4f}")
def learn(c):
    K = 30; G = np.eye(2 * K + 1) * 0; b = np.zeros(2 * K + 1); x = bpt(T[AL.index("4")])
    for f in FOUR:
        y = bpt(Q[c][f][:, 1] - Q[c][f][:, 1].mean()); _, i = one(Q[c][f][:, 1], T[AL.index("4")], 0); A = np.lib.stride_tricks.sliding_window_view(np.pad(x, K), 2 * K + 1); t = y[i:i + len(x)]; s = 1 / (t @ t); G += A.T @ A * s; b += A.T @ t * s
    return np.linalg.solve(G + np.eye(2 * K + 1) * np.trace(G) / (2 * K + 1) * .01, b)
T0 = [x.copy() for x in T]; CL0 = dict(CL); H = learn("average"); fil = lambda x: np.convolve(np.pad(x, 0), H)[30:30 + len(x)]
T = [fil(bpt(x)) for x in T0]; T = [x / np.sqrt((x @ x) / (y @ y)) for x, y in zip(T, T0)]; FT = [bp(rfft(x, N)) for x in T]; FA = np.array(FT, "c8"); CF = {l: fil(bpt(x)) for l, x in CL0.items()}; CF = {l: x / np.sqrt((x @ x) / (CL0[l] @ CL0[l])) for l, x in CF.items()}
print("(b) with the filter learnt from the three 4s")
for f in FOUR:
    k4 = AL.index("4"); r = irfft(bp(rfft(Q["average"][f][:, 1], N)) * np.conj(FT[k4]), N); g = np.abs(r[int(5.85 * SR):int(6.15 * SR)]).max() / ((abs(FT[k4]) ** 2).sum() * 2 / N); rows = []
    for dt in (-20, -17, -14, -11, -8, 12, 15, 18, 21, 24):
        q0 = cut("average", f - 6 + dt)
        for l, x in CF.items(): q = q0.copy(); q[6 * SR:6 * SR + len(x), 1] += g * x; b, _ = score(chans(q), 0, 0); rows.append((l, *named(b), *named(b, AL.index(l))))
    ok = [r for r in rows if r[0] == r[1]]; th = np.percentile([r[6] - r[8] for r in ok], 95); n9 = [r[0] for r in rows if r[1] == "9"]; m9 = [r[2] - r[4] for r in ok if r[0] == "9"]; print(f"clock {f}: controls named rightly {len(ok)} of {len(rows)}, threshold {th:.3f}; named 9: {len(n9)}, truly 9: {n9.count('9')}; margins of planted 9s {min(m9):.3f} to {max(m9):.3f}")
    for n in (0, 1, 2, 3):
        at = 1.55 * n - .03 if n else 0; o = ""; nn = []
        for c in COP: b, _ = score(chans(Q[c][f]), at, 0); v = named(b); nn.append(v[0]); o += f" {c}: {v[0]} {v[1]:.3f} next {v[2]} {v[3]:.3f} |"
        print(f"  {f + at:8.2f} s{o} margin {v[1] - v[3]:.3f}: {'SETTLED' if len(set(nn)) == 1 and v[1] - v[3] > th else 'OPEN'}{' (the 4 it was learnt from, does not count)' if n == 0 else ''}", flush=True)
