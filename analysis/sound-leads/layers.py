"""Question 3: SQEN, RESQEN, WINGSET, LANYARD as sums of two overloaded sounds.   PY -B layers.py WORK > layers.txt"""
import subprocess, sys, numpy as np
from pathlib import Path
from scipy.ndimage import median_filter
P = Path(__file__).resolve().parents[2]; SC = P / "one-offs/second-channel"; W = Path(sys.argv[1]); H = Path(__file__).resolve().parent; S = 44100
def dec(f, ch=1, *a): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *a, "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(S), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, ch).astype("f8")
def flat(x, k=.03): d = np.abs(np.diff(x)); return np.r_[False, (d[1:] < k) & (d[:-1] < k), False]
def pairs(x, w=2205):               # windows of 0.05 s that rest at two heights -> (place, low, high)
    f = flat(x); o = []
    for i in range(0, len(x) - w, w):
        q = x[i:i + w][f[i:i + w]]
        if len(q) < .5 * w or np.ptp(q) < .4: continue
        m = (q.min() + q.max()) / 2; a, b = q[q < m], q[q >= m]
        if min(len(a), len(b)) < .05 * w: continue
        A, B = np.median(a), np.median(b); near = (np.abs(q - np.where(q < m, A, B)) < .12).mean()
        if near > .85: o.append((i, A, B))
    return np.array(o)
def direct(x, u):                   # changes between -2u and 2u: straight through or with a rest of 6 samples at 0
    s = np.where(x > u, 1, np.where(x < -u, -1, 0)); e = np.r_[0, np.flatnonzero(np.diff(s)) + 1, len(s)]; r = [(s[a], b - a) for a, b in zip(e, e[1:]) if b - a >= 6]; q = [r[0][0]] if r else []
    for v, _ in r[1:]:
        if v != q[-1]: q.append(v)
    d = sum(abs(a - b) == 2 for a, b in zip(q, q[1:])); via = sum(a * c == -1 and b == 0 for a, b, c in zip(q, q[1:], q[2:])); p = [(s == v).mean() for v in (-1, 0, 1)]; return d, via, p
def jumps(x, a):                    # single jumps of 2a within 3 samples: +1, -1 at the place, else 0
    d = x[4:] - x[:-4]; j = np.zeros(len(x), int); c = np.flatnonzero((np.abs(d) > 1.55 * a) & (np.abs(d) < 2.45 * a)); g = np.split(c, np.flatnonzero(np.diff(c) > 1) + 1) if len(c) else []
    for k in g: i = k[np.abs(d[k]).argmax()]; j[i + 2] = int(np.sign(d[i]))
    return j
def walk(j): i = np.where(j != 0, np.arange(len(j)), 0); np.maximum.accumulate(i, out=i); return j[i]
def contradict(x, A, a, far, m=.08): ok = far & (A != 0); y = x * A; return ((y < -m) | (y > 2 * a + m))[ok].mean() if ok.any() else np.nan
def study(name, x, a=.475, ref=False):
    print("==", name, "%.1f s, at rest %.2f" % (len(x) / S, flat(x).mean())); p = pairs(x)
    if len(p):
        st, mid = p[:, 2] - p[:, 1], (p[:, 1] + p[:, 2]) / 2; m = np.abs(st - 2 * a) < .05; print("  (1) windows of 0.05 s with two heights: %d of %d; step within 0.05 of %.2f: %.2f; steps, tenths of them: %s; middles: %s" % (len(p), len(x) // 2205, 2 * a, m.mean(), np.percentile(st, (10, 25, 50, 75, 90)).round(2).tolist(), np.percentile(mid[m], (5, 25, 50, 75, 95)).round(2).tolist() if m.any() else "-"))
        if m.sum() > 50: q = np.abs(mid[m]) ; print("      step where the middle is under 0.1, 0.1 to 0.4, over 0.4 from 0: %s (windows %s)" % ([round(float(np.median(st[m][k])), 3) if k.any() else None for k in (q < .1, (q >= .1) & (q <= .4), q > .4)], [int(k.sum()) for k in (q < .1, (q >= .1) & (q <= .4), q > .4)]))
    n = S // 2; D = V = 0
    for i in range(0, len(x) - n, n):
        d, v, pr = direct(x[i:i + n], a)
        if pr[0] > .08 and pr[2] > .08: D += d; V += v
    print("  (2) half seconds with both -0.95 and 0.95: direct changes %d, with a rest at 0 %d, direct share %s" % (D, V, round(D / (D + V), 3) if D + V else "-"))
    j = jumps(x, a); A = walk(j); jb = np.flatnonzero(j); far = np.ones(len(x), bool)
    for k in range(-6, 7): far[np.clip(jb + k, 0, len(x) - 1)] = False
    far &= np.abs(x) > .02 if ref else True; print("  jumps of 2a: %d; two of the same direction in a row (both sounds jump, or one was missed): %.3f, by chance 0.5" % (len(jb), (j[jb][1:] == j[jb][:-1]).mean() if len(jb) > 1 else 0))
    w = S // 4; k = len(x) // w; bad = np.array([contradict(x[i * w:(i + 1) * w], A[i * w:(i + 1) * w], a, far[i * w:(i + 1) * w]) for i in range(k)]); nj = np.array([(j[i * w:(i + 1) * w] != 0).sum() for i in range(k)]); same = np.array([sum(np.diff(j[i * w:(i + 1) * w][j[i * w:(i + 1) * w] != 0]) == 0) for i in range(k)]); good = (nj >= 5) & (same <= .03 * nj); sel = np.repeat(good, w); y = x[:k * w]; B = A[:k * w]; F = far[:k * w]
    wr = lambda s: contradict(y[sel], np.roll(B, s)[sel], a, F[sel]); print("  (3) quarters with one jumping sound: %d of %d (%.1f s); contradictions %.2f%% of %d samples; A moved by 1,000 samples %.1f%%, by -1,000 %.1f%%" % (good.sum(), k, good.sum() / 4, 100 * wr(0), (F & sel).sum(), 100 * wr(1000), 100 * wr(-1000)) if good.any() else "  (3) no quarter with one jumping sound"); al = contradict(x, A, a, far); print("      all samples: %.1f%%" % (100 * al)); return A, x - a * A, good, w
if __name__ == "__main__":
    import glob
    I = {"SQEN": SC / "SQEN.mp4", "RESQEN": SC / "RESQEN-GG5xjCIIaEE.webm", "WINGSET": SC / "WINGSET-AFsdkATR-Jk.webm", "LANYARD": SC / "♐LANYARD-s-H9-8YWU9c.mp4"}
    for n, f in I.items():
        x = dec(f)[:, 0]; A, B, good, w = study(n, x); e = np.flatnonzero(np.diff(np.r_[0, good.astype(int), 0])); r = sorted(((b - a) / 4, a / 4) for a, b in zip(e[::2], e[1::2]))[::-1][:6]; print("  (4) longest stretches with one jumping sound (length, start in s):", r)
        if not good.any(): continue
        sel = np.repeat(good, w); b = B[:len(sel)].copy(); q = median_filter(b, 15); X = [np.abs(np.fft.rfft(q[int(s * S):int((s + l) * S)] - q[int(s * S):int((s + l) * S)].mean())) ** 2 for l, s in r[:3] if l >= .5]; fr = [np.fft.rfftfreq(int((s + l) * S) - int(s * S), 1 / S) for l, s in r[:3] if l >= .5]
        for Y, f_ in zip(X, fr): print("      power of B: under 20 Hz %.2f, 20-200 %.2f, 200-1,000 %.2f, over 1,000 %.2f" % tuple(Y[(f_ >= u) & (f_ < v)].sum() / Y.sum() for u, v in ((0, 20), (20, 200), (200, 1000), (1000, 3e4))))
        l, s = r[0]
        if l >= 1:
            i = slice(int(s * S), int((s + min(l, 12)) * S)); sil = np.zeros(S // 2); from scipy.signal import butter, sosfiltfilt; hp = butter(2, 20, "high", fs=S, output="sos"); g = lambda z: .3 * sosfiltfilt(hp, z); out = np.r_[g(x[i]), sil, g(.475 * A[i]), sil, g(q[i])]; (W / "o.f32").write_bytes(out.astype("<f4").tobytes()); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / "o.f32"), "-b:a", "128k", str(H / f"{n.lower()}-as-it-is-then-both-parts.mp3")], stdin=subprocess.DEVNULL); print("      saved: from %.2f s, %.1f s: as it is, the jumping sound, the rest" % (s, min(l, 12)))
    print("\nCOMPARISONS"); f = P / "sources/web-finds/youtube-reuploads/UY7M225eQ8A.mp4"; st = dec(f, 2); one = [q for q in glob.glob(str(P / "**/*REVI*.mp4"), recursive=True) if "/garble/" not in q]
    study("one channel of REVI (single overloaded sound)", st[:, 0] * .95 / np.percentile(np.abs(st[:, 0]), 95)); m = .475 * (st[:, 0] + st[:, 1]) / np.percentile(np.abs(st), 95); study("REVI, both channels added (known sum)", m); study("JALVINSACH, 1,000 to 1,060 s (known sum)", dec(next(SC.glob("JALV*")), 1, "-ss", "1000", "-t", "60")[:, 0]); study("BRING, 60 s (single)", dec(next(SC.glob("*BRING*.webm")), 1, "-ss", "60", "-t", "60")[:, 0])
