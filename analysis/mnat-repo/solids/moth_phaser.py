"""MOTH's second stretch of sound: phaser or comb? Marks in CHECKS.txt. Run: python3 moth_phaser.py VIDEO"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, sys, numpy as np
SR = 44100; W = 4096; T0, D = 6905, 670
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T0), "-t", str(D), "-i", sys.argv[1], "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(np.float32)
def spec(y):
    n = len(y) // (W // 2) - 1; w = np.hanning(W).astype(np.float32); o = []
    for i in range(0, n - 80, 80): o.append((np.abs(np.fft.rfft(np.stack([y[(i + j) * W // 2:(i + j) * W // 2 + W] for j in range(80)]) * w)) ** 2).mean(0))
    S = 10 * np.log10(np.array(o) + 1e-12); k = np.ones(121) / 121; return S - np.array([np.convolve(np.pad(s, 60, "edge"), k, "valid") for s in S])
f = np.fft.rfftfreq(W, 1 / SR); hi = 12000; A = [spec(x[:, c]) for c in (0, 1)]; print("moments:", A[0].shape[0], "of 3.7 s each; lines looked for up to", hi, "Hz")
def lines(kind, p):                                       # p: first line in Hz
    if kind == "half": return (np.arange(1, 400) * 2 - 1) * p
    if kind == "whole": return np.arange(1, 400) * p
    a = np.tan((2 * np.arange(1, kind // 2 + 1) - 1) * np.pi / 2 / kind); return np.arctan(np.tan(np.pi * p / SR) * a / a[0]) * SR / np.pi
grid = np.exp(np.linspace(np.log(25), np.log(3000), 900))
def table(S, kind):                                       # depth at the lines less height half way between them, for every moment and setting
    out = np.full((len(S), len(grid)), -99.)
    for j, p in enumerate(grid):
        l = lines(kind, p); m = np.sqrt(l[1:] * l[:-1]) if kind not in ("half", "whole") else (l[1:] + l[:-1]) / 2; l, m = l[l < hi], m[m < hi]
        if len(l) < 4 or l[1] - l[0] < 5 * SR / W: continue
        out[:, j] = np.stack([np.interp(m, f, s).mean() - np.interp(l, f, s).mean() for s in S])
    return out
res = {}
for kind in ["half", "whole"] + list(range(6, 41, 2)):
    a, b = table(A[0], kind), table(A[1], kind); j = a.argmax(1); res[kind] = (a.max(1).mean(), b[np.arange(len(b)), j].mean(), grid[j])
for k, v in sorted(res.items(), key=lambda t: -t[1][1]): print("  %-6s chosen in the left channel %.2f dB, same setting in the right channel %.2f dB" % (k, v[0], v[1]))
b = max((k for k in res), key=lambda k: res[k][1]); print("first line, Hz, one number in ten moments,", b, ":", res[b][2][::10].round(0).astype(int).tolist())
print("\nadded after the first run, whose mark was missed (few lines are easier to place freely): how smoothly does the setting move? middle step of log(first line) from one moment to the next, and share of steps over 0.2")
for k, v in res.items():
    s = np.abs(np.diff(np.log(v[2]))); 
    if k != 6: print("  %-6s %.3f  %.2f" % (k, np.median(s), (s > .2).mean()), end="")
print("\nfirst line for 24 stages, Hz, every tenth moment:", res[24][2][::10].round(0).astype(int).tolist())
