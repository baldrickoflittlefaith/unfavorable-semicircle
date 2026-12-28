"""Second check, separate code: is RELOCK's sound switched off 61 times a second, and do its breaks grow? Run: python3 coordinator_check.py RELOCK.webm"""
import subprocess, sys, numpy as np
R = 8000; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float)
e = np.abs(x); n = len(x); t = np.arange(n) / R; m = e - e.mean()
f = np.arange(60, 62.0001, .0005); D = 60 * R; k = n // D  # rate: strength of the loudness at each frequency, in pieces of 60 s, added without phase
P = [sum(abs(np.exp(-2j * np.pi * q * t[:D]) @ m[i * D:(i + 1) * D]) for i in range(k)) for q in f]; F = f[int(np.argmax(P))]; print("rate of the loudness: %.4f a second" % F)
for a in range(0, 1650 - 275 + 1, 275):  # loudness over one period, in six parts, each lined up by its own phase
    s = slice(a * R, (a + 275) * R); ph = (t[s] * F) % 1; h = np.array([e[s][(ph * 24).astype(int) == j].mean() for j in range(24)]); h = h / np.median(h); print("from %4d s: loudness over a period, from its lowest place:" % a, np.round(np.roll(h, 3 - int(h.argmin())), 2)[:10], "share below half: %.2f" % (h < .5).mean())
w = int(.01 * R); q = np.sqrt((x[:n // w * w].reshape(-1, w)**2).mean(1)); q3 = np.array([q[max(0, i - 1):i + 2].max() for i in range(len(q))]); lo = q3 < .15 * np.median(q)  # silence over 3 steps = longer than the switch
r = np.flatnonzero(np.diff(np.r_[0, lo.astype(int), 0])).reshape(-1, 2) * .01; G = []
for a, b in r:
    if G and a - G[-1][1] < .1: G[-1][1] = b; G[-1][2] += b - a
    else: G.append([a, b, b - a])
G = [g for g in G if g[1] < 1649]; print(len(G), "breaks")
for a in range(0, 1650, 275):
    g = [y for y in G if a <= y[0] < a + 275]; d = np.diff([y[0] for y in g]); d = d[(d > 6) & (d < 11)]; print("from %4d s: %3d breaks, spacing %.2f s, silence %.2f s" % (a, len(g), np.median(d) if len(d) else 0, np.median([y[2] for y in g]) if g else 0))
