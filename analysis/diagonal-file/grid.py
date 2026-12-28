"""Question 1, second mark: do the distances between exact returns lie ON multiples of one step?   PY -B grid.py WORK FILES.tsv > grid.txt"""
from common import *
from stats import values, cut
S = np.arange(2000, 44100, .1)
def best(d):
    n = np.zeros(len(S), int)
    for x in d: q = x / S; k = np.round(q); n += (np.abs(q - k) * S <= 3) & (k >= 1)
    i = int(n.argmax()); return n[i] / len(d), S[i]
def line(name, b):
    r = returns(b); d = np.unique([j - i for _, _, i, j in r if j - i >= 1000]); d = d[np.r_[True, np.diff(d) >= 3]] if len(d) else d
    if len(d) < 5: return None
    if len(d) > 60: d = np.sort(np.random.default_rng(2).choice(d, 60, replace=False))
    g = np.random.default_rng(1); s, st = best(d); c = [best(g.integers(1000, d.max() + 1, len(d)))[0] for _ in range(100)]; v = "MUSIC" if s >= .5 and s > max(c) else "FILE" if s <= max(c) else "between"; print("%-34s %3d distances; on the grid %.2f at step %.1f; chance: middle %.2f, highest %.2f -> %s" % (name, len(d), s, st, np.median(c), max(c), v), flush=True); return v
if __name__ == "__main__":
    line("DIAGONAL", diagonal()); SC = P / "one-offs/second-channel"; src = [dec(SC / f, 44100, 1, "-ss", str(s), "-t", "4")[0].astype("f8") for f, s in (("SQEN.mp4", 5), ("WINGSET-AFsdkATR-Jk.webm", 20), ("♐LANYARD-s-H9-8YWU9c.mp4", 10), ("LOVE-y7FTAXLzWzg.webm", 40))]; g = np.random.default_rng(8)
    for z, bpm in enumerate((92.5, 107.6, 118, 128, 140.3, 171.1)):      # beats that are no whole number of values
        st = 44100 * 60 / bpm / 4; kit = []
        for k in range(6): a = src[k % 4]; o = int(g.integers(0, len(a) - 12000)); l = int(g.integers(2500, 9000)); w = a[o:o + l] / (a[o:o + l].std() + 1e-9) * np.exp(-np.arange(l) / l * 4); kit.append(w if k < 4 else np.diff(g.normal(size=l + 1)) * np.exp(-np.arange(l) / 900))
        m = np.zeros(N + 20000); pat = g.integers(0, 6, (2, 8))
        for k in range(int(N // st) + 1):
            for lane in range(2 + z % 2):
                if g.random() < .8: w = kit[pat[lane % 2, k % 8] if g.random() < .85 else int(g.integers(0, 6))]; p = round(k * st); m[p:p + len(w)] += w * (.5 + .5 * lane)
        line("made music, %.1f beats, step %.1f" % (bpm, st), treat(m[:N]))
    L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; done = []
    for num in g.permutation(len(L)):
        kind, tag, size, path = L[num]; size = int(size)
        if size < N + 1000 or kind == "packed" or len(done) == 20: continue
        a = int(g.integers(0, size - N)); b = cut(np.asarray(np.memmap(path, "u1", "r")[a:a + N]))
        if abs(b.mean() - HIGH) > .05 or (b[1:] != b[:-1]).mean() > .3: continue
        v = line("file, %s, %d" % (kind, num), b)
        if v: done.append(v)
    print("files:", collections.Counter(done))
