"""Is RUN's sound the same recording as another sound of the third channel, in the same tuning, or in the same time? Marks and method: CHECKS.txt.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-page/walk/song.py > analysis/run-page/walk/song.txt      (project folder; numpy, scipy, ffmpeg)"""
import glob, subprocess, numpy as np
T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
one = lambda p: sorted(glob.glob(p))[0]
R = 16000
def snd(f, s, t):
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-t", str(t), "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float32)
FORM = sorted(glob.glob(T + "FORM series/*.mp4") + glob.glob(T + "FORM series/*.webm"))
third = {"PORT": (T + "♐PORT.mp4", 0, 715), "COEF": (T + "♐COEF.mp4", 0, 252), "DIFF": (T + "♐DIFF.webm", 0, 41), "GEN": (T + "♐GEN.mp4", 0, 600), "NEO": (T + "♐NEO.mp4", 0, 450)}
for i, f in enumerate(FORM[:3]): third[f"FORM {i}"] = (f, 0, 600)
S2 = "one-offs/second-channel/"
control = {"LOVE": (one(S2 + "LOVE*"), 0), "DELOCK": (one("one-offs/first-channel/*DELOCK*"), 0), "REDLOC": (one(S2 + "REDLOC*"), 0), "RETIO": (one(S2 + "RETIO*"), 0), "LIMIT": (one(S2 + "LIMIT*.webm"), 0), "MOTH": (one("archive-org/unfavorablesemicircle_201912/youtube2/♐MOTH 0-*"), 6900)}
RUN = snd(T + "♐RUN.mp4", 10, 135.4); N = T + "♐NODE.mp4"
# ---- pictures of sounds
OCT, LOW, HOP = 24, 60., .1; BINS = 7 * OCT; edges = LOW * 2 ** ((np.arange(BINS + 1) - .5) / OCT)
def picture(x, hop=HOP):
    h = int(round(R * hop)); W = 4096; x = np.pad(x, W // 2); w = np.hanning(W).astype(np.float32); f = np.fft.rfftfreq(2 * W, 1 / R); n = max(1, (len(x) - W) // h + 1); P = np.empty((n, BINS), np.float32); cum = np.searchsorted(f, edges)
    for k in range(n):
        s = np.abs(np.fft.rfft(x[k * h:k * h + W] * w, 2 * W)) ** 2; c = np.r_[0, np.cumsum(s)]; P[k] = (c[np.maximum(cum[1:], cum[:-1] + 1)] - c[cum[:-1]]) / np.maximum(cum[1:] - cum[:-1], 1)
    return 10 * np.log10(P + 1e-9)
def flat(P): P = P - P.mean(0); return P - P.mean(1, keepdims=True)
STEPS = np.arange(-96, 97)          # 48ths of an octave: u = 2 ** (s / 48)
def best(q, L, only=None):
    """q (sound) laid on L (flattened picture), at every speed; the highest correlation forwards and backwards: (score, speed, second)"""
    out = [(-1, 0, 0), (-1, 0, 0)]; n = len(L); per = []
    for s in (STEPS if only is None else only):
        u = 2 ** (s / 48); P = flat(picture(q, HOP * u))          # a column every 0.1 s of the piece as it would sound u times as fast
        sh = s / 2; a = np.arange(BINS) - sh; ok = (a >= 0) & (a <= BINS - 1); P = np.stack([np.interp(a[ok], np.arange(BINS), r) for r in P]); G = L[:, ok]; m = len(P)
        if m < 5 or m > n: continue
        P = P - P.mean(1, keepdims=True); G = G - G.mean(1, keepdims=True); M = 1 << int(np.ceil(np.log2(n + m))); FG = np.fft.rfft(G, M, axis=0); E = np.r_[0, np.cumsum((G ** 2).sum(1))]; E = E[m:] - E[:-m]
        for d, Q in enumerate((P, P[::-1])):
            r = np.fft.irfft((FG * np.conj(np.fft.rfft(Q, M, axis=0))).sum(1), M)[:n - m + 1] / np.sqrt(np.maximum(E * (Q ** 2).sum(), 1e-9)); r = np.where(E > .05 * np.median(E), r, 0); k = int(r.argmax())
            if r[k] > out[d][0]: out[d] = (round(float(r[k]), 3), round(float(u), 3), round(k * HOP, 1))
    return out
def loud(f, s):                     # from the first sound over -40 dB, 10 minutes at most
    x = snd(f, s, 1500); e = np.sqrt(np.convolve(x ** 2, np.ones(R // 10) / (R / 10), "same")[::R // 10]); k = int(np.argmax(e > .01)) * (R // 10); return x[k:k + 600 * R]
if __name__ == "__main__":
    LR = flat(picture(RUN)); print("A. THE SAME RECORDING AT ANOTHER SPEED: score forwards (score, speed, second), backwards")
    C = {k: loud(*v) for k, v in control.items()}; print("   controls, seconds:", {k: round(len(v) / R) for k, v in C.items()})
    nodes = {"melody": (8219.37, 11.26), "squeal": (483.81, 2.99), "high noise": (1407.77, .92), "crunching 1": (3528.9, 11), "crunching 2": (3540, 11), "crunching 3": (3551, 11)}
    print("\nA1. Pieces laid on RUN"); top = {}
    for n, (s, t) in nodes.items():
        t0 = 11.26 if t > 5 else t
        if t0 not in top:
            top[t0] = []
            for k, v in C.items():
                for j in (.25, .5, .75): i = int(j * (len(v) - t0 * R)); r = best(v[i:i + int(t0 * R)], LR); top[t0].append(max(r[0][0], r[1][0])); print(f"   control {t0} s, {k} at {j}: {r}", flush=True)
            print(f"   >> highest control for {t0} s: {max(top[t0])}, middle {np.median(top[t0])}")
        r = best(snd(N, s, t), LR); print(f"   NODE {n}: {r}  {'FOUND' if max(r[0][0], r[1][0]) >= max(top[t0]) + .1 else 'not found'}", flush=True)
    print("\n    planted: NODE's melody in RUN at 1:40 (second 90 of the piece)"); mel = snd(N, 8219.37, 11.26)
    for u in (.5, .83, 1.7, 3):
        y = np.interp(np.arange(0, len(mel) - 1, u), np.arange(len(mel)), mel).astype(np.float32); a = 90 * R; seg = RUN[a:a + len(y)]
        for dB in (0, -6, -12, -18):
            x = RUN.copy(); x[a:a + len(y)] += y * seg.std() / y.std() * 10 ** (dB / 20); s0 = int(round(48 * np.log2(u))); r = best(mel, flat(picture(x)))[0]; print(f"   speed {u}, {dB} dB: {r}  {'FOUND' if r[0] >= max(top[11.26]) + .1 and abs(np.log2(r[1] / u)) < .05 else 'missed'}", flush=True)
    print("\nA2. Four pieces of RUN, 15 s, laid on long sounds"); Q = [RUN[int((s - 10) * R):int((s + 5) * R)] for s in (50, 75, 100, 125)]; res = {}
    longs = {k: snd(*v) for k, v in third.items()}; longs["NODE crunching"] = snd(N, 3528.9, 33.3)
    for kind, D in (("control", C), ("third", longs)):
        for k, v in D.items(): L = flat(picture(v)); rs = [best(q, L) for q in Q]; res[kind, k] = max(max(a[0], b[0]) for a, b in rs); print(f"   {kind} {k}, {len(v) / R:.0f} s: highest {res[kind, k]} | {rs}", flush=True)
    m = max(v for (a, _), v in res.items() if a == "control"); print("   >> highest control", m, "| FOUND:", [k for (a, k), v in res.items() if a == "third" and v >= m + .1] or "none")
