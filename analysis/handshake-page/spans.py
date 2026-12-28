"""Which part of the handshake does each copy hold, and how well does it match? From the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/handshake-page/spans.py > analysis/handshake-page/spans.txt
Template: ZUFCHO's right side, 2.81 to 3.79 s, 60-3,500 Hz. Lined up to 1/44,100 s, then compared every 5 ms in windows of 40 ms, with no freedom to shift. A copy's part is the longest run of windows over 0.5 (gaps up to 60 ms allowed), less half a window at a cut, where a window straddles the edge.
match: that part as one piece, 1 = identical. LUCK: the best match of the same piece of template anywhere in the first 20 s of each of 60 other videos and clips (0.3 hours). FOLD's end is searched in its last 0.08 s only, because louder noise covers the part before. spans.npz keeps the windows for the picture."""
import sys, glob, numpy as np
sys.path.insert(0, "analysis/signals"); from spec import load
from scipy.signal import butter, sosfiltfilt
R = 44100; A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; g = lambda p: sorted(glob.glob(p))[0]
bp = lambda x: sosfiltfilt(butter(4, [60, 3500], "band", fs=R, output="sos"), x)
RAW = load(g(O + "ZUFCHO*"), 2.71, 1.2)[:, 1].astype(float); Z = bp(RAW)[int(.1 * R):int(1.08 * R)]; w = int(.04 * R); step = 221
C = [("ZUFCHO", g(O + "ZUFCHO*"), 1, 2.5, 1.5, 1), ("CAB 267", g(A + "Twitter/CAB series/*CAB 267 -*"), 0, 2.2, 1.5, 1), ("MUL 32", g(A + "Twitter/MUL series/*MUL 32 -*"), 0, 2.2, 1.5, 1), ("LONE, start", g(O + "LONE*"), 0, 0, 1.5, 1), ("LONE, end", g(O + "LONE*"), 0, 73.7, 1.5, 1), ("574016, start", g(A + "Twitter/♐574016*"), 0, 0, 1.5, 1),
     ("DEPTH, sound 36, start", "analysis/depth/sounds/036.flac", 0, 0, 1.5, 1), ("DEPTH, sound 37, end", "analysis/depth/sounds/037.flac", 0, 1.3, 1.5, 1), ("HARVEST, start", g(O + "*HARVEST*"), 0, 0, 1.5, 1), ("HARVEST 0:57:04", g(O + "*HARVEST*"), 0, 3423.8, 1.6, 1), ("HARVEST 2:12:37", g(O + "*HARVEST*"), 0, 7956.8, 1.6, 1), ("HARVEST 2:55:43", g(O + "*HARVEST*"), 0, 10542.2, 1.6, 1), ("HARVEST 6:44:32", g(O + "*HARVEST*"), 0, 24272.1, 1.6, 1),
     ("RAPID, start", g(O + "*RAPID*"), 0, 0, 1.5, 1), ("RAPID 0:51", g(O + "*RAPID*"), 0, 50.4, 1.6, 1), ("FOLD, start", g(O + "*FOLD*"), 0, 0, 1.5, 1), ("FOLD, end", g(O + "*FOLD*"), 0, 36.76, .08, 1), ("MOTH 0, start", g(Y + "*MOTH 0-*"), 1, 0, 1.2, .919), ("MOTH 10, start", g(Y + "*MOTH 10-*"), 1, 0, 1.2, .919),
     ("DUAL 0, start", g(Y + "*DUAL 0*"), 0, 0, 1.5, 1), ("DUAL 0, end", g(Y + "*DUAL 0*"), 0, 3959.4, 1.6, 1), ("DUAL 9, start", g(Y + "*DUAL 9*mp4"), 0, 0, 1.5, 1), ("DUAL 9, end", g(Y + "*DUAL 9*mp4"), 0, 3959.4, 1.6, 1), ("DDR DONE, start", g(A + "Twitter/*DDR*"), 0, 0, 1.5, 1), ("RUN, start", g(A + "Third YouTube/*RUN*"), 0, 0, 1.5, 1),
     ("UPRIGHT, end", g(O + "*UPRIGHT*"), 0, 9, 9, 1), ("DDR DONE, end", g(A + "Twitter/*DDR*"), 0, 13, 9, 1)]
def corr(x, p):
    N = 1 << int(np.ceil(np.log2(len(x) + len(p)))); q = np.fft.irfft(np.fft.rfft(x, N) * np.conj(np.fft.rfft(p, N)), N)[:len(x) - len(p) + 1]; c = np.r_[0, np.cumsum(x * x)]; e = c[len(p):] - c[:-len(p)]; return q / np.sqrt((e + e.max() * 1e-3) * (p @ p))
def line(y, z):   # lag with the best sum over 0.1 s pieces, each allowed to be missing
    P = int(.1 * R); pad = len(z); x = np.r_[np.zeros(pad), y, np.zeros(pad)]; S = np.zeros(len(y) + pad)
    for k in range(0, len(z) - P + 1, P): q = corr(x, z[k:k + P])[k:k + len(S)]; S[:len(q)] += np.sign(q) * q * q
    i = int(np.abs(S).argmax()); return i - pad, 1 if S[i] > 0 else -1
if __name__ == "__main__":
    L = [l.rstrip("\n").split("\t") for l in open("analysis/sound-files/items.tsv")]; L = [x for x in L if float(x[3]) > 3 and not any(k in x[5] for k in "ZUFCHO LONE FOLD RAPID HARVEST DUAL RUN DDR rBz UPRIGHT MOTH 574016 1002".split())]; rng = np.random.default_rng(3); U = []
    for i in rng.permutation(len(L)):
        u = load(L[i][6], 0, 20)[:, 0].astype(float) if not L[i][6].endswith(".s16") else np.zeros(0)
        if len(u) > 2 * R and u.std() > .003: U.append(bp(u))
        if len(U) == 60: break
    print("luck from", len(U), "sounds,", round(sum(map(len, U)) / R / 3600, 2), "hours"); K = {}
    for n, f, c, t, d, s in C:
        y = bp(np.r_[np.zeros(4410), load(f, t, d)[:, c].astype(float)]); t -= .1; z = Z if s == 1 else np.interp(np.arange(0, len(Z), s), np.arange(len(Z)), Z); lag, sg = line(y, z)
        if n == "FOLD, end": e = np.nonzero(np.abs(y) > .05)[0][-1]; q = corr(z, y[e - int(.075 * R):e]); lag = e - int(.075 * R) - int(np.abs(q).argmax()); sg = np.sign(q[np.abs(q).argmax()])
        T = []
        for k in range(0, len(z) - w, step):
            j = lag + k; T.append(float(sg * z[k:k + w] @ y[j:j + w] / np.sqrt((z[k:k + w] @ z[k:k + w]) * (y[j:j + w] @ y[j:j + w]) + 1e-6)) if j >= 0 and j + w <= len(y) else np.nan)
        T = np.array(T); ok = np.nan_to_num(T) > .5; best = (0, 0, 0); a = None; miss = 0
        for i, o in enumerate(np.r_[ok, [False] * 13]):
            if o: a = i if a is None else a; last = i; miss = 0
            elif a is not None:
                miss += 1
                if miss > 12: best = max(best, (last - a + 1, a, last)); a = None
        _, a, b = best; cut = 0 if n == "FOLD, end" else w // 2; p0, p1 = a * step + (cut if a > 5 else 0), min(b * step + w, len(z)); p1 -= cut if p1 < len(z) - w else 0; p = z[p0:p1]; q = y[max(0, lag + p0):lag + p1]; p = p[-len(q):]; m = abs(p @ q) / np.sqrt((p @ p) * (q @ q)); lk = max(float(np.abs(corr(u, p)).max()) for u in U); K[n] = T
        print(f"{n:24s} handshake {p0 / R * s:.2f} to {p1 / R * s:.2f} s of 0.98   in the video from {t + (lag + p0) / R:.2f} s   match {m:.2f}   luck {lk:.2f}" + ("   upside down" if sg < 0 else "") + (f"   speed {s}" if s != 1 else ""), flush=True)
    np.savez_compressed("analysis/handshake-page/spans.npz", names=list(K), step=step / R, win=w / R, **{f"a{i}": v for i, v in enumerate(K.values())})
