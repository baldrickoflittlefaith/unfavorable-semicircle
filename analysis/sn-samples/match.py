"""match.py AA BB part of [control] : every example of series AA, slowed 1.01 to 9.05 times, against all examples of series BB (or, with "control", against
the same length of other series' soundtracks). Writes match-AA-BB.partN.tsv: example, speed, semitones, score, plain score, place, score 1% off (higher of the two), backwards."""
from engine import *
from fast import Lib, score_fast
import time, random, engine; engine.RT2 = 2.5                   # finer time grid for the final scores
LIM = {"BE": 14000., "BR": 2300.}
def examples(s): 
    r = []
    for l in open(f"{H}/chosen-{s}.tsv"): a = l.split("\t"); t, l, d, fA = map(float, a[3:]); fA = min(fA, 6000.); r.append((int(a[0]), a[1], "LR".index(a[2]), t, l, min(l - .024, 400 / fA), fA))
    return r
def library(s):
    """All examples end to end, 50 ms apart. Returns the wave and (start in it, series soundtrack, side, time there)."""
    ps, w, n, sr = [], [], 0, SR[s]; gap = np.zeros(sr // 20, np.int16)
    for i, k, c, t, l, d, fA in examples(s): l = min(l, 1.); y = np.asarray(load(k)[int(t * sr):int((t + l) * sr), c]); w.append((n / sr, k, c, t)); ps += [y, gap]; n += len(y) + len(gap)
    return np.concatenate(ps), w
def others(s, secs):
    """Comparison: as many seconds from soundtracks of other series, 20 s each, drawn with seed 1."""
    R = random.Random(1); it = [a for a in (l.rstrip("\n").split("\t") for l in open(P + "/analysis/sound-files/items.tsv")) if float(a[3]) > 60 and os.path.exists(P + "/" + a[6]) and not any(z in a[5].upper() for z in ("BELT", "⊕"))]; R.shuffle(it); ps, w, n, sr = [], [], 0, SR[s]; 
    for a in it:
        if n >= secs * sr: break
        t = R.uniform(0, min(float(a[3]), 1800) - 21); b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-i", P + "/" + a[6], "-t", "20", "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout; y = np.frombuffer(b[:len(b) // 4 * 4], np.float32)
        if len(y) < 15 * sr or np.sqrt((y ** 2).mean()) < .003: continue
        w.append((n / sr, a[5], 0, t)); ps.append((y * 32000).clip(-32767, 32767).astype(np.int16)); n += len(y)
    return np.concatenate(ps), w
def where(w, p): i = max(0, np.searchsorted([a[0] for a in w], p + .002) - 1); return w[i][1], "LR"[w[i][2]], w[i][3] + p - w[i][0]
def one(x, sr, t, d, fA, F, lim, lo=1.015, hi=9.05, tops=6):
    """Best places at every speed. Returns rows of (q, score, plain, place, 1% off, backwards)."""
    step = .7 / (fA * d); qs = grid(lo, hi, step); B = F.T; T0 = template(x, sr, t, d, fA); res = np.zeros((len(qs), 2))
    def at(q, **k): return score(T0, q, fA, B, **k) if fA / q <= lim else score(template(x, sr, t, d, lim * q), q, lim * q, B, **k)
    for i, q in enumerate(qs):
        if min(fA, lim * q) * d < 120: continue
        res[i] = score_fast(T0, q, fA, F) if fA / q <= lim else score_fast(template(x, sr, t, d, lim * q), q, lim * q, F)
    res = np.nan_to_num(res); o = res[:, 0].copy(); out = []; p0 = 0.; Y = F.y
    for _ in range(tops):
        i = int(o.argmax()); q, (s, p) = qs[i], res[i]; o[abs(np.log(qs / q)) < .01] = -1
        if s <= 0: break
        if s > .33:                                                    # finer, only around the place found
            sr2 = B.sr; p0 = max(0., p - .3); Bl = cut(Y, sr2, p0, p + q * d + .3)
            def at(q, B=Bl, **k): return score(T0, q, fA, B, **k) if fA / q <= lim else score(template(x, sr, t, d, lim * q), q, lim * q, B, **k)
            b = (0, 0, q)
            for z in np.linspace(-step, step, 13):
                r, rt = at(q * np.exp(z)); r = np.nan_to_num(r); j = int(r.argmax())
                if q * np.exp(z) > 1.011: b = max(b, (float(r[j]), j / rt, q * np.exp(z)))
            s, p, q = b
        def near(z): r, rt = at(q * z); j = int(p * rt); w = int(.02 * q * d * rt) + 2; r = r[max(0, j - w):j + w + 1]; return float(r.max()) if len(r) else 0.
        off = bk = pl = 0.
        if s > .33: r, rt = at(q, eq=False); j = int(p * rt); pl = float(r[max(0, j - 2):j + 3].max()); off = max(near(.99), near(1.01)); bk = float(at(q, rev=True)[0].max())
        out.append((q, float(s), pl, p, off, bk))
        if s > .33 or p0: out[-1] = out[-1][:3] + (p + p0,) + out[-1][4:]
        p0 = 0.
    return out
if __name__ == "__main__":
    a, b, part, of = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); ctl = len(sys.argv) > 5; y, w = library(b)
    if ctl: y, w = others(b, len(y) / SR[b])
    B = Lib(y, SR[b], LIM[b]); B.y = y; ex = examples(a); random.Random(1).shuffle(ex); ex = ex[part::of]; t0 = time.time(); print("library %.0f s," % (len(y) / SR[b]), len(ex), "examples", flush=True)
    ex = ex[:int(os.environ.get("N", 100))]
    f = open(f"{W}/match-{a}-{b}{'-control' if ctl else ''}.part{part}.tsv", "w")
    for n, (i, k, c, t, l, d, fA) in enumerate(ex):
        x = load(k)[:, c]; T = template(x, SR[a], t + .012, d, fA); u = score(T, 1.01, fA, cut(x, SR[a], max(0, t - .1), t + l + .1))[0].max()
        for q, s, pl, p, off, bk in one(x, SR[a], t + .012, d, fA, B, LIM[b]):
            kk, cc, tt = where(w, p); f.write(f"{i}\t{k}\t{'LR'[c]}\t{t+.012:.3f}\t{d:.3f}\t{fA:.0f}\t{u:.2f}\t{q:.4f}\t{12*np.log2(q):.2f}\t{s:.3f}\t{pl:.3f}\t{kk}\t{cc}\t{tt:.3f}\t{off:.2f}\t{bk:.2f}\n")
        f.flush()
        if n % 25 == 0: print(n, "%.0f s" % (time.time() - t0), flush=True)
