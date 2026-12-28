"""Has the handshake been stretched, turned round or slid in pitch? Compares pictures of sound, not waves, so length and pitch may change separately. From the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/handshake-page/shape.py > analysis/handshake-page/shape.txt
Picture: loudness in dB every 10 ms, 60 to 1,400 Hz in steps of a third of a semitone, floor 35 dB under the top, mean taken out. Score: correlation, 1 = the same picture.
Tried: length 0.4 to 3 times, pitch 0.5 to 1.5 times, forwards and backwards, and (slide) pitch and rate that change evenly from start to end. LUCK: the same search over other stretches of the project's sounds."""
import sys, glob, numpy as np
sys.path.insert(0, "analysis/signals"); from spec import load
R = 8000; O = "one-offs/second-channel/"; A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; g = lambda p: sorted(glob.glob(p))[0]
F = 60 * 2 ** (np.arange(0, 12 * np.log2(1400 / 60), 1 / 3) / 12)
def pic(x, F=F):
    w = 512; x = np.r_[np.zeros(w // 2), x, np.zeros(w // 2)]; P = np.array([np.abs(np.fft.rfft(x[i:i + w] * np.hanning(w), 8192)) for i in range(0, len(x) - w, 80)]).T; f = np.arange(P.shape[0]) * R / 8192
    d = 20 * np.log10(np.array([np.interp(F, f, c) for c in P.T]).T + 1e-7); return np.maximum(d, d.max() - 35)
z = load(g(O + "ZUFCHO*"), 2.81, .98, R)[:, 1].astype(float); H = pic(z); T0 = H.shape[1]
def warp(n, p0, p1, b, back):   # n columns; pitch factor p0 to p1; b bends time: 0 even, >0 faster at first
    u = np.linspace(0, 1, n); v = (u + b * u * (1 - u)) * (T0 - 1); v = (T0 - 1 - v) if back else v; i = np.clip(np.round(v).astype(int), 0, T0 - 1); s = -np.log2(np.linspace(p0, p1, n)) * 36; k = np.arange(len(F))[:, None] + s[None]; j = np.round(k).astype(int); ok = (j >= 0) & (j < len(F)); return np.where(ok, H[np.clip(j, 0, len(F) - 1), i[None]], H.min())
def sc(t, y):   # best place of picture t in y
    n = t.shape[1]
    if n > y.shape[1]: return (0, 0)
    a = t - t.mean(); a /= np.sqrt((a * a).sum()); best = (-1, 0)
    for i in range(0, y.shape[1] - n + 1, 2):
        b = y[:, i:i + n]; b = b - b.mean(); best = max(best, (float((a * b).sum() / np.sqrt((b * b).sum() + 1e-9)), i))
    return best
def plain(y): return max((sc(warp(int(T0 * l), p, p, 0, bk), y) + (l, p, bk) for l in np.arange(.4, 3.01, .1) for p in np.arange(.5, 1.51, .05) for bk in (False, True)), key=lambda r: r[0])
def slide(y): return max((sc(warp(int(T0 * l), p, p * q, b, bk), y) + (l, p, p * q, b, bk) for l in np.arange(.4, 1.01, .05) for p in np.arange(.8, 1.21, .05) for q in np.arange(.5, 1.51, .1) for b in (-.4, -.2, 0, .2, .4) for bk in (False, True)), key=lambda r: r[0])
fm = lambda r: f"{r[0]:.2f} at {r[1] / 100:.2f} s, length x{r[2]:.2f}, pitch " + (f"x{r[3]:.2f}, " if len(r) == 5 else f"x{r[3]:.2f} to x{r[4]:.2f}, bend {r[5]}, ") + ("backwards" if r[-1] else "forwards")
if __name__ == "__main__":
    up, d = load(g(O + "*UPRIGHT*"), 9, 4, R)[:, 0], load(g(A + "Twitter/*DDR*"), 0, 20, R)[:, 0]
    print("check, LONE's start          ", fm(plain(pic(load(g(O + "LONE*"), 0, 1.6, R)[:, 0])))); print("UPRIGHT from 9 s, plain      ", fm(plain(pic(up)))); print("DDR DONE from 13.36 s, plain ", fm(plain(pic(d[int(13.36 * R):])))); print("DDR DONE from 13.36 s, slide ", fm(slide(pic(d[int(13.36 * R):]))), flush=True)
    rng = np.random.default_rng(5); L = [l.rstrip("\n").split("\t") for l in open("analysis/sound-files/items.tsv")]; L = [x for x in L if float(x[3]) > 10 and "/one-offs/" in "/" + x[6] and not any(k in x[5] for k in "ZUFCHO LONE FOLD RAPID HARVEST DUAL RUN DDR rBz UPRIGHT MOTH 574016".split())]; r1 = []; r2 = []
    while len(r1) < 30:
        x = L[rng.integers(len(L))]; t = rng.uniform(0, min(float(x[3]), 3000) - 5); y = load(x[6], t, 3.1, R)[:, 0]
        if len(y) < 3 * R or y.std() < .003: continue
        r1.append(plain(pic(y))[0]); r2.append(slide(pic(y[:int(.65 * R)]))[0])
    print("luck, 30 other places: plain, 3 s searched: middle %.2f, highest %.2f; slide, 0.65 s: middle %.2f, highest %.2f" % (np.median(r1), max(r1), np.median(r2), max(r2)))
