"""Test 3b: the form of the slow wave measured. Run: python3 -B moth_turn2.py [plant]"""
import sys, subprocess, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
def fit4(S, t):
    best = []
    for sh in (.01, 1, 2, 3, 4, 6):
        for F in np.geomspace(.0005, .003, 28):
            for t0 in np.arange(200, 501, 8.):
                for D in (40, 70, 100, 140, 190, 240): best.append((score(S, course(t, F, t0, D, sh)), F, t0, D, sh))
    best.sort(reverse=True); use = []
    for b in best:
        if all(b[4] != u[4] or abs(b[2] - u[2]) > 20 or abs(np.log(b[1] / u[1])) > .15 for u in use): use.append(b)
        if len(use) == 5: break
    q = lambda p: (np.clip(np.exp(p[0]), .0003, .003), p[1], np.clip(p[2], 1, 255), np.clip(p[3], .01, 8)); R = []
    for _, F, t0, D, sh in use:
        x = np.array([np.log(F), t0, D, sh])
        for _ in range(2): r = minimize(lambda p: -score(S, course(t, *q(p))), x, method="Nelder-Mead", options=dict(initial_simplex=[x] + [x + d for d in np.diag([.04, 4, 12 if x[2] < 200 else -12, .6])], maxiter=900, xatol=1e-4, fatol=1e-6)); x = r.x
        R.append((-r.fun,) + tuple(map(float, q(x))))
    return max(R)
def report2(n, x, offset):
    S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - offset; a, b = free(S[0], S[1]); print(f"{n}: free settings: left {a:.2f} dB, the same in the right {b:.2f}")
    for c in (0, 1):
        s, F, t0, D, sh = fit4(S[c], t); o = score(S[1 - c], course(t, F, t0, D, sh)); print(f"   fitted on the {'left' if c == 0 else 'right'}: {s:.2f} dB, other channel {o:.2f} ({o / b:.0%} of free); F {F:.6f} (period {1/F:.1f} s), turn {t0:.2f} s, depth {D:.1f}, exponent {sh:.2f}; F x turn {F * t0:.4f}, start phase {(180 - 360 * F * t0) % 360:.1f} degrees; opposite course {score(S[1 - c], course(t, F, t0 + .5 / F, D, sh)):.2f}", flush=True)
        if c == 0: print("   first line in Hz every 50 s:", (notch(course(np.arange(0, 678, 50.), F, t0, D, sh))[:, 0]).round(1).tolist())
if __name__ == "__main__":
    if sys.argv[1:] == ["plant"]:
        rng = np.random.default_rng(4); n = SR * 678; B = 441; y = np.zeros((n, 2), np.float32); c = course((np.arange(0, n, B) + B / 2) / SR, .0011, 400., 150, 1.5); G = (1 - c) / (1 + c)
        for ch in (0, 1):
            x = rng.standard_normal(n); Z = [np.zeros(1) for _ in range(ST)]; o = np.zeros(n)
            for i, g in enumerate(G):
                m = x[i * B:(i + 1) * B]; d = m
                for k in range(ST): m, Z[k] = lfilter([-g, 1], [1, -g], m, zi=Z[k])
                o[i * B:(i + 1) * B] = (m + d) / 2
            y[:, ch] = np.clip(o * 6, -1, 1)
        p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", "-f", "webm", "-"], input=y.tobytes(), capture_output=True).stdout
        q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-f", "f32le", "-ar", str(SR), "-"], input=p, capture_output=True).stdout; print("planted: F 0.0011, turn 400 s, depth 150, exponent 1.5"); report2("plant", np.frombuffer(q, "<f4").reshape(-1, 2), 0)
    else: report2("MOTH 0 WebM", load(V["MOTH 0 WebM"], 6900.0, 679), .4928)
