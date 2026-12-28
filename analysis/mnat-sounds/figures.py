"""Figures and short clips. Usage: python -B figures.py WORK   -> season21.png, run-delay.png, season21-then-ours.mp3, run-before-after.mp3"""
import sys, subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
import search as s, echo_lib as e
W = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); SR = 44100; F = lambda z: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", z)
INK, SUB, GRID, C1, C2 = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230"
class Pic:
    def __init__(p, w, h): p.i = Image.new("RGB", (w * 2, h * 2), "#ffffff"); p.d = ImageDraw.Draw(p.i)
    def t(p, x, y, t, c=INK, z=13, a="la"): p.d.text((2 * x, 2 * y), t, c, F(2 * z), a)
    def l(p, pts, c, w=2): p.d.line([(2 * x, 2 * y) for x, y in pts], c, 2 * w, joint="curve")
    def panel(p, box, X, Y, xt, yt, xl="", fmt="{:g}"):
        x0, y0, x1, y1 = box; fx = lambda v: x0 + (v - X[0]) / (X[1] - X[0]) * (x1 - x0); fy = lambda v: y1 - (v - Y[0]) / (Y[1] - Y[0]) * (y1 - y0)
        for v in yt: p.l([(x0, fy(v)), (x1, fy(v))], GRID, 1); p.t(x0 - 6, fy(v), fmt.format(v), SUB, 11, "rm")
        for v in xt: p.t(fx(v), y1 + 5, f"{v:,}", SUB, 11, "ma")
        if xl: p.t(x1, y1 + 21, xl, SUB, 11, "ra")
        return fx, fy
D = s.rd(W + "/delock.wav"); P = Pic(1080, 700); f = s.f[s.keep]
def ours(c, L=.4):
    n = int(L * SR); a = int((c - L / 2) * SR); M = np.abs(np.fft.rfft(D[a:a + n] * np.hanning(n), s.N)); M[(s.q < 20) | (s.q > 9000)] = 0
    return np.mean([10 ** (s.shape(s.over(np.fft.irfft(M * np.exp(2j * np.pi * np.random.default_rng(k).random(s.N // 2 + 1)), s.N))) / 10) for k in range(6)], 0)
P.t(60, 14, "The three sounds of season 21, and DELOCK stretched and overloaded by this project", z=15); P.l([(60, 52), (84, 52)], C1, 2); P.t(90, 44, "Season 21"); P.l([(180, 52), (204, 52)], C2, 2); P.t(210, 44, "DELOCK, 0.4 seconds around the moment named"); P.t(1060, 44, "Vertical: strength, decibels", SUB, 11, "ra")
for i, (n, c, x) in enumerate(zip(s.nm, (10.68, 10.78, 10.88), s.C)):
    y = 78 + i * 118; fx, fy = P.panel((60, y, 1060, y + 90), (150, 2200), (-45, 0), (250, 500, 1000, 1500, 2000) if i == 2 else (), (-40, -20, 0), "Frequency, hertz" if i == 2 else "")
    m = 10 * np.log10(ours(c)); m -= m.max(); P.l([(fx(a), fy(max(b, -45))) for a, b in zip(f, m)], C2); P.l([(fx(a), fy(max(b, -45))) for a, b in zip(f, x - x.max())], C1); P.t(1058, y - 4, f"♐{n} and DELOCK at 0:{c:.2f}", INK, 12, "ra")
z = np.load(W + "/delock_table.npz"); at = z["at"]; S = z["S"].mean(0); k = at[:, 1] == .5; fx, fy = P.panel((60, 490, 1060, 650), (0, 173), (-.4, 1), (0, 30, 60, 90, 120, 150), (0, .5, 1), "Place in DELOCK, seconds"); P.t(60, 462, "Likeness of the three (average) with every place in DELOCK; 1 is identical")
o = np.argsort(at[k, 0]); P.l([(fx(a), fy(max(b, -.4))) for a, b in zip(at[k, 0][o], S[k][o])], C1, 1); P.t(fx(10.75) + 10, fy(1) - 2, f"0:10.75, {S[k].max():.2f}", INK, 12); P.i.save(H + "/season21.png", optimize=True)
P = Pic(1080, 400); P.t(60, 14, "RUN added to itself after a delay: change in level", z=15)
for i, (a, t, n) in enumerate(((10.2, 13.5, "0:10 to 0:24"), (50, 40, "0:50 to 1:30"))):
    x0 = 60 + i * 520; c, L = e.curve(e.snd("RUN", a, t), 16000, 1.); L = L[80:]; d = np.arange(80, 80 + len(L)) / 16; j = int(L.argmin()); fx, fy = P.panel((x0, 74, x0 + 470, 350), (0, 1000), (-8, 6), (0, 250, 500, 750, 1000), (-6, -3, 0, 3, 6), "Delay, milliseconds", "{:+g} dB"); m = 8; q = len(L) // m * m; lo, hi = L[:q].reshape(-1, m).min(1), L[:q].reshape(-1, m).max(1); P.l([(fx(d[u * m]), fy(v)) for u in range(len(lo)) for v in (lo[u], hi[u])], C1, 1); P.t(x0, 44, n); P.t(fx(d[j]) + 8, fy(L[j]) - 8, f"{d[j]:.1f} ms, {L[j]:+.1f} dB", INK, 12)
P.i.save(H + "/run-delay.png", optimize=True)
def mp3(x, r, n): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(r), "-ac", "1", "-i", "-", "-b:a", "96k", H + "/" + n], input=np.asarray(x, "f4").tobytes(), check=True)
rg = np.random.default_rng(2); n = int(.4 * SR) // 2 * 2; h = n // 2; w = np.hanning(n); out = np.zeros(4 * SR + 2 * n)
for p in range(0, len(out) - n, h): a = int((10.73 + p / SR / 40 - .2) * SR); out[p:p + n] += np.fft.irfft(np.abs(np.fft.rfft(D[a:a + n] * w)) * np.exp(2j * np.pi * rg.random(h + 1)), n) * w
gap = np.zeros(SR // 3); mp3(.3 * np.r_[s.rd(s.CL[1])[:4 * SR], gap, s.over(out[h:h + 4 * SR]), gap, D[int(9.7 * SR):int(11.7 * SR)] / abs(D[int(9.7 * SR):int(11.7 * SR)]).max()], SR, "season21-then-ours.mp3")
x = e.snd("RUN", 59, 15, "mono", SR); k = round(.376592 * SR); a = x[SR:13 * SR]; b = a + x[SR - k:13 * SR - k]; mp3(np.r_[.12 * a / a.std(), gap, .12 * b / b.std()], SR, "run-before-after.mp3")
