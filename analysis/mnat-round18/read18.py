"""read18.py SCANDIR WORK: test A1. Reads the regular pulses found by scan18.py as a text of one character to a line, and the planted texts. Marks in CHECKS.txt.   python -B read18.py SCANDIR WORK > read18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, glob, collections, subprocess, pathlib, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s
rng = np.random.default_rng(18); GOOD = np.zeros(300, bool); GOOD[[32] + list(range(48, 58)) + list(range(65, 91)) + list(range(97, 123))] = True
fits = lambda c, tol=.35: (np.abs(c - np.round(c)) <= tol) & GOOD[np.clip(np.round(c), 0, 299).astype(int)]
def codes(H, L):
    """heights -> character numbers; the low part (line ends 13 and 10) stands for 11.5, silence for 128"""
    l = np.median(L); return 128 + H * 116.5 / -l if l < -8 else None
def groups(c):
    g = [[c[0]]]
    for v in c[1:]:
        if abs(v - np.mean(g[-1])) <= .7: g[-1].append(v)
        else: g.append([v])
    return [(float(np.median(x)), len(x)) for x in g]
def read(H, L):
    c = codes(H, L)
    if c is None or len(c) < 12 or c.min() < -20 or c.max() > 280: return None
    f = fits(c).mean(); g = groups(c); big = [v for v, n in g if n >= max(1, np.median([m for _, m in g]) / 3)]; kinds = len({round(v) for v in big}); back = any(round(a) == round(b) for i, a in enumerate(big) for b in big[i + 2:]); r = np.array([fits(rng.uniform(32, 123, max(1, kinds))).mean() >= .9 for _ in range(1000)]).mean()
    return f, kinds, back, r, "".join(chr(round(v)) if 32 <= round(v) < 127 else "?" for v in big)
ok = lambda q: q is not None and q[0] >= .9 and q[1] >= 2 and q[2] and q[3] <= .05
def table(d):
    T = collections.defaultdict(list)
    for f in sorted(glob.glob(str(pathlib.Path(d) / "pulses*.tsv"))):
        for l in open(f):
            n, ch, t, sg, m, w, k, fh, fl, H, L, pl = l.rstrip("\n").split("\t"); T[n, int(ch), int(sg)].append((int(t), float(m), float(w), np.array(H.split(","), float), np.array(L.split(","), float)))
    return T
def plants(W, n=60):
    words = "LIST HOLD STABILITORY SEQUENCE CIRCLE NODE WAIT LETTER 1848 Hold Line Gate".split(); W = pathlib.Path(W); W.mkdir(parents=True, exist_ok=True); good = 0; miss = collections.Counter()
    for i in range(n):
        w = words[i % len(words)]; sp = float(np.exp(rng.uniform(np.log(.006), np.log(.06)))); rep = int(rng.choice([1, 3, 10])); a = rng.uniform(.3, 1); t = "".join(c * rep for c in w) * 40; k = int(4.0 / sp) + 2; t = t[:k * 2]; v = np.array([x for c in t for x in (ord(c), 13, 10)], float); x = ((v - 128) / 128 * a)[np.minimum((np.arange(int(len(v) * sp / 3 * s.R)) / s.R / (sp / 3)).astype(int), len(v) - 1)]; x = np.concatenate([np.zeros(2000), x, np.zeros(s.N)]).astype("<f4"); st = np.stack([x, x], 1).tobytes(); e = ("m4a", "aac") if i % 2 else ("ogg", "libvorbis"); f = W / ("p%d.%s" % (i, e[0]))
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(s.R), "-ac", "2", "-i", "-", "-c:a", e[1], "-b:a", "128k", str(f)], input=st); hit = False; got = None
        for _, X in s.stream(f):
            for sg in (1, -1):
                q = s.pulse_test(sg * (X[:, 0] * 128).astype("f4"))
                if q: r = read(q[5], q[6]); got = got or r; hit |= ok(r) and w in (r[4] * 2 if rep > 1 else "".join(chr(int(round(z))) if 0 < z < 300 else "?" for z in codes(q[5], q[6])))
        good += hit
        if not hit: miss["spacing %s ms, %s" % ("under 12" if sp < .012 else "12 to 25" if sp < .025 else "over 25", e[1])] += 1
    print("control: planted texts read: %d of %d; missed: %s" % (good, n, dict(miss)))
if __name__ == "__main__":
    T = table(sys.argv[1]); print("sounds with regular flat pulses, by side: %d" % len({k[:2] for k in T}))
    for (n, ch, sg), v in sorted(T.items()):
        v.sort(key=lambda z: z[0]); H = np.concatenate([z[3] for z in v]); L = np.concatenate([z[4] for z in v]); q = read(H, L)
        print("%-24s side %d, %s part low: %d stretches from %d s, spacing %.2f to %.2f ms, %d pulses, low part %.0f, high %.0f to %.0f -> %s" % (n[:24], ch, "upright, lower" if sg > 0 else "turned over, upper", len(v), v[0][0], min(z[1] for z in v) / s.R * 1e3, max(z[1] for z in v) / s.R * 1e3, len(H), sg * np.median(L), sg * H.min(), sg * H.max(), "no scale (low part above or near silence)" if q is None else "%.0f%% on characters, %d heights, returns %s, chance %.3f, %s: %s" % (100 * q[0], q[1], q[2], q[3], "TEXT" if ok(q) else "not a text", repr(q[4][:60]))))
    plants(sys.argv[2])
