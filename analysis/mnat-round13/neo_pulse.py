"""Test 8 of CHECKS.txt: has NEO's left minus right a pulse of about 2 seconds? nice PY -B analysis/mnat-round13/neo_pulse.py > analysis/mnat-round13/neo_pulse.txt   (from the project folder)"""
import subprocess, numpy as np
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NEO.mp4"; SR = 44100
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "449", "-i", F, "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype("f8"); print("seconds", len(x) / SR)
S = {"left minus right": x[:, 0] - x[:, 1], "left plus right": x.sum(1)}; rng = np.random.default_rng(8); per = np.exp(np.linspace(np.log(.5), np.log(8), 400)); fr = 1 / per
def loud(z): n = len(z) // 441; return np.sqrt((z[:n * 441].reshape(-1, 441) ** 2).mean(1))
def slow(e): e = np.log(e + 1e-4); return e[:len(e) // 24 * 24].reshape(-1, 24).mean(1)            # steps of 0.24 s = two of the fast beats
def power(u):
    u = u - np.convolve(np.pad(u, 25, "edge"), np.ones(51) / 51, "valid"); u = u / u.std(); t = np.arange(len(u)) * .24; w = np.hanning(len(u)); return np.abs(np.exp(-2j * np.pi * fr[:, None] * t) @ (u * w)) ** 2 / (w ** 2).sum()
def shuffled(u, k=1): return u[rng.permutation(len(u))]
def judge(u): p = power(u); m = np.array([power(shuffled(u)).max() for _ in range(1000)]); return p, np.quantile(m, .99)
for lab, z in S.items():
    u = slow(loud(z)); h = len(u) // 2
    for part, v in (("whole", u), ("first half", u[:h]), ("second half", u[h:])):
        p, q = judge(v); o = [i for i in range(1, 399) if p[i] >= max(p[i-1], p[i+1])]; o = sorted(o, key=lambda i: -p[i])[:5]; b = (per >= 1.7) & (per <= 2.3); print(f"{lab}, {part}: 99% limit {q:.1f}; strongest periods {[(round(per[i], 2), round(p[i], 1)) for i in o]}; best between 1.7 and 2.3 s: {p[b].max():.1f} at {per[b][p[b].argmax()]:.2f} s")
z = S["left minus right"]; T = np.arange(len(z)) / SR
for d in (.05, .1, .2, .4):
    ok = 0
    for k in range(40):
        pz = z * (1 + d * np.sin(2 * np.pi * (T / rng.uniform(1.75, 2.25) + rng.random()))); u = slow(loud(pz)); h = len(u) // 2; b = (per >= 1.7) & (per <= 2.3); good = True
        for v in (u[:h], u[h:]): p = power(v); m = np.quantile([power(shuffled(v)).max() for _ in range(60)], .99); good &= p[b].max() > m
        ok += good
    print(f"planted change of loudness of {100*d:.0f}%: found in both halves {ok} of 40", flush=True)
