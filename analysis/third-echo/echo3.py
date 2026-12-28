"""echo3.py : the inverted-echo test of RUN on GEN, COEF and DIFF. CHECKS.txt. Usage, project folder: python -B analysis/third-echo/echo3.py null|sounds|planted|sides > analysis/third-echo/NAME.txt"""
import sys, os, re, subprocess, glob, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
from scipy.signal import fftconvolve
M = "analysis/mnat-sounds/"; R = 16000
def take(f, *names):
    """the functions as they stand in the older programs"""
    s = open(M + f, encoding="utf-8").read(); return "\n".join(re.search(r"^def %s\(.*?(?=^\S)" % n, s, re.S | re.M).group(0) for n in names)
exec(take("echo.py", "curve", "best")); exec(take("steps.py", "white", "low")); exec(take("after_repo.py", "phat"))
T3 = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
F = {"GEN": T3 + "♐GEN.mp4", "COEF": T3 + "♐COEF.mp4", "DIFF": T3 + "♐DIFF.webm", "RUN": T3 + "♐RUN.mp4"}
O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"
NULL = {**{n: O + n + "*" for n in ("LIMIT-*.webm", "LONE", "LOVE", "REDLOC", "RELOCK", "RETIO", "RESQEN", "SQEN", "WINGSET", "ZUFCHO", "JALVINSACH", "HOLDOUT", "CREM")}, **{n: O + "♐" + n + "-*.webm" for n in ("BRING", "CRIMP", "DIAGONAL", "FOLD", "GOLDEN", "HARVEST", "HULL", "RAPID", "RECOVER", "STEM", "UPRIGHT")}, **{n: Y + "♐" + n + "-*.webm" for n in ("BROAD 0", "BREADTH 0", "MOTH 0", "SLIM 0", "LOCUS 0", "CLEAN 0")}, "DELOCK": "one-offs/first-channel/♐DELOCK*", "NEO": T3 + "♐NEO.mp4", "FORM 0": T3 + "FORM series/♐FORM 0.mp4"}
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
def snd(f, s, t):
    """channels x samples at 16,000 a second, floating point"""
    c = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")); x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-t", str(t), "-i", f, "-map", "0:a:0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, "f4").astype(float); return x.reshape(-1, c).T
def near(a, b, w=.3): return abs(a - b) <= w
def window(x, lim=8.):
    """one window: deepest level, whitened lowest value, halves, and whether the rule passes"""
    if min(p.std() for p in np.array_split(x, 27)) < 1e-6: return None                         # silent half-seconds: left out
    d, l, c, L = best(x); k, v, a = low(x); h = len(x) // 2; k1, v1, _ = low(x[:h]); k2, v2, _ = low(x[h:]); w = k / 16; j = int(round(2 * d * R / 1000)); two = c[max(0, j - 16):j + 17].max() if j < len(c) else np.nan
    W = v <= -lim and near(k1 / 16, w) and near(k2 / 16, w); Lp = l < 0 and two > 0 and near(d, w); return dict(level=l, d=d, two=two, w=v, wd=w, h1=k1 / 16, h2=k2 / 16, W=W, L=Lp, ok=bool(W or Lp))
def line(o): return "level %+.2f dB at %.2f ms (likeness at twice it %+.2f) | whitened %.1f at %.2f ms, halves %.2f and %.2f ms%s" % (o["level"], o["d"], o["two"], o["w"], o["wd"], o["h1"], o["h2"], " | PASSES (%s)" % ("W" * int(o["W"]) + "L" * int(o["L"])) if o["ok"] else "")
def wins(T, w, last=6): m = int(T // w); return [i * w for i in range(m)] if m <= last else [round((i + .5) * T / last - w / 2, 2) for i in range(last)]
if __name__ == "__main__":
    what = sys.argv[1]
    if what == "null":
        allw = {13.5: [], 46.: []}
        for n, g in NULL.items():
            f = sorted(glob.glob(g))
            if not f: print(n, "NOT FOUND"); continue
            T = dur(f[0])
            for w in allw:
                for s in wins(T - .5, w):
                    x = snd(f[0], s, w).mean(0)
                    if len(x) < w * R * .95: continue
                    o = window(x)
                    if o is None: continue
                    allw[w].append(o)
                    if o["ok"]: print("  %s, %.1f s, %.1f s long: %s" % (n, s, w, line(o)), flush=True)
        for w, q in allw.items(): v = np.array([o["w"] for o in q]); hv = [o["w"] for o in q if near(o["h1"], o["wd"]) and near(o["h2"], o["wd"])]; print("windows of %.1f s: %d of other sounds; pass %d (%.1f%%), by W %d, by L %d | whitened lowest value: middle %.1f, the 5%% lowest under %.1f; with halves agreeing %d, lowest %s | level: middle %+.2f, lowest %+.2f dB" % (w, len(q), sum(o["ok"] for o in q), 100 * np.mean([o["ok"] for o in q]), sum(o["W"] for o in q), sum(o["L"] for o in q), np.median(v), np.quantile(v, .05), len(hv), " ".join("%.1f" % z for z in sorted(hv)[:12]), np.median([o["level"] for o in q]), min(o["level"] for o in q)))
    if what == "sounds":
        for n, s, w in (("RUN", 10.2, 13.5), ("RUN", 48.5, 46.)): print("control RUN %.1f s, %.1f s long:" % (s, w), line(window(snd(F[n], s, w).mean(0))), flush=True)
        for n in ("GEN", "COEF", "DIFF"):
            T = dur(F[n]); x = snd(F[n], 0, T)
            for ch, y in (("mean", x.mean(0)), ("left", x[0]), ("right", x[-1])) if len(x) > 1 else (("one channel", x[0]),):
                for w in (13.5, 46. if n != "DIFF" else 41.):
                    m = int(w * R); q = [(i / R, window(y[i:i + m])) for i in range(0, len(y) - m + 1, m)]; q = [(s, o) for s, o in q if o]; ok = [(s, o) for s, o in q if o["ok"]]; dl = [o["wd"] for _, o in q]; run = max((sum(1 for _ in g) for g in __import__("itertools").groupby([round(d / 2) for d in dl])), default=0)
                    print("%s, %s, %d windows of %.1f s: pass %d | whitened lowest: middle %.1f, extreme %.1f | level: middle %+.2f, extreme %+.2f dB at %.2f ms | longest row of windows with one delay %d" % (n, ch, len(q), w, len(ok), np.median([o["w"] for _, o in q]), min(o["w"] for _, o in q), np.median([o["level"] for _, o in q]), *min((o["level"], o["d"]) for _, o in q), run))
                    for s, o in ok[:25]: print("     %.1f s: %s" % (s, line(o)))
                    sys.stdout.flush()
    if what == "planted":
        RS = (.005, .01, .02, .05, .1, .15, .2, .3, .4, .5, .7)
        for n in ("GEN", "COEF", "DIFF"):
            T = 2190. if n == "GEN" else dur(F[n])
            for w in (13.5, 46.) if n != "DIFF" else (13.5, 41.):
                X = [snd(F[n], max(0, s - 1), w + 1).mean(0) for s in wins(T, w, 12 if w == 13.5 else 5)]
                for d in (8., 20., 68.8, 150., 376.4, 800.):
                    k = int(round(d * 16)); o = []
                    for r in RS:
                        hit = 0
                        for x in X: y = x.copy(); y[k:] -= r * x[:-k]; q = window(y[-int(w * R):], 8. if w == 13.5 else 14.); hit += q["ok"] and near(q["wd"], k / 16)
                        o.append(hit)
                    good = [r for i, r in enumerate(RS) if all(h >= .9 * len(X) for h in o[i:])]; print("%s, %d windows of %.1f s, echo after %.1f ms: found" % (n, len(X), w, d), " ".join("%g:%d" % q for q in zip(RS, o)), "| least r found in 90%%: %s" % (min(good) if good else "none"), flush=True)
    if what == "sides":
        def low2(a, b):
            c = phat(a, b); k = np.arange(80, 4000); o = []
            for sg in (1, -1): z = c[sg * k]; z = z / z.std(); i = int(z.argmin()); o.append((z[i], sg * k[i] / 16))
            return min(o)
        for n, T in (("GEN", 2190.), ("DIFF", 41.)):
            x = snd(F[n], 0, T); h = x.shape[1] // 2; print("%s: likeness of left and right %.3f" % (n, np.corrcoef(x[0], x[1])[0, 1])); k = 1100
            for r in (0, .002, .005, .01, .02, .05, .1, .2):
                a = x[0].copy(); a[k:] -= r * x[1][:-k]; q = [low2(a[s], x[1][s]) for s in (slice(None), slice(0, h), slice(h, None))]; ok = q[0][0] <= -5 and all(near(p[1], q[0][1], .15) for p in q[1:]); print("  %s: whole %.1f at %+.2f ms; halves %.1f at %+.2f, %.1f at %+.2f%s" % ("as it is" if r == 0 else "planted %g at 68.75 ms" % r, *q[0], *q[1], *q[2], "  PASSES" if ok else ""), flush=True)
    if what == "short":
        src = take("steps.py", "white", "low").replace("int(30 /", "int(300 /").replace("min(16000, len(x) // 2)", "960"); assert "int(300 /" in src and "960" in src; exec(src)
        def rule(x):
            if min(p.std() for p in np.array_split(x, 27)) < 1e-6: return None
            h = len(x) // 2; k, v, _ = low(x); k1, _, _ = low(x[:h]); k2, _, _ = low(x[h:]); return v, k / 16, near(k1 / 16, k / 16) and near(k2 / 16, k / 16)
        q = []
        for n, g in NULL.items():
            f = sorted(glob.glob(g)); T = dur(f[0])
            for s in wins(T - .5, 13.5):
                x = snd(f[0], s, 13.5).mean(0); o = rule(x) if len(x) > 200000 else None
                if o: q.append((o[0] if o[2] else 0., n, s, o[1]))
        q.sort(); lim = max(8., -q[int(.05 * len(q))][0]); print("null: %d windows; lowest with halves agreeing: %s; limit %.1f" % (len(q), "  ".join("%s %.1f at %.2f ms" % (a[1], a[0], a[3]) for a in q[:10]), lim), flush=True)
        for n in ("GEN", "COEF", "DIFF"):
            X = snd(F[n], 0, 2190. if n == "GEN" else dur(F[n])).mean(0); m = int(13.5 * R); o = [(i / R, rule(X[i:i + m])) for i in range(0, len(X) - m + 1, m)]; ok = [(s, r) for s, r in o if r[2] and r[0] <= -lim]; print("%s: %d windows, %d pass; middle of the lowest values %.1f, with halves agreeing %d" % (n, len(o), len(ok), np.median([r[0] for _, r in o]), sum(r[2] for _, r in o)), "; ".join("%.1f s %.1f at %.2f ms" % (s, r[0], r[1]) for s, r in ok), flush=True)
            W = [X[int(s * R) - (1600 if s > 0 else 0):int((s + 13.5) * R)] for s in wins(len(X) / R, 13.5, 12)]
            for d in (6., 8., 12., 20., 30., 45.):
                k = int(d * 16); c = []; RS = (.02, .05, .1, .15, .2, .3, .4, .5, .7)
                for r in RS:
                    hit = 0
                    for x in W: y = x.copy(); y[k:] -= r * x[:-k]; z = rule(y[-m:]); hit += z[2] and z[0] <= -lim and near(z[1], d)
                    c.append(hit)
                good = [r for i, r in enumerate(RS) if all(h >= .9 * len(W) for h in c[i:])]; print("   planted after %.0f ms, %d windows: found" % (d, len(W)), " ".join("%g:%d" % z for z in zip(RS, c)), "| least r found in 90%%: %s" % (min(good) if good else "none"), flush=True)
