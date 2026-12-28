"""Notes of a sound, a line fitted on its first 100 s in a record, and the judgment of the rest. See CHECKS.txt."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, numpy as np
from scipy.ndimage import uniform_filter1d, maximum_filter1d
SR = 22050; LO = 330.; NB = 72; PIECE = 10.; TRAIN = 100.; WIN = 4096 / SR
KIND = {"D": (np.arange(.90, 1.1001, .01), np.arange(-8, 1.01, .25)), "R": (np.arange(1.35, 1.7001, .01), np.arange(-16, -8.99, .25))}   # length of the video for one second of the record; pitch

def load(f):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4")
    return x.reshape(-1, int(q)).mean(1)

def spec(x, hop, s):                       # running sums of the power over frequency, one row every hop * s seconds; row i is centred on i * hop * s
    w = int(round(WIN * SR * s)); n = 1 << int(np.ceil(np.log2(w))); h = np.hanning(w).astype(np.float32); y = np.pad(x, (w // 2, w)); at = np.arange(0, len(x) / SR, hop * s); o = np.empty((len(at), n // 2 + 2), np.float32)
    for k in range(0, len(at), 256):
        i = (at[k:k + 256] * SR).astype(int); P = np.abs(np.fft.rfft(y[i[:, None] + np.arange(w)] * h, n, axis=1)) ** 2; o[k:k + 256] = np.concatenate([np.zeros((len(i), 1)), np.cumsum(P, 1)], 1)
    return o, SR / n

def notes(C, df, hop, p):
    e = LO * 2 ** (p / 12) * 2 ** ((np.arange(NB + 1) - .5) / 24); i = e / df + .5; a = i.astype(int); w = (i - a).astype(np.float32); c = C[:, a] * (1 - w) + C[:, a + 1] * w; o = np.log(np.maximum(np.diff(c, axis=1), 0) + 1e-6)
    return (o - uniform_filter1d(o, int(4 / hop) | 1, axis=0)).astype(np.float32)

class Record:
    def __init__(s, x):
        s.x = x; s.len = len(x) / SR; s.f = {}
        for hop in (.04, .01):
            C, df = spec(x, hop, 1.); B = notes(C, df, hop, 0.); B -= B.mean(1, keepdims=True); L = int(round(PIECE / hop)); n = 1
            while n < len(B) + L: n *= 2
            for m in (int(n * .5625), int(n * .625), int(n * .75)):
                if m >= len(B) + L: n = m; break
            E = np.append(0, np.cumsum((B ** 2).sum(1), dtype=float)); s.f[hop] = (np.fft.rfft(B, n, axis=0).astype(np.complex64), n, L, len(B), E[L:] - E[:-L])
    def match(s, A, hop):                  # likeness of one piece of notes at every place of the record
        F, n, L, N, e = s.f[hop]; a = A - A.mean(1, keepdims=True); c = np.fft.irfft((F * np.conj(np.fft.rfft(a, n, axis=0))).sum(1), n)[:N - L + 1]
        return c / np.sqrt(np.maximum(e, 1e-9) * (a ** 2).sum())

def fit(x, rec, kind):
    S, P = KIND[kind]; y = x[:int(TRAIN * SR)]; hop = .04; L = int(round(PIECE / hop)); best = (-9,)
    for s in S:
        C, df = spec(y, hop, s); k = [j * L for j in range(int(TRAIN / s / PIECE))]
        for p in P:
            N = notes(C, df, hop, p); T = 0; n = 0
            for j in k: m = maximum_filter1d(rec.match(N[j:j + L], hop), 15); m = np.pad(m, (len(C), len(C)), constant_values=0); T = T + m[j:len(m) - len(C) + j]     # +-0.28 s of play, for the coarse tempo
            i = int(np.argmax(T)); v = T[i] / len(k)
            if v > best[0]: best = (float(v), float(s), float(p), (i - len(C)) * hop)     # record time = video time / s + c
    v, s, p, c = best; hop = .01; L = int(round(PIECE / hop))
    for reach in (.45, .25, .12):
        C, df = spec(y, hop, s); Q = np.arange(p - .3, p + .31, .1 if reach > .2 else .05); G = []
        for q in Q:
            N = notes(C, df, hop, q); R = []
            for j in range(0, len(N) - L + 1, L // 2):
                m = rec.match(N[j:j + L], hop); z = int(round(j + c / hop)); r = int(reach / hop); lo = max(z - r, 0); u = m[lo:z + r + 1]
                if len(u): i = int(u.argmax()); R.append((j * hop + PIECE / 2, (lo + i) * hop - j * hop - c, u[i]))
            G.append((np.mean([g[2] for g in R]) if R else -9, q, R))
        g = max(G, key=lambda g: g[0]); p = float(g[1]); R = np.array(g[2])
        if len(R) < 4: break
        t, d = R[:, 0], R[:, 1]; I = np.triu_indices(len(t), 1); b = np.median((d[I[1]] - d[I[0]]) / (t[I[1]] - t[I[0]])); a = np.median(d - b * t); s, c = s / (1 + b), c + a       # record time = video time (1 + b) / s + c + a
    return dict(s=float(s), p=p, c=float(c), coarse=v)

def onsets(x, s, hop=.005):
    w = int(.03 * s * SR); y = np.pad(x, (w, w)); at = (np.arange(0, len(x) / SR, hop * s) * SR).astype(int); h = np.hanning(2 * w); f = np.fft.rfftfreq(2 * w, 1 / SR); b = np.searchsorted(f, 200 * 2 ** (np.arange(13) / 3.)); o = np.empty((len(at), 12))
    for k in range(0, len(at), 512): P = np.abs(np.fft.rfft(y[at[k:k + 512, None] + np.arange(2 * w)] * h, axis=1)); c = np.concatenate([np.zeros((len(P), 1)), np.cumsum(P, 1)], 1); o[k:k + 512] = np.log(c[:, np.maximum(b[1:], b[:-1] + 1)] - c[:, b[:-1]] + 1e-4)
    d = np.maximum(o[6:] - o[:-6], 0).sum(1); d = np.pad(d, 3); pk = np.flatnonzero((d == maximum_filter1d(d, 21)) & (d > uniform_filter1d(d, 201) * 1.5)); return pk * hop, d[pk]

def judge(x, rec, F, start=TRAIN, detail=False):
    s, p, c = F["s"], F["p"], F["c"]; hop = .01; L = int(round(PIECE / hop)); C, df = spec(x, hop, s); N = notes(C, df, hop, p); D = np.arange(-2000, 2001); T = np.zeros(len(D)); K = np.zeros(len(D)); R = []
    for j in range(int(np.ceil(start / s / hop)), len(N) - L + 1, int(5 / hop)):
        m = rec.match(N[j:j + L], hop); z = int(round(j + c / hop))
        if z < 0 or z >= len(m): R.append((j * hop * s, np.nan, np.nan, float(m.max()), (int(m.argmax()) - z) * hop)); continue
        q = z + D; ok = (q >= 0) & (q < len(m)); T[ok] += m[q[ok]]; K[ok] += 1; lo = max(z - 50, 0); u = m[lo:z + 51]; i = int(u.argmax()); R.append((j * hop * s, (lo + i - z) * hop, float(u[i]), float(m.max()), (int(m.argmax()) - z) * hop))
    R = np.array(R); M = np.where(K > len(R) / 2, T / np.maximum(K, 1), -1); far = np.abs(D) >= 50; hit = np.abs(R[:, 4]) <= .151; g = np.isfinite(R[:, 1]); sc = 9.
    if g.sum() >= 5: t, d = R[g, 0], R[g, 1]; I = np.triu_indices(len(t), 1); b = np.median((d[I[1]] - d[I[0]]) / (t[I[1]] - t[I[0]])); e = d - b * t; sc = 1.4826 * np.median(np.abs(e - np.median(e)))
    tr, sr = onsets(rec.x, 1.); tx, sx = onsets(x, s); lo, hi = start / s, len(x) / SR / s; k = (tr - c > lo + 1) & (tr - c < hi - 1); tr = tr[k]; tr = tr[sr[k] >= np.median(sr[k])] if k.any() else tr; bd = np.nanmedian(R[:, 1]) if g.any() else 0.
    near = lambda d: float(np.median(np.abs(tx[np.clip(np.searchsorted(tx, tr - c - d), 1, len(tx) - 1)[:, None] + [-1, 0]] - (tr - c - d)[:, None]).min(1))) if len(tr) > 5 else 9.
    o = dict(hits=float(hit.mean()), n=len(R), scatter=float(sc), like=float(M[np.abs(D) <= 15].max()), margin=float(M[np.abs(D) <= 15].max() - M[far].max()), onset=near(bd), onset0=float(np.median([near(bd + v) for v in np.arange(-3, 3.01, .37) if abs(v) > .2])))
    if detail: o["pieces"] = R.tolist()
    return o
