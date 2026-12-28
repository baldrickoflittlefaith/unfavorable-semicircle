"""Second route, written apart from the other scripts: other copies of the handshake as reference, no sorting into heights, and other seconds.
python -B second_route.py   (from the project folder) > analysis/overloaded-layers/second_route.txt"""
import subprocess, numpy as np
from scipy.signal import correlate, butter, sosfiltfilt
D = "one-offs/second-channel/"; R = 44100
def wav(name, start, length):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", str(start), "-t", str(length), "-i", D + name, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, "<i2") / 32768
DUAL = "../../archive-org/unfavorablesemicircle_201912/youtube2/♐DUAL 0-cmcweRQdj1w.webm"
FOLD, RAPID, HARV = "♐FOLD-C2a46R3xjVQ.webm", "♐RAPID-kvNPLt9dp_8.webm", "♐HARVEST-Zi0Xvn2AeFc.webm"
low = butter(4, 3000, fs=R, output="sos"); smooth = lambda x: sosfiltfilt(low, x)
def place(ref, x):
    c = correlate(x - x.mean(), ref - ref.mean(), "full", "fft"); i = int(np.argmax(c)); return i - len(ref) + 1
def explained(x, h):      # share of the wave's power that a scaled copy of the handshake explains
    return np.corrcoef(x, h)[0, 1] ** 2
f, r = wav(FOLD, 0, 24), wav(RAPID, 0, 52)
print("1. Two videos against each other: what FOLD and RAPID share at the start is the handshake, and nothing else")
a, b = f[int(.05 * R):int(.43 * R)], r[int(.05 * R):int(.43 * R)]; c = correlate(a - a.mean(), b - b.mean(), "full", "fft") / (len(a) * a.std() * b.std()); k = int(np.argmax(c)) - len(b) + 1
print("   likeness %.3f at %d samples; the next 0.38 s: %.3f" % (c.max(), k, np.abs(correlate(f[int(.45*R):int(.83*R)] - f[int(.45*R):int(.83*R)].mean(), r[int(.45*R):int(.83*R)], "full", "fft")).max() / (len(a) * f[int(.45*R):int(.83*R)].std() * r[int(.45*R):int(.83*R)].std())))
print("2. Other copies as reference: HARVEST 6:44:32 for the first part, DUAL 0 at its start for the second (HARVEST 0:00:00 was tried first and gave 0.316 against 0.246: other sounds lie on it)")
for nm, x, t0, t1, hs, hl in (("FOLD start", f, .05, .43, 24270.5, 4), ("RAPID start", r, .05, .43, 24270.5, 4), ("RAPID end", r, 51.16, 51.68, 0, .62)):
    y = smooth(x)[int(t0 * R):int(t1 * R)]; h = smooth(np.r_[np.zeros(R // 5), wav(DUAL if hs == 0 else HARV, hs, hl)]); c = correlate(h, y - y.mean(), "valid", "fft"); e = np.sqrt(np.maximum(correlate(h ** 2, np.ones(len(y)), "valid", "fft") - correlate(h, np.ones(len(y)), "valid", "fft") ** 2 / len(y), .3 * len(y) * h.var())); q = c / e / (y.std() * np.sqrt(len(y))); i = int(np.argmax(q)); g = h[i:i + len(y)]; q2 = np.sort(np.r_[q[:max(0, i - 200)], q[i + 200:], 0])[-1]
    s = np.polyfit(g, y, 1); print("   %s: likeness %.3f at %.4f s of the other video, next %.3f" % (nm, q[i], hs + i / R - .2, q2))
    G = g > np.median(g)
    lo, hi = np.percentile(x[int(t0 * R):int(t1 * R)], (3, 97)); z = x[int(t0 * R):int(t1 * R)]; top = z > hi - .15 * (hi - lo); bot = z < lo + .15 * (hi - lo); strong = np.abs(g - np.median(g)) > .5 * np.abs(g - np.median(g)).max()
    print("      where the handshake is far from its middle: top of the wave with the handshake down %.1f%% of %d, bottom with it up %.1f%% of %d" % (100 * np.mean(~G[top & strong]), (top & strong).sum(), 100 * np.mean(G[bot & strong]), (bot & strong).sum()))
print("3. FOLD: does the buzz from after the handshake predict what lies under it?")
x = f[int(.5 * R):int(3.5 * R)] > -.76; up = np.nonzero(x[1:] & ~x[:-1])[0]; up = up[np.r_[True, np.diff(up) > 200]] + int(.5 * R)
g = np.linspace(100, 140, 80001); S = np.array([np.abs(np.exp(2j * np.pi * q * up / R).sum()) for q in g]) / len(up); q = g[S.argmax()]; ph = np.angle(np.exp(2j * np.pi * q * up / R).mean()) / 2 / np.pi
w = np.mean([f[int(u):int(u) + int(R / q)] > -.76 for u in up[:200]], 0) ; on = np.nonzero(w > .5)[0]; print("   pulses at %.4f a second (agreement of their starts %.3f, %d pulses); up for %.2f ms" % (q, S.max(), len(up), len(on) / R * 1000))
import sys
t = np.arange(int(.05 * R), int(.43 * R)); v = f[t]; z = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", D + "ZUFCHO-VVUJIxHRHUU.webm", "-af", "pan=mono|c0=c1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float)
part = z[int(2.7 * R):int(3.4 * R)]; o = place(part, f[:int(.43 * R)]); hand = part[t - o] > 0; g = 15
def far(b): j = np.nonzero(b[1:] != b[:-1])[0]; m = np.ones(len(b), bool); [m.__setitem__(slice(max(0, i - g), i + g + 1), False) for i in j]; return m
cls = np.digitize(v, [-.76, -.38])          # 0 lowest, 1 middle, 2 highest
def buzz(d): p = ((t / R * q - ph + d) % 1) * R / q; return (p >= on.min()) & (p <= on.max())
for d in (0, .25, .5, .75):
    b = buzz(d); ok = far(b) & far(hand); cut = np.where(hand, 1 + b, 0); plain = hand.astype(int) + b; print("   buzz moved by %.2f of a turn: predicted height right, sum cut off after adding %.1f%%, plain sum %.1f%% of %d samples" % (d, 100 * np.mean((cls == cut)[ok]), 100 * np.mean((cls == plain)[ok]), ok.sum()))
    if d == 0:
        for bb in (1, 0):
            for hh in (1, 0): m = ok & (b == bb) & (hand == hh); print("      buzz %s, handshake %s: lowest, middle, highest height %s of %d" % ("up" if bb else "down", "up" if hh else "down", np.round(np.bincount(cls[m], minlength=3) / m.sum(), 3), m.sum()))
