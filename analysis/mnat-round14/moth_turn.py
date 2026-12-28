"""Test 3: one course of Audacity's Phaser for the whole second stretch of MOTH's sound. Run: python3 -B moth_turn.py [plant]"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, sys, numpy as np
from scipy.optimize import minimize
from scipy.signal import lfilter
SR = 44100; W = 4096; ST = 24
V = {"MOTH 0 WebM": "archive-org/unfavorablesemicircle_201912/youtube2/♐MOTH 0-ajEWrLnaQfQ.webm", "MOTH 55 WebM": "archive-org/unfavorablesemicircle_201912/youtube2/♐MOTH 55-*.webm"}
def load(f, t0, d):
    import glob; f = (glob.glob(f) or [f])[0]
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-t", str(d), "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(np.float32)
f = np.fft.rfftfreq(W, 1 / SR); STEP = 40                                 # one spectrum for 40 half steps: 1.86 s
def spec(y):
    n = len(y) // (W // 2) - 1; w = np.hanning(W).astype(np.float32); o = []
    for i in range(0, n - STEP, STEP): o.append((np.abs(np.fft.rfft(np.stack([y[(i + j) * W // 2:(i + j) * W // 2 + W] for j in range(STEP)]) * w)) ** 2).mean(0))
    S = 10 * np.log10(np.array(o) + 1e-12); k = np.ones(121) / 121; return S - np.array([np.convolve(np.pad(s, 60, "edge"), k, "valid") for s in S])
TA = np.tan((2 * np.arange(1, ST // 2 + 1) - 1) * np.pi / 2 / ST)
def notch(c): return np.arctan(np.outer(c, TA)) * SR / np.pi               # times x lines, Hz
def course(t, F, t0, D, shape=4.0):                                        # turn (lines lowest) at t0
    g = (1 - np.cos(2 * np.pi * F * (t - t0))) / 2; g = np.expm1(g * shape) / np.expm1(shape); G = 1 - g * D / 255; return (1 - G) / (1 + G)
def score(S, c, each=False):
    L = notch(c); M = np.sqrt(L[:, 1:] * L[:, :-1]); x = np.arange(len(S))[:, None]; out = np.full(len(S), np.nan)
    def at(P): j = P / (SR / W); a = np.minimum(j.astype(int), S.shape[1] - 2); r = j - a; return S[x, a] * (1 - r) + S[x, a + 1] * r
    okL = (L > 100) & (L < 12000); okM = (M > 100) & (M < 12000); a, b = np.where(okM, at(M), 0), np.where(okL, at(L), 0)
    gap = np.zeros(len(S)); gap[:] = L[:, 1] - L[:, 0]; good = (okL.sum(1) >= 4) & (gap > 5 * SR / W)
    s = np.where(good, a.sum(1) / np.maximum(okM.sum(1), 1) - b.sum(1) / np.maximum(okL.sum(1), 1), 0); return s if each else s.mean()
def fit(S, t, shape=4.0):
    best = (-9,)
    for F in np.geomspace(.0003, .003, 60):
        for t0 in np.arange(200, 501, 4.):
            for D in (20, 60, 120, 180, 220, 255):
                s = score(S, course(t, F, t0, D, shape))
                if s > best[0]: best = (s, F, t0, D)
    r = minimize(lambda p: -score(S, course(t, np.clip(np.exp(p[0]), .0003, .003), p[1], np.clip(p[2], 1, 255), shape)), [np.log(best[1]), best[2], best[3]], method="Nelder-Mead", options=dict(initial_simplex=[[np.log(best[1]) + a, best[2] + b, best[3] + c] for a, b, c in ((0, 0, 0), (.02, 0, 0), (0, 2, 0), (0, 0, -8))], xatol=1e-4, fatol=1e-5, maxiter=600))
    return -r.fun, float(np.clip(np.exp(r.x[0]), .0003, .003)), r.x[1], float(np.clip(r.x[2], 1, 255))
def free(S, S2):                                                           # the best setting for every moment, chosen in S, scored in S2
    g = np.exp(np.linspace(np.log(.0003), np.log(1), 700)); a = np.stack([score(S, np.full(len(S), c), True) for c in g]); j = a.argmax(0); b = np.stack([score(S2, np.full(len(S), c), True) for c in g]); return a.max(0).mean(), b[j, np.arange(len(S))].mean()
def report(n, x, offset):
    S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - offset
    a, b = free(S[0], S[1]); print(f"{n}: {len(t)} moments; free setting for each moment: left {a:.2f} dB, the same in the right channel {b:.2f}")
    for sh in ((4., .01, 2., 8.) if n.startswith("MOTH 0") else (4.,)):
        s, F, t0, D = fit(S[0], t, sh); ph = (180 - 360 * F * t0) % 360
        print(f"   shape {sh}: left {s:.2f} dB at F {F:.6f}, turn {t0:.2f} s, depth {D:.0f} (start phase {ph:.1f} degrees); right, same course {score(S[1], course(t, F, t0, D, sh)):.2f}, opposite course {score(S[1], course(t, F, t0 + .5 / F, D, sh)):.2f}")
        if sh == 4:
            print(f"      F fixed at 0.001: turn and depth fitted:", end=" ")
            r = max((score(S[0], course(t, .001, q, d)), q, d) for q in np.arange(200, 501, .5) for d in (60, 120, 180, 200, 220, 240, 255)); print(f"left {r[0]:.2f} dB, turn {r[1]:.1f} s, depth {r[2]}, start phase {(180 - .36 * r[1]) % 360:.1f}")
            s2, F2, t2, D2 = fit(S[1], t, sh); print(f"      fitted on the right channel alone: {s2:.2f} dB at F {F2:.6f}, turn {t2:.2f} s, depth {D2:.0f}")
if __name__ == "__main__":
    if sys.argv[1:] == ["plant"]:
        rng = np.random.default_rng(3); n = SR * 678; F, t0, D = .0014, 300., 200; B = 441; y = np.zeros((n, 2), np.float32)
        for ch in (0, 1):
            x = rng.standard_normal(n); c = course((np.arange(0, n, B) + B / 2) / SR, F, t0, D); G = (1 - c) / (1 + c); Z = [np.zeros(1) for _ in range(ST)]; o = np.zeros(n)
            for i, g in enumerate(G):
                m = x[i * B:(i + 1) * B]; d = m
                for k in range(ST): m, Z[k] = lfilter([-g, 1], [1, -g], m, zi=Z[k])
                o[i * B:(i + 1) * B] = (m + d) / 2
            y[:, ch] = np.clip(o * 6, -1, 1)
        p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", "-f", "webm", "-"], input=y.tobytes(), capture_output=True).stdout
        q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-f", "f32le", "-ar", str(SR), "-"], input=p, capture_output=True).stdout; print("planted: F 0.001400, turn 300 s, depth 200"); report("plant", np.frombuffer(q, "<f4").reshape(-1, 2), 0)
    else:
        T0 = 6900.0
        for n, v in V.items(): report(n, load(v, T0, 679), .4928)
