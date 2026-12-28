"""The figures of the page RECOVER, tests A to G of CHECKS.txt. Needs numpy, scipy and ffmpeg.
Run: nice python3 -B analysis/recover-page/measure.py RECOVER.webm RECOVER.mp4 CRIMP.mp4 > analysis/recover-page/measure.txt"""
import sys, subprocess, itertools, resource, numpy as np
from scipy.stats import spearmanr
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2)
W, M, C = sys.argv[1:4]; ff = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i"]
def film(p, s): return np.frombuffer(subprocess.run(ff + [p, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, s, s, 3).astype(float)
def sound(p): return np.frombuffer(subprocess.run(ff + [p, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)
def types(p, st="v:0"): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", st, "-show_entries", "frame=pict_type", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.replace(",", "").split()
cc = lambda a, b: np.corrcoef(np.ravel(a), np.ravel(b))[0, 1]
X = {"copy here": film(W, 52), "archive's copy": film(M, 52)}; Y = {"copy here": sound(W), "archive's copy": sound(M)}
PART = [(17, 20), (20, 40), (40, 60), (60, 80), (80, 100), (100, 120), (120, 140), (140, 154), (154, 208)]; BARS = [p for p in PART if p not in ((120, 140), (154, 208))]; TW = [p for p in PART if p[1] - p[0] == 20]
diag = lambda m: np.array([np.diagonal(m, d).mean() for d in range(-45, 46)])
print("COPIES", {k: v.shape for k, v in X.items()}, "| mean difference %.2f, largest of a frame %.2f" % ((q := np.abs(X["copy here"] - X["archive's copy"]).mean((1, 2, 3))).mean(), q.max()))
for n, p in (("copy here", W), ("archive's copy", M)):
    x = X[n]; g = x.mean(3); rng = np.random.default_rng(1); print("\n=====", n.upper())
    raw = np.r_[0, np.abs(np.diff(x, axis=0)).mean((1, 2, 3))]; lt = g.mean((1, 2)); c = raw / np.r_[1, np.maximum(lt[1:], lt[:-1])]
    print("steps with no change at all", int((raw[1:] == 0).sum()), "| largest changes, 0 to 255 (frame, change):", [(int(i), round(raw[i], 1)) for i in np.argsort(-raw)[:12]])
    print("A. whole pictures stored at", [i for i, t in enumerate(types(p)) if t == "I"], "| after frame 154, largest change", round(raw[155:].max(), 2), "| frames 0-16", round(raw[1:17].max(), 2))
    idx = np.arange(18, 154); idx = idx[idx < 154]
    def best(v):
        return max((np.median(v[idx % N == r]), N, r) for N in range(5, 61) for r in range(N) if (idx % N == r).sum() >= 3)
    v = c[idx]; b = best(v); ch = np.array([best(rng.permutation(v))[0] for _ in range(2000)])
    print("   best distance (middle change, N, remainder)", tuple(np.round(b, 3)), "| N 20, remainder 0: %.3f, smallest of its steps %.3f, largest of all others %.3f" % (np.median(v[idx % 20 == 0]), v[idx % 20 == 0].min(), v[idx % 20 != 0].max()), "| random orders as high: %.2f%% of 2,000" % (100 * (ch >= b[0]).mean()))
    s = np.median(g[:17], 0).mean(1); print("B. still picture, rows:", s.round().astype(int).tolist()); res = []
    pos = np.arange(-45, 46) / np.sqrt(2)     # distance of each diagonal from the middle, pixels
    for a, e in BARS:
        pr = diag(np.median(g[a:e], 0)); bst = (-2,)
        for sg in (1, -1):
            for z in np.arange(.6, 1.601, .02):
                for sh in np.arange(-8, 8.01, .5):
                    y = (pos - sh) / z * sg + 25.5; ok = (y >= 0) & (y <= 51)
                    if ok.sum() > 40 and (k := cc(np.interp(y[ok], np.arange(52), s), pr[ok])) > bst[0]: bst = (k, round(z, 2), "top goes to upper right" if sg == -1 else "top goes to lower left", sh)
        res.append((a, bst)); y = 25.5 - pos; ok = (y >= 0) & (y <= 51); print("   part", a, "best likeness, size, direction, shift:", round(bst[0], 3), *bst[1:], "| plain turn of 45 degrees clockwise about the middle: %.3f" % cc(np.interp(y[ok], np.arange(52), s), pr[ok]))
    P = [(diag(np.median(g[a:e], 0)) > 128).astype(float) for a, e in BARS]
    for name, Q in (("all 7 parts", P), ("without 17-19", P[1:]), ("without 17-19 and the line", P[1:5] + P[6:])):
        tot = lambda R: sum(cc(u, w) for u, w in itertools.combinations(R, 2)); t0 = tot(Q)
        fl = [tot([Q[0]] + [q[::-1] if f else q for q, f in zip(Q[1:], F)]) for F in itertools.product((0, 1), repeat=len(Q) - 1)]
        mv = [tot([np.roll(q, rng.integers(-12, 13)) for q in Q]) for _ in range(2000)]
        print("C.", name, "in place %.2f | rank among the %d turnings: %d, highest %.2f | moved, as high: %.1f%%" % (t0, len(fl), 1 + sum(f > t0 + 1e-9 for f in fl), max(fl), 100 * np.mean(np.array(mv) >= t0)))
    print("   pairs in place:", {f"{BARS[i][0]}/{BARS[j][0]}": round(cc(P[i], P[j]), 2) for i, j in itertools.combinations(range(7), 2)})
    T = [(np.abs(g[a:e] - np.median(g[a:e], 0)) > 64).mean((1, 2)) if a != 120 else g[a:e].mean((1, 2)) for a, e in TW]
    m = lambda R: np.mean([spearmanr(u, w)[0] for u, w in itertools.combinations(R, 2)]); t0 = m(T); ch = [m([np.roll(t, rng.integers(20)) for t in T]) for _ in range(2000)]
    print("D. in step %.3f | turned round, as high: %.1f%% of 2,000, highest %.3f" % (t0, 100 * np.mean(np.array(ch) >= t0), max(ch)))
    for (a, e), t in zip(TW, T): print("   part", a, (100 * t).round(1).tolist())
    F = [c[a + 1:e] for a, e in TW]; I = np.concatenate([np.arange(a + 1, e) for a, e in TW])
    def fx(v): return max(((v[I % N == r].sum() / v.sum() * N * np.sqrt((I % N == r).sum() / len(I) * N) ** 0, N, r) for N in range(2, 10) for r in range(N)))
    v = np.concatenate(F); b = fx(v); ch = [fx(np.concatenate([rng.permutation(f) for f in F]))[0] for _ in range(2000)]
    print("F. largest share at one remainder, as a multiple of the even share: %.2f at N %d, remainder %d | random orders as high: %.1f%%" % (*b, 100 * np.mean(np.array(ch) >= b[0])))
    y = Y[n]; L, R = y.T; best_ = max((cc(L[2000:60000], L[2000 + k:60000 + k]), k) for k in range(76200, 76340)); k = best_[1]
    print("E. samples", len(y), "%.3f s | round of the left channel: %d samples = %.4f s, likeness %.4f |" % (len(y) / 44100, k, k / 44100, best_[0]), "rounds in the file %.2f" % (len(y) / k))
    for j in (1, 2, 3):
        N = min(k, len(y) - j * k) - 1500; d = L[1000:N] - L[1000 + j * k:N + j * k]; print("   round 0 less round %d: %.1f dB of the round" % (j, 20 * np.log10(d.std() / L[1000:N].std())))
    dl = np.abs(np.diff(L)); print("   largest jumps of the left channel, s:", sorted(round(i / 44100, 3) for i in [int(t) for t in np.argsort(-dl)[:400]] if dl[i] == dl[max(0, i - 2000):i + 2000].max())); 
    for a, e in ((0, 2.5), (2.5, 6.9)):
        z = np.abs(R[int(a * 44100):int(e * 44100)]); q = np.flatnonzero(z > .05 * z.max()); u, w = a + q[0] / 44100, a + q[-1] / 44100; mid = R[int((u + .05) * 44100):int((w - .05) * 44100)]
        sp = np.abs(np.fft.rfft((mid - mid.mean()) * np.hanning(len(mid)), 1 << 20)); f0 = sp.argmax() * 44100 / (1 << 20); r0 = round(u / (k / 44100)) * k / 44100
        print("   tone %.4f to %.4f s, lasts %.4f | %.2f Hz, average %.3f, swing %.3f | nearest start of a round %.4f, tone comes %.4f later | frames %.2f to %.2f | next strongest pitches" % (u, w, w - u, f0, mid.mean(), mid.std(), r0, u - r0, u * 30, w * 30), [(round(h * f0), round(20 * np.log10(sp[int(h * f0 / 44100 * (1 << 20)) - 60:int(h * f0 / 44100 * (1 << 20)) + 60].max() / sp.max()), 1)) for h in (2, 3, 4, 5)])
    print("   left-right likeness %.3f | right channel between the tones, largest %.5f" % (cc(L, R), np.abs(R[int(1 * 44100):int(5 * 44100)]).max()))
    print("G. rim against the pixels next to it, bars 20-119: left %.1f right %.1f top %.1f bottom %.1f | rim against the pixel one step up the slope: left-top %.1f" % (*[np.abs(u - w).mean() for u, w in ((g[20:120, :, 0], g[20:120, :, 1]), (g[20:120, :, 51], g[20:120, :, 50]), (g[20:120, 0], g[20:120, 1]), (g[20:120, 51], g[20:120, 50]))], np.abs(g[20:120, :-1, 0] - g[20:120, 1:, 1]).mean()))
cr = film(C, 50).mean(3); g = X["archive's copy"].mean(3)[:, 1:51, 1:51]
q = sorted(((cc(cr[:20], g[s:s + 20]), s) for s in range(0, 189)), reverse=True)[:3]; print("\nG. CRIMP", cr.shape, "first 20 frames in RECOVER, archive's copies:", [(round(a, 3), b) for a, b in q], "| first 19 at 120: %.3f" % cc(cr[:19], g[120:139]))
print("   light of each frame, thousands: CRIMP", (cr[:21].sum((1, 2)) / 1000).round(1).tolist(), "RECOVER", (g[120:140].sum((1, 2)) / 1000).round(1).tolist())
