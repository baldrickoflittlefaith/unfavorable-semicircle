"""Question 1: do the distances between exact returns share a beat?   PY -B music.py WORK FILE... > music.txt      (FILE = five real files as controls)"""
from common import *
S = np.arange(200, 44101)
def even(d): d = np.asarray(d, "f8"); return np.abs(np.array([np.exp(2j * np.pi * d / s).mean() for s in S]))
def line(n, b):
    r = returns(b); d = np.unique([j - i for _, _, i, j in r]); d = d[np.r_[True, np.diff(d) >= 3]] if len(d) else d; q = b[1:] != b[:-1]
    t = np.mean([(b[i:i + m - 3] == b[i + 3:i + m]).mean() for _, m, i, j in r]) if r else 0; dens = np.median([c / m for c, m, i, j in r]) if r else 0
    head = "%-34s %4.1f%% high, %5d changes; exact returns %4d, different distances %4d; median changes a value in them %.3f; same side 3 values on %.2f" % (n, 100 * b.mean(), q.sum(), len(r), len(d), dens, t)
    if len(d) < 4: print(head, "; too few distances", d.tolist(), flush=True); return
    if len(d) > 400: d = d[np.linspace(0, len(d) - 1, 400).astype(int)]
    e = even(d); g = np.random.default_rng(1); big = S >= 2000; c = np.array([(lambda z: (z.max(), z[big].max()))(even(g.uniform(d.min(), d.max(), len(d)))) for _ in range(200)]); i = int(np.argmax(e)); k = np.flatnonzero(big)[e[big].argmax()]
    print(head + "\n      best step %d: %.3f; best step of 2,000 or more %d: %.3f; chance: 95%% limit %.3f (all steps) %.3f (2,000 or more), 200 draws, highest %.3f and %.3f -> %s" % (S[i], e[i], S[k], e[k], *np.quantile(c, .95, axis=0), *c.max(0), "MUSIC" if e[k] > c[:, 1].max() else "no beat" if e[i] < np.quantile(c[:, 0], .95) else "between"), "| shortest distances", d[:8].tolist(), flush=True); return
line("DIAGONAL", diagonal())
SC = P / "one-offs/second-channel"; src = [dec(SC / f, 44100, 1, "-ss", str(s), "-t", "4")[0].astype("f8") for f, s in (("SQEN.mp4", 5), ("WINGSET-AFsdkATR-Jk.webm", 20), ("♐LANYARD-s-H9-8YWU9c.mp4", 10), ("LOVE-y7FTAXLzWzg.webm", 40))]; g = np.random.default_rng(7)
for z, bpm in enumerate((96, 120, 133, 150, 174)):      # music of repeated samples
    st = round(44100 * 60 / bpm / 4); kit = []
    for k in range(6): a = src[k % 4]; o = int(g.integers(0, len(a) - 12000)); l = int(g.integers(2500, 11000)); w = a[o:o + l] / (a[o:o + l].std() + 1e-9) * np.exp(-np.arange(l) / l * 4); kit.append(w if k < 4 else np.diff(g.normal(size=l + 1)) * np.exp(-np.arange(l) / 900))
    m = np.zeros(N + 20000); pat = g.integers(0, 6, (2, 8))
    for k in range(N // st + 1):
        for lane in range(2 + z % 2):
            if g.random() < .8: w = kit[pat[lane % 2, k % 8] if g.random() < .85 else int(g.integers(0, 6))]; m[k * st:k * st + len(w)] += w * (.5 + .5 * lane)
    line("made music, %d beats, step %d" % (bpm, st), treat(m[:N]))
for n, f, s in (("⊕BELT 15, loops", None, 0),):
    f = next((P / "stabilitory-newing-BELT").rglob("*15*"), None)
    if f: line(n, treat(dec(f, 44100, 1, "-ss", "300", "-t", "3.82")[0]))
for f in sys.argv[2:]: v = np.fromfile(f, "u1"); a = max(0, len(v) // 3 - N // 2); line("file " + Path(f).suffix + " " + str(len(v)), treat(v[a:a + N]))
