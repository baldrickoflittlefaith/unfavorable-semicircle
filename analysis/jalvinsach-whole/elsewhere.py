"4: the 700 marks as a mask with a shift of its own in each row, in all other pictures.   PY -B analysis/jalvinsach-whole/elsewhere.py > .../elsewhere.txt"
import sys, glob, os; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
g = np.random.default_rng(21); NS = 100; M = np.stack([H] + [runs_shuffled(H, g) for _ in range(NS)]).astype(np.float32)
def runmed(b, n=20):
    "b: rows x marks. Highest middle value of any stretch of n rows (half overlapping)"
    n = min(n, len(b)); return np.max([np.median(b[a:a + n], 0) for a in range(0, len(b) - n + 1, max(1, n // 2))], 0)
def picture(a):
    "a: rows x width, lit or not, nan where unknown. Highest over the ways of reading, for H and each shuffle"
    ok = ~np.isnan(a); x = np.where(ok, a, 0).astype(np.float32); W = a.shape[1]; n = x.sum(1); u = ok.sum(1); go = (n >= 12) & (n <= u - 12) & (u >= 60); out = np.zeros((2, NS + 1))
    if go.sum() < 10: return None
    x, n, okf, u = x[go], n[go], ok[go].astype(np.float32), u[go]; i = (np.arange(W)[:, None] - np.arange(700)[None]) % 700; q = (n / u)[:, None]
    for back in (0, 1):
        lo, hi = [], []
        for m in M:
            m = m[::-1] if back else m; T = m[i]; w = okf @ T if not okf.all() else np.broadcast_to(T.sum(0), (len(x), 700)); z = (x @ T - q * w) / np.sqrt(np.maximum(q * (1 - q) * w * (1 - w / u[:, None]), .5)); lo.append(-z.min(1)); hi.append(z.max(1))
        out[back] = np.maximum(runmed(np.array(lo).T), runmed(np.array(hi).T))
    return out.max(0)
def line(n, r, rows=""): print(f"{n}: H {r[0]:.2f}, 100 shuffles at most {r[1:].max():.2f}, middle {np.median(r[1:]):.2f}, as high {int((r[1:] >= r[0]).sum())}{'   FOUND' if r[0] > 1.1 * r[1:].max() else ''} {rows}", flush=True)
Z = np.load("analysis/shared-sources/set.npz"); D = {}
for k in Z.files:
    if k.startswith("JALVINSACH"): continue
    a = Z[k].astype(np.float32); a = a[1:-1] if k in ("HARVEST", "DEPTH") else a; m = a.max(2); m[a[..., 0] < 0] = np.nan; D[k] = m
D["FOLD 4000"] = None; f = np.fromfile(O + "fold.rgb", np.uint8).reshape(-1, 3).max(1).astype(np.float32); D.pop("FOLD 4000")
for w in (512, 700, 1000): D[f"FOLD in rows of {w}"] = f[:len(f) // w * w].reshape(-1, w)
if os.path.exists(O + "limit.rgb"): pass
print("KNOWN CASE"); j = J[1:].max(2).astype(np.float32); line("JALVINSACH", picture((j > 50).astype(np.float32)))
print("PLANTED: H over HARVEST's own interior, a new shift in each row, in 44 rows"); hv = HV[1:-1].max(2)
for t in (12, 128):
    x = (hv > t).astype(np.float32); y = x.copy()
    for r in range(330, 374): y[r][np.roll(H, g.integers(700)) == 1] = 0
    line(f"HARVEST with mask, over {t}", picture(y))
print("TRUE OR TRIED WIDTHS"); R = []
for k in sorted(D, key=lambda k: (not k.startswith(("HARVEST", "BROTHER", "RAPID", "FOLD")), k)):
    m = D[k]; done = set()
    for t in (12, 128, float(np.nanmedian(m))):
        x = np.where(np.isnan(m), np.nan, m > t).astype(np.float32)
        if t in done or min(np.nanmean(x), 1 - np.nanmean(x)) < .01: continue
        done.add(t); r = picture(x)
        if r is not None: R.append((k, t, r)); line(f"{k} {m.shape[1]} x {m.shape[0]}, over {t:.0f}", r)
print("   pictures and levels:", len(R), "; H above all its shuffles in", sum(r[0] > r[1:].max() for *_, r in R), "(by chance", round(len(R) / 101, 1), "), over them by a tenth in", sum(r[0] > 1.1 * r[1:].max() for *_, r in R))
print("EVERY SAVED COLOUR FILE as one line of frames, best place in each 1,000 and each 700 frames"); N = 1 << 17; C = np.conj(np.fft.rfft(M, N)); C2 = np.conj(np.fft.rfft(M[:, ::-1], N)); O1 = np.conj(np.fft.rfft(np.ones(700), N)); p = H.mean(); R = []
for f in sorted(glob.glob("viewer/composites/**/*.rgb", recursive=True)):
    if "jalvinsach" in f: continue
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3); c = HV[1:-1].reshape(-1, 3) if "harvest" in f else c
    if len(c) < 3000: continue
    m = c.max(1); best = np.zeros(NS + 1)
    for t in (12, 128):
        x = (m > t).astype(np.float32)
        if min(x.mean(), 1 - x.mean()) < .01: continue
        B = {(d, s, w): [] for d in (0, 1) for s in (0, 1) for w in (700, 1000)}
        for i in range(0, len(x) - 1699, 126000):
            s = x[i:i + N - 1]; L = min(len(s) - 699, 126000); F = np.fft.rfft(s, N); k = np.fft.irfft(F * O1, N)[:L].round(); ok = (k >= 20) & (k <= 680); d = np.sqrt(np.maximum(k * (1 - k / 700), 1) * p * (1 - p) * 700 / 699)
            for dr, CC in ((0, C), (1, C2)):
                z = np.concatenate([(np.fft.irfft(F * CC[a:a + 26], N)[:, :L] - k * p) / d * ok for a in range(0, NS + 1, 26)]).astype(np.float32)
                for w in (700, 1000):
                    q = z[:, :L // w * w].reshape(NS + 1, -1, w)
                    if q.shape[1]: B[dr, 0, w].append(-q.min(2).T); B[dr, 1, w].append(q.max(2).T)
        for v in B.values():
            if v: best = np.maximum(best, runmed(np.concatenate(v)))
    if best.any(): R.append((f.split("composites/")[1], best))
R.sort(key=lambda r: -(r[1][0] / r[1][1:].max()))
for n, r in R[:8]: line(n, r)
print("   files:", len(R), "; H above all its shuffles in", sum(r[0] > r[1:].max() for _, r in R), "(by chance", round(len(R) / 101, 1), "), over them by a tenth in", sum(r[0] > 1.1 * r[1:].max() for _, r in R)); [line(n, r) for n, r in R if "slim" in n.lower()]
