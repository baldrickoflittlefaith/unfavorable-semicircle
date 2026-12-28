"""Control of CHECKS.txt, part 1: copies planted in ten soundtracks.   python -B control.py FOLDER > (writes control.tsv).   The bounds are applied afterwards by judge.py"""
import sys; from lib import *
D = Path(__file__).resolve().parent; W = Path(sys.argv[1]); src, clean = sources(); rng = np.random.default_rng(2)
def change(x, kind, f, rev, alt):               # with ffmpeg, not with the resampling of the templates
    a = "areverse," if rev else ""
    a += {"speed": "asetrate=%d,aresample=%d" % (round(SR * f), SR), "tempo": ("atempo=%.6f" if alt else "rubberband=tempo=%.6f") % f, "pitch": "rubberband=pitch=%.6f" % f}[kind]
    return ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", a, "-ar", str(SR)], 1, x.astype("<f4").tobytes())[0]
def code(x, how):
    q = {"mp3": ["-c:a", "libmp3lame", "-b:a", "128k", "-f", "mp3"], "aac": ["-c:a", "aac", "-b:a", "128k", "-f", "adts"], "ogg": ["-c:a", "libvorbis", "-b:a", "96k", "-f", "ogg"]}[how]; f = W / ("c." + how); x = x / max(1, 1.02 * np.abs(x).max())
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *q, str(f)], input=x.astype("<f4").tobytes()); return ff(["-i", str(f), "-ar", str(SR)])[0]
def lay(host, y, at, db, lo, hi):               # y laid db under the host, both measured in the band of the phrase at that speed
    i = int(at * SR); e = min(len(host), i + len(y)); a = band(host[i:e], lo, min(hi, TOP)).std(); b = band(y, lo, min(hi, TOP)).std(); h = host.copy(); h[i:e] += y[:e - i] / b * a * 10 ** (-db / 20); return h
def hosts(n=10):
    L = [l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")]; L = [l for l in L if float(l[1]) >= 90 and not any(w in l[4] for w in ("ZUFCHO", "LOYAL", "SLIM 0", "BROAD 9", "DEPTH"))]; o = []
    for i in rng.permutation(len(L)):
        l = L[i]; t = rng.uniform(5, float(l[1]) - 70); x = ff(["-ss", "%.3f" % t, "-t", "60", "-i", str(P / l[4]), "-ar", str(SR)], int(l[2]))[0].copy()
        if len(x) < 59 * SR or np.sqrt((x.reshape(-1)[:59 * SR].reshape(59, SR) ** 2).mean(1)).min() < 1e-3: continue
        o.append((l[4], t, x))
        if len(o) == n: return o
def near(rows, name, at, L, kind, f, rev):      # best values on the planted place with the right speed and direction
    p, q = {"speed": (f, f), "tempo": (1, f), "pitch": (f, 1)}[kind]; dur = L / q; ok = lambda a, b: abs(np.log(a / b)) <= np.log(1.0401); g = [r for r in rows if r[0] == name and abs(r[2] + dur / 2 - at - dur / 2) <= dur / 2 and r[6] == rev]
    a = [r[1] for r in g if ok(r[4], p) and ok(r[5], q)]; b = [r[7] for r in g if kind == "speed" and r[8] and ok(r[8], f)]; return max(a, default=0), max(b, default=0)
if __name__ == "__main__":
    M = Detector(src); L = len(src["phrase"]) / SR; H = hosts(); out = open(D / "control.tsv", "w"); print("host\tchange\tfactor\tbackwards\tat\tdb\tcoding\ttemplate\tshape\twave\tbest_shape_elsewhere", file=out)
    for hi, (f, t, x) in enumerate(H):
        print(hi, f, "%.1f s" % t, flush=True); a = np.arange(6) / 6 + rng.random(6) / 6; sp = 2 ** (6 * rng.permutation(a) - 3); T = [("speed", s, 0) for s in sp[:4]] + [("speed", s, 1) for s in sp[4:]] + [(k, 1.5 ** rng.uniform(*r), 0) for k in ("tempo", "pitch") for r in ((-1, 0), (0, 1))]
        for ti, (kind, fac, rev) in enumerate(T):
            for tag, w in (("phrase", src["phrase"]), ("clean", clean)):
                y = change(w, kind, fac, rev, ti % 2); at = rng.uniform(1, 59 - len(y) / SR)
                for db in ((0, 6, 12) if tag == "phrase" else (6,)):
                    how = ("mp3", "aac", "ogg")[(ti + hi) % 3]; h = code(lay(x, y, at, db, LO * (1 if kind == "tempo" else fac), HI * (1 if kind == "tempo" else fac)), how); rows, _ = M.look(h); n = "phrase" if tag == "phrase" else "espeak"
                    a, b = near(rows, n, at, L, kind, fac, rev); far = max([r[1] for r in rows if r[0] != n], default=0); print("%d\t%s\t%.4f\t%d\t%.2f\t%d\t%s\t%s\t%.3f\t%.3f\t%.3f" % (hi, kind, fac, rev, at, db, how, tag, a, b, far), file=out, flush=True)
