"""voice_clean.py WORK READING.npy SEGMENTS.json CLIPS.pkl OLDWORK : CHECKS.txt 05:01, part 1 again at 1:42 without the library. Scoring as in analysis/voice-hunt/slots49999.py. CLIPS.pkl: the known clips of other videos (made by analysis/transcription)."""
import sys, json, pickle, numpy as np
from scipy.signal import resample_poly
from scipy.fft import rfft, irfft
S = sys.argv[1] + "/"; AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; SR = 4000; N = 1 << 17; t = np.load(sys.argv[2]).astype(float); fr = np.fft.rfftfreq(N, 1 / SR); OUT = (fr < 90) | (fr > 1700)
def rs(x): m = len(x) // 4 * 4; F = np.fft.rfft(x[:m]); return np.fft.irfft(F[:m // 8 + 1], m // 4) / 4
def bp(F): F = F.copy(); F[..., OUT] = 0; return F
seg = json.load(open(sys.argv[3])); T = [rs(t[int((s["start"] - .03) * 16000):int((s["start"] + max(s["length"], .3) + .05) * 16000)]) for s in seg]; FT = [bp(rfft(x, N)) for x in T]; FA = np.array(FT, "c8"); LT = np.array([len(x) for x in T])
COP = {"WebM": np.load(S + "w.npy", mmap_mode="r"), "MP4": np.load(S + "m2.npy", mmap_mode="r"), "average": np.load(S + "v.npy", mmap_mode="r")}
FOUR = (103.77,)
for k_, d_ in (("WebM", sys.argv[5]), ("MP4", S + "m"), ("average", S + "v")): r_ = np.load(d_ + "/clean_forw.npy"); COP[k_] = np.stack([np.array(COP[k_][:len(r_), 0]), r_], 1)
FOUR = (103.77,); PL = [("-2", -3.4), ("0", -1.86), ("4", 0)] + [("9" if k < 4 else "+%d" % k, 1.55 * k - .03) for k in range(1, 7)]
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
for four in FOUR:
    st = four - 6; res = {}
    for cn in COP:
        q = cut(cn, st); ch = chans(q)
        for nm, at in PL:
            for wh in (0, 1): res[cn, at, wh] = score(ch, at, wh)
    ctl = {}; good = {}
    for wh, at, l, side in ((0, 0, "4", 1), (1, -1.86, "0", 0)):
        q = cut("average", st); k = AL.index(l); r = irfft(bp(rfft(q[:, side], N)) * np.conj(FT[k]), N); lo = int((6 + at - .15) * SR); i = lo + np.abs(r[lo:lo + int(.3 * SR)]).argmax(); g = r[i] / ((abs(FT[k]) ** 2).sum() * 2 / N); print(f"clock {four}: level of the {l}: {g:.4f} of the reading")
        for cn in COP:
            rows = []
            for dt in (-20, -17, -14, -11, -8, 12, 15, 18, 21, 24):
                q0 = cut(cn, st + dt)
                for l2, x in CL.items():
                    q = q0.copy(); q[6 * SR:6 * SR + len(x), side] += g * x; b, _ = score(chans(q) if 1 else 0, 0, wh); rows.append((l2, *named(b), *named(b, AL.index(l2))))
            ctl[cn, wh] = rows; ok = [r for r in rows if r[1] == r[0]]; mg = [r[6] - r[8] for r in ok]; th = np.percentile(mg, 95) if mg else np.nan; good[cn, wh] = th
            n9 = [r[0] for r in rows if r[1] == "9"]; zu = [r[1] for r in rows if r[0] in "ZU"]; own = [r[2] - r[4] for r in ok]
            print(f"   controls {cn}, {'whitened' if wh else 'raw'}: named rightly {len(ok)} of {len(rows)}; their own margins, middle {np.median(own):.3f}; runners-up lead the rest by, middle {np.median(mg):.3f}, 95 % {th:.3f}; named 9: {len(n9)}, of these truly 9: {n9.count('9')}, others {sorted(set(n9) - {'9'})}; planted Z or U named 9: {zu.count('9')} of {len(zu)}", flush=True)
    for nm, at in PL:
        wh = 1 if nm == "0" else 0; line = f"{four + at:8.2f} s expected {nm:>2} |"; nms = []
        for cn in COP:
            b, sd = res[cn, at, wh]; l, s, l2, s2 = named(b); nms.append(l if s > (.33 if wh else .6) else "nothing"); b2, _ = res[cn, at, 1 - wh]; m, u, m2, u2 = named(b2); line += f" {cn}: {l} {s:.3f} next {l2} {s2:.3f} (other score {m} {u:.2f}, {m2} {u2:.2f}) |"; 
            if cn == "average": mar = s - s2
        thr = good["average", wh]; st_ = "nothing" if nms[2] == "nothing" else ("SETTLED " + nms[2] if nms[0] == nms[1] == nms[2] and mar > thr else "OPEN"); print(line, f"margin {mar:.3f}, threshold {thr:.3f}: {st_}", flush=True)
