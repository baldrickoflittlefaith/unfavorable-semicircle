"""Measures the places listed in wiki/sounds.yaml, so that no time is there on trust.
Run from the project's top folder: nice python3 -B analysis/sound-viewer/check.py > analysis/sound-viewer/check.txt
"likeness" is the correlation of two waves at the best shift within the stretch searched: 1 is identical, 0 unrelated."""
import json, subprocess, re, csv, numpy as np
from scipy.signal import fftconvolve, resample_poly, welch
V = json.load(open("viewer/web/manifest.json"))["videos"]; R = {r["url"]: r["path"] for r in json.load(open("viewer/routes.json"))}
FILE = {f'{v["coll"]}/{v["slug"]}': R[v["src"]["original"].split("?")[0]] for v in V}
def clip(name, number):
    """The saved file of a short clip, by the list the site uses."""
    for r in sorted(x for x in __import__("glob").glob(f"wiki/_site/series/{name}*.json")):
        d = json.load(open(r))
        if isinstance(d, dict) and number in d.get("n", []): i = d["n"].index(number); return R[d["base"] + str(i if d.get("counted") else number) + d["end"].split("?")[0]]
def cut(f, t=0, long=None, rate=44100):
    f = FILE.get(f, f)
    x = subprocess.run(["ffmpeg", "-v", "quiet", "-threads", "1", "-ss", str(max(0, t)), *(["-t", str(long)] if long else []), "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(rate), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(x, "<f4").reshape(-1, 2).astype(float)
SIDE = dict(l=lambda x: x[:, 0], r=lambda x: x[:, 1], b=lambda x: x.mean(1), d=lambda x: (x[:, 0] - x[:, 1]) / 2)
def like(piece, x):
    p = piece - piece.mean(); n = len(p); c = fftconvolve(x, p[::-1], "valid"); s = np.r_[0, np.cumsum(x)]; q = np.r_[0, np.cumsum(x * x)]
    e = np.sqrt(np.maximum(q[n:] - q[:-n] - (s[n:] - s[:-n]) ** 2 / n, 1e-9) * (p @ p)); c = c / e; i = int(abs(c).argmax()); return round(float(c[i]), 2), i / 44100
def db(x): return round(float(20 * np.log10(np.sqrt(np.mean((x - x.mean()) ** 2)) + 1e-9)), 1)
def say(*a): print(*a, flush=True)

z = SIDE["r"](cut("one-offs/zufcho")); HS = z[int(2.81 * 44100):int(3.79 * 44100)]
say("== the handshake, cut from ZUFCHO at 2.81 s. Unrelated sounds score at most 0.22 for all of it, 0.27 to 0.42 for a part (analysis/handshake-page/spans.txt)")
for f, t, a, b, side, speed in [("one-offs/lone", 0, 0, .98, "b", 1), ("one-offs/lone", 74.07, 0, .98, "b", 1), (clip("cab", 267), 2.52, 0, .97, "b", 1), (clip("mul", 32), 2.52, 0, .97, "b", 1), ("one-offs/574016", .11, .28, .53, "b", 1), ("one-offs/harvest", .06, .41, .98, "b", 1), ("one-offs/harvest", 3424.8, .68, .98, "b", 1), ("one-offs/harvest", 24272.41, 0, .41, "b", 1),
        ("one-offs/rapid", .04, .01, .40, "b", 1), ("one-offs/rapid", 51.16, .42, .98, "b", 1), ("one-offs/fold", .04, .01, .42, "b", 1), ("series/moth-0", .02, 0, .45, "b", .919), ("series/dual-0", 0, .5, .98, "b", 1), ("series/dual-0", 3960.18, .51, .98, "b", 1), ("one-offs/ddr-done", .23, 0, .98, "b", 1), ("one-offs/run", .22, 0, .98, "b", 1)]:
    p = HS[int(a * 44100):int(b * 44100)]
    if speed != 1: p = resample_poly(p, 1000, round(1000 * speed))
    best = max(((*like(p, SIDE[s](cut(f, t - 1, 4))), s) for s in ("b", "l", "r")), key=lambda v: abs(v[0])); say(f"{f.split('/')[-1][:40]:40s} part {a}-{b}  likeness {best[0]} at {max(0, t - 1) + best[1]:.2f} s, side {best[2]}")

CUTS = {m[0]: (float(m[1]), float(m[2])) for m in re.findall(r"^\s+brill\s+(\S+)\s.*cut\s+([\d.]+) to\s+([\d.]+)", open("analysis/voice-page/measure.txt").read(), re.M)}
read = SIDE["b"](cut(clip("original-series", 100453)))
def voice(f, t, c, side="b", w=.4):
    a, b = CUTS[c]; t -= (b - a) / 2 - .1; p = read[int((a + .1) * 44100):int((b - .1) * 44100)]; x = SIDE[side](cut(f, t - w, w * 2 + b - a)); got = like(p, x)
    rest = max(abs(like(read[int((A + .1) * 44100):int((B - .1) * 44100)], x)[0]) for k, (A, B) in CUTS.items() if k not in (c, "ABC")); return f"{c} {got[0]} at {max(0, t - w) + got[1]:.2f} (best other character {rest})"
say("== the voice: each character of the full reading (100453) laid over the place")
say("full reading, 100453:", round(len(read) / 44100, 2), "s"); say("535348:", voice(clip("original-series", 535348), .9, "7"))
for f, side, items in [("one-offs/lock", "l", "L27.36 O29.32 C31.3 K33.33"), ("one-offs/lock", "r", "L27.36 O29.32 C31.3 K33.33"), ("one-offs/zufcho", "r", "E1.11"), ("one-offs/nameless", "b", "10.53 02.3 X4.2 15.66 07.54"), ("one-offs/delock", "b", "A20.56 M22.64 N27.9 O29.81 T31.72 H36.02"), ("one-offs/redloc", "b", "R27.12 E29.34 D31.03 L33.12 O35.08 C37.06 K39.09"), ("one-offs/max-tend", "b", "F.99 R3.76 E6.37 E8.56 B10.73 I13.04 R15.08 D16.81 319.57"), ("one-offs/harvest", "b", "G1.2")]:
    say(f.split("/")[1], side, "; ".join(voice(f, float(i[1:]), i[0], side) for i in items.split()))   # these times are the middle of each character
x = SIDE["b"](cut("one-offs/harvest", 16920, 90)); say("harvest 4:42:00 to 4:43:30, last 16 s of the reading (the digits):", *(lambda g: (g[0], "at", round(16920 + g[1], 1)))(like(read[int(46.5 * 44100):int(62.5 * 44100)], x)))

say("== rows of peaks: likeness of neighbouring rows, and the best length from 60 to 400")
def rows(f, side, t, long, px, how, rate, w=None):
    x = SIDE[side](cut(f, t, long, rate)); e = (np.arange(int(len(x) / px) + 1) * px).astype(int); p = np.maximum.reduceat(x, e[:-1]) if how == "peak" else np.add.reduceat(x, e[:-1]) / np.diff(e); c = {k: float(np.corrcoef(p[:-k], p[k:])[0, 1]) for k in range(12, 400)}; b = max((k for k in c if k >= (60 if (w or 60) >= 60 else 12)), key=c.get); return f"best {b} ({c[b]:.2f}), usual {np.median(list(c.values())):.2f}"
for name, t, long, px, how, w in [("first icon", 35, 60, 128, "peak", 256), ("second icon", 180, 90, 128, "peak", 192), ("star, 48 wide", 274.6, 5.7, 130.8, "mean", 48), ("star 5:17", 321.8, 5.7, 130.8, "mean", 48), ("star 9:03", 548, 5.7, 130.8, "mean", 48), ("cube", 385, 50, 98.43, "mean", 190), ("wheel", 455, 63, 98.41, "mean", 202), ("gradient", 1522, 25, 128, "mean", 114)]:
    say(f"LOCK {name:14s} {t} s, {px} samples, {how}:", rows("one-offs/lock", "l", t, long, px, how, 48000, w))
for t in (11000, 12600, 14400, 18000, 21600, 23000):
    x = SIDE["b"](cut("one-offs/harvest", t, 60)); e = (np.arange(int(len(x) / 70.56)) * 70.56).astype(int); p = np.maximum.reduceat(x, e); tile = 22050; k = [float(np.corrcoef(p[:-n], p[n:])[0, 1]) for n in (220, 221, 441, 180, 200, 250)]; f, P = welch(x, 44100, nperseg=1 << 17); m = (f > 500) & (f < 800); say(f"HARVEST at {t} s: loudest between 500 and 800 Hz {f[m][P[m].argmax()]:.1f} Hz; peaks 220, 221, 441 apart {k[0]:.2f} {k[1]:.2f} {k[2]:.2f}; 180, 200, 250 apart {k[3]:.2f} {k[4]:.2f} {k[5]:.2f}")

say("== left minus right in BRINE, dB: 5 s before, during, 5 s after; and the left side for comparison")
for n, t in [(0, 34), (0, 105), (0, 135), (2, 105), (3, 131), (7, 84), (8, 99), (9, 175)]:
    x = cut(f"brine/{n}", t - 7, 16); d = SIDE["d"](x); lv = [db(d[int(i * 11025):int((i + 1) * 11025)]) for i in range(len(d) // 11025)]; say(f"BRINE {n} from {t - 7} s, each quarter second:", *lv, "| left", db(x[:, 0]))

say("== where sound stops or starts, dB in each step")
def levels(f, t, long, step, side="b"): x = SIDE[side](cut(f, t, long)); n = int(step * 44100); return " ".join(str(db(x[i:i + n])) for i in range(0, len(x) - n // 2, n))
for f, t, long, step in [("one-offs/rapid", 49, 6, .5), ("one-offs/run", 0, 14, 1), ("one-offs/run", 140, 12, 1), ("one-offs/diagonal", 205, 10, 1), ("one-offs/neo", 440, 16, 1), ("one-offs/cullet", 17334, 12, 1), ("one-offs/node", 480, 16, 1), ("one-offs/node", 1235, 20, 1), ("one-offs/node", 1400, 25, 1), ("one-offs/node", 3525, 45, 2), ("one-offs/node", 8214, 24, 1), ("series/broad-0", 1965, 20, 1), ("series/broad-0", 3192, 16, 1), ("one-offs/limit", 770, 20, 1), ("one-offs/limit", 3088, 20, 1), ("series/fend-2", 80, 16, 1), ("series/fend-5", 1210, 20, 1), ("series/moth-0", 0, 24, 1), ("series/clean-0", 0, 60, 1), ("one-offs/max-tend", 18, 12, 1), ("one-offs/wingset", 40, 26, 1), ("one-offs/gen", 2185, 14, 1), ("one-offs/ddr-done", 0, 14, .5)]:
    say(f"{f} from {t} s, step {step}:", levels(f, t, long, step))

say("== shared recordings")
x15, x2, x9 = (SIDE["l"](cut(f"belt/{n}")) for n in (15, 2, 9))
for name, p, y, at in (("BELT 2, 5 to 15 s, in 15", x2[5 * 44100:15 * 44100], x15, 5), ("BELT 9, 5 to 15 s, in 2", x9[5 * 44100:15 * 44100], x2, 5)): g = like(p, y); say(name, g[0], f"so the later one starts {g[1] - at:.2f} s into the earlier")
g = like(SIDE["b"](cut("one-offs/sqen", 10, 10)), SIDE["b"](cut("one-offs/resqen", 8, 14))); say("SQEN 10 to 20 s in RESQEN", g[0], "at", round(8 + g[1], 3))
g = like(SIDE["b"](cut("one-offs/harvest", 618, 29)), SIDE["b"](cut("one-offs/harvest", 3390, 45))); say("HARVEST 0:10:18 for 29 s in 0:56:30 on", g[0], "at", round(3390 + g[1], 1))
c = SIDE["b"](cut("series/clean-0", 0, 90))
for a, la, b in ((3, 2.7, 11), (11, 11, 42)): p = resample_poly(c[int((a + .3) * 44100):int((a + la * .8) * 44100)], 4, 1); g = like(p, c[int((b - 2) * 44100):]); say(f"CLEAN 0: {a} s slowed four times, near {b} s:", g[0], "at", round(b - 2 + g[1], 2))
g = like(SIDE["b"](cut("one-offs/holdout", 1000, 10)), SIDE["b"](cut("one-offs/reset-strange-yd", 900, 200))); say("HOLDOUT 1000 to 1010 s in RESET STRANGE YD", g[0], "at", round(900 + g[1], 2))
g = like(SIDE["b"](cut("series/locus-12", 14000, 10)), SIDE["b"](cut("one-offs/root", 13995, 20))); say("LOCUS 12 14000 s in ROOT", g[0], "at", round(13995 + g[1], 2))

say("== season 15's files")
f = clip("original-series", 917263); x = cut(f); e = x[:, 0]; F, P = welch(e, 44100, nperseg=4096); say("917263:", round(len(e) / 44100, 2), "s; share of its power above 2,600 Hz", f"{P[F > 2600].sum() / P.sum():.5f}", "; left and right alike", round(float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]), 2), "; level by tenths", *[db(e[i:i + 4410]) for i in range(0, len(e) - 2000, 4410)][:20])
for n in (970558, 621998, 809259):
    x = SIDE["l"](cut(clip("original-series", n))); a = x - x.mean(); a = a[:44100 * 10]; F = np.fft.irfft(abs(np.fft.rfft(a, 2 * len(a))) ** 2)[:6000]; F /= F[0]; k = 300 + F[300:].argmax(); F2, P = welch(a, 44100, nperseg=4096); top = F2[np.cumsum(P) / P.sum() > .99][0]; say(f"{n}: {len(x) / 44100:.2f} s, repeats best after {k} samples ({F[k]:.2f}); 99% of its power below {top:.0f} Hz; level by tenths", *[db(x[i:i + 4410]) for i in range(0, min(len(x), 44100) - 2000, 4410)])

say("== tones")
def peaks(f, t, long, lo, hi, side="b", n=8): x = SIDE[side](cut(f, t, long)); F, P = welch(x, 44100, nperseg=min(len(x), 1 << 15)); m = (F > lo) & (F < hi); P = P[m]; F = F[m]; i = [k for k in range(1, len(P) - 1) if P[k] > P[k - 1] and P[k] >= P[k + 1]]; return [f"{F[k]:.0f}" for k in sorted(i, key=lambda k: -P[k])[:n]]
for side in "lr": say("MOTH 0", side, "loudest 3 to 6 s", peaks("series/moth-0", 3, 3, 20, 2000, side), "8 to 11 s", peaks("series/moth-0", 8, 3, 20, 2000, side))
say("WINGSET 46 to 61 s", peaks("one-offs/wingset", 48, 10, 50, 5000), "30 to 40 s", peaks("one-offs/wingset", 30, 10, 50, 5000)); say("FORM 0 at 600 s", peaks("one-offs/form-0", 600, 60, 20, 12000)); say("GOLDEN at 3000 s", peaks("one-offs/golden", 3000, 30, 6000, 20000), db(SIDE["b"](cut("one-offs/golden", 3000, 5))))
x = SIDE["b"](cut("one-offs/port")); n = 22050; lv = []
for i in range(0, len(x) - n, n): S = abs(np.fft.rfft(x[i:i + n] * np.hanning(n))); lv.append(20 * np.log10(S[1400:1416].max() / (np.median(S[1200:1650]) + 1e-9)))
lv = np.array(lv); on = np.flatnonzero(lv > np.median(lv) + 20); say("PORT: half seconds in which 2,815 Hz stands out:", len(on), "first", on[:1] / 2, "last", on[-1:] / 2, "starts", [int(v) / 2 for v in on[np.r_[True, np.diff(on) > 1]]][:40])
