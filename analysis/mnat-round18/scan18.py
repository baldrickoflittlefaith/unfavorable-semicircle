"""scan18.py OUTDIR k n [name part]: tests A1 and A3. One pass over every k-th of n soundtracks in stretches of 4 s, each side by itself: regular flat pulses, and the distance at which rows agree. Marks in CHECKS.txt."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, csv, subprocess, pathlib, resource, numpy as np, numba as nb, scipy.fft as sf
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); P = pathlib.Path(__file__).resolve().parents[2]; R = 44100; N = 4 * R; MAXL = 80000
SKIP = ("TW ", "♐CAB", "♐EL", "♐RIA", "♐LEE", "♐NIL", "CLIP")
def items():
    rows = [r for r in csv.reader(open(P / "analysis/short-text/inputs.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE)]
    return [(r[5], P / r[6]) for r in rows if not r[5].startswith(SKIP) and (P / r[6]).exists()]
@nb.njit(cache=True)
def pulses(x, th, least):
    """starts and ends of the stretches over th that last at least `least` samples; shorter breaks are bridged"""
    s = []; e = []; n = len(x); i = 0
    while i < n:
        if x[i] < th: i += 1; continue
        a = i
        while i < n and x[i] >= th: i += 1
        if s and a - e[-1] < 20: e[-1] = i
        else: s.append(a); e.append(i)
    k = [j for j in range(len(s)) if e[j] - s[j] >= least]
    return np.array([s[j] for j in k]), np.array([e[j] for j in k])
def pulse_test(x):
    """x in levels of 1/128; None or (spacing, width, n, flat high, flat low, heights, lows, places)"""
    lo, hi = np.percentile(x[::8], (10, 90))
    if hi - lo < 12: return None
    s, e = pulses(x, (lo + hi) / 2, 88)
    if len(s) < 8 or len(s) > N / 200: return None
    if s[0] == 0: s, e = s[1:], e[1:]
    d = np.diff(s); m = np.median(d); ok = np.abs(d - m) < .04 * m
    if ok.sum() < 7 or ok.mean() < .8: return None
    w = np.median(e - s); g = m - w
    if w < 88 or g < 88: return None
    H, L, fh, fl, pl = [], [], [], [], []
    for a, b in zip(s, e):
        if abs(b - a - w) > .15 * m or b + g > len(x): continue
        q = x[int(a + .3 * w):int(a + .7 * w)]; z = x[int(b + .3 * g):int(b + .7 * g)]
        if len(q) < 10 or len(z) < 10: continue
        H.append(q.mean()); L.append(z.mean()); fh.append(q.std()); fl.append(z.std()); pl.append(a)
    if len(H) < 8 or np.median(fh) > 3 or np.median(fl) > 3: return None
    return m, w, len(H), float(np.median(fh)), float(np.median(fl)), np.array(H), np.array(L), np.array(pl)
def rows_test(x):
    y = x - x.mean()
    if y.std() < .2: return None
    F = sf.rfft(y, 1 << 18, workers=1); a = sf.irfft(F.real ** 2 + F.imag ** 2, 1 << 18, workers=1)[:MAXL + 1]; c = np.concatenate([[0], np.cumsum(y.astype("f8") ** 2)]); k = np.arange(MAXL + 1); r = a / np.sqrt(c[N - k] * (c[N] - c[k]) + 1e-9)
    b = r[64:20001].copy(); f = np.flatnonzero(r[:20001] < .3)
    if not len(f): return None
    b[:max(0, f[0] - 64)] = -1; i = int(b.argmax()) + 64; v = float(r[i]); m = min(8, MAXL // i)
    if v < .5 or m < 2: return None
    return i, v, float(r[2 * i - 2:2 * i + 3].max()), float(r[m * i - 8:m * i + 9].max()), m
def stream(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL); i = 0
    while True:
        b = p.stdout.read(N * 8)
        if len(b) < N * 8: break
        yield i * 4, np.frombuffer(b, "<f4").reshape(-1, 2); i += 1
    p.stdout.close(); p.wait()
def run(name, f, fp, fr):
    n = 0; np_, nr = 0, 0
    for t, X in stream(f):
        if t > 3600 and (t // 4) % 3: continue
        n += 1; same = np.array_equal(X[:, 0], X[:, 1])
        for ch in (0,) if same else (0, 1):
            x = (X[:, ch] * 128).astype("f4")
            if x.std() < .2: continue
            for sign in (1, -1):
                q = pulse_test(sign * x)
                if q: np_ += 1; fp.write("%s\t%d\t%d\t%d\t%.1f\t%.1f\t%d\t%.2f\t%.2f\t%s\t%s\t%s\n" % (name, ch, t, sign, *q[:5], ",".join("%.2f" % v for v in q[5]), ",".join("%.2f" % v for v in q[6]), ",".join(map(str, q[7]))))
            q = rows_test(x)
            if q: nr += 1; fr.write("%s\t%d\t%d\t%d\t%.3f\t%.3f\t%.3f\t%d\n" % (name, ch, t, *q))
    fp.flush(); fr.flush(); print("%s\t%d stretches\tpulses %d\trows %d" % (name, n, np_, nr), flush=True)
if __name__ == "__main__":
    O = pathlib.Path(sys.argv[1]); k, n = int(sys.argv[2]), int(sys.argv[3]); O.mkdir(parents=True, exist_ok=True); I = items()
    if len(sys.argv) > 4: I = [i for i in I if sys.argv[4] in i[0]]
    with open(O / f"pulses{k}.tsv", "w") as fp, open(O / f"rows{k}.tsv", "w") as fr:
        for name, f in I[k::n]: run(name, f, fp, fr)
