"""C of CHECKS.txt: the recording in order against every soundtrack, speeds 1/8 to 8.  PYTHON (torch, graphics card) -B o_search.py > o_search.txt      reads WORK/feat of o_feat.py"""
from o_lib import *; import torch; from o_feat import bands; D = os.environ.get("DEV", "cuda"); D == "cuda" and torch.cuda.set_per_process_memory_fraction(.18); rng = np.random.default_rng(7)
Y = np.load(W/"best.npy").astype(float); K = np.load(W/"best_mark.npy"); RUN = [(0, 9), (12, 21), (35, 44), (60, 69), (85, 94)]; SP = 2**(np.arange(-144, 145)/48.); r = 8000
def clip(a, b): return Y[int(a*STEP+(16000 if a == 0 else 600)):int((b+1)*STEP-2000)]
from fractions import Fraction as Fr
def play(x, s, rate): q = Fr(rate/R/s).limit_denominator(1500); return resample_poly(x, q.numerator, q.denominator)
base = [resample_poly(clip(*u), 1, 1) for u in RUN]
def tmpl(x):
    """bands of the recording at normal speed, 100 a second in time, so it can be stretched"""
    from scipy.signal import resample_poly as rp; a = rp(x, 160, 882); F = np.lib.stride_tricks.sliding_window_view(a, 1600)[::80]; ED = 50*2**(np.arange(38+0)/6); f = np.fft.rfftfreq(4096, 1/8000); BM = np.stack([((f >= p) & (f < q))/max(1, ((f >= p) & (f < q)).sum()) for p, q in zip(ED, ED[1:])], 1); return 10*np.log10((np.abs(np.fft.rfft(F*np.hanning(1600), 4096))**2)@BM+1e-7)
TB = [tmpl(x) for x in base]; LO, HI = 6, 36                                      # bands from 100 to 3,200 Hz of the recording
def make(k, s, back):
    """(frames at 10 a second, 37) moved in pitch; which bands are filled"""
    t = TB[k]; n = int(len(t)/10/s); 
    c = np.r_[np.zeros((1, 37)), np.cumsum(t, 0)]; i = np.linspace(0, len(t), n+1); j = np.minimum(i.astype(int), len(t)-1); v = c[j]+(i-j)[:, None]*(c[j+1]-c[j]); w = max(1., len(t)/n); q = np.diff(v, axis=0)/np.diff(i)[:, None]; q = q[::-1] if back else q; sh = int(round(6*np.log2(s))); a, b = max(0, LO+sh), min(37, HI+sh); z = q[:, a-sh:b-sh]; return z-z.mean(0), a, b
OCT = [(0, 37), (0, 13), (9, 21), (17, 29), (25, 37)]
def sm(X): p = np.pad(X, [(0, 0)]*(X.ndim-2)+[(1, 1), (0, 0)], "edge"); return (p[..., :-2, :]+p[..., 1:-1, :]+p[..., 2:, :])/3
def prep(X): X = X.astype("f4"); return sm(X-X.mean(1, keepdims=True))
BANK = []                                                                          # one entry for each speed: the five runs forwards and backwards, cut to one length
for s in SP:
    g = [make(k, s, bk) for k in range(5) for bk in (0, 1)]; a, b = g[0][1:]; L = min(len(z) for z, _, _ in g)
    if L >= 25 and b-a >= 8:
        g = [(sm(z), a, b) for z, a, b in g]; t = np.stack([z[:L]-z[:L].mean(0) for z, _, _ in g]).transpose(0, 2, 1); BANK.append((float(s), torch.tensor(t.copy(), device=D, dtype=torch.float32), a, b))
print("templates", 10*len(BANK), flush=True)
@torch.no_grad()
def search(X):
    """X (sides, n, 37) -> per kind and direction the best (score, side, second, run, speed)"""
    X = prep(X); best = {}; n0 = X.shape[1]; BL = 1 << min(16, int(np.ceil(np.log2(max(n0, 32)))))
    for sd in range(len(X)):
        for st in range(0, max(1, n0), BL//2):
            x = X[sd, st:st+BL]; n = len(x)
            if n < 30 or (st and n <= BL//2): continue
            x = np.pad(x, ((0, BL-n), (0, 0))); G = torch.tensor(x, device=D).T; q = torch.fft.rfft(G); cb = torch.cumsum(torch.nn.functional.pad(torch.cumsum(G.double()**2, 0), (1, 0)), 1); cm = torch.cumsum(torch.nn.functional.pad(G.double(), (1, 0)), 1); O = torch.stack([G[a:b].mean(0) for a, b in OCT]); Oq = torch.fft.rfft(O); oc = torch.cumsum(torch.nn.functional.pad(O.double()**2, (1, 0)), 1); om = torch.cumsum(torch.nn.functional.pad(O.double(), (1, 0)), 1); got = []; sp = []
            for s, t, a, b in BANK:
                L = t.shape[2]
                if L > n or (n0 > BL and L > BL//2): continue
                m_ = n-L+1; tq = torch.fft.rfft(t, BL); num = torch.fft.irfft((q[a:b][None]*tq.conj()).sum(1), BL)[:, :m_]; e = cb[b-1]-(cb[a-1] if a else 0); e = (e[L:n+1]-e[:m_]-((cm[a:b, L:n+1]-cm[a:b, :m_])**2).sum(0)/L).clamp(min=0); c = num/(t.flatten(1).norm(dim=1)[:, None]*(e.sqrt().float()+1e-6)); c = c*(e/L/(b-a) > 1); v1, i1 = c.max(1)
                w = t.mean(1); w = w-w.mean(1, keepdim=True); num = torch.fft.irfft(Oq[None]*torch.fft.rfft(w, BL).conj()[:, None], BL)[..., :m_]; m = (om[:, L:n+1]-om[:, :m_])/L; va = ((oc[:, L:n+1]-oc[:, :m_])/L-m**2).clamp(min=0); c = num/(w.norm(dim=1)[:, None, None]*((va*L).sqrt().float()+1e-6)); c = (c*(va > 1)).flatten(1); v2, i2 = c.max(1); got.append(torch.stack([v1, i1.float(), v2, (i2%m_).float()])); sp.append(s)
            if not got: continue
            g = torch.stack(got).cpu().numpy()                                   # speeds, 4, 10
            for kd, u in (("tied", 0), ("loudness", 2)):
                for bk in (0, 1):
                    z = g[:, u, bk::2]; i, k = np.unravel_index(z.argmax(), z.shape); v = float(z[i, k])
                    if v > best.get((kd, bk), (0,))[0]: best[kd, bk] = (v, sd, (st+float(g[i, u+1, 2*k+bk]))/10, int(k), sp[i])
    return best
if __name__ == "__main__":
    rows_ = [l.rstrip("\n").split("\t") for l in open(H.parent/"depth-elsewhere/list.tsv")]; skip = [x for x in rows_ if "DEPTH" in x[4]]; rows_ = [x for x in rows_ if "DEPTH" not in x[4] and (W/f"feat/{x[0]}.npy").exists()]; res = []; hrs = 0
    for x in rows_: X = np.load(W/f"feat/{x[0]}.npy"); hrs += X.shape[1]/36000; res.append((x, search(X))); print(len(res), round(hrs, 1), file=sys.stderr, flush=True)
    print("soundtracks searched", len(res), "hours", round(hrs, 1), "left out", len(skip)); th = {}
    with open(H/"o_search.tsv", "w") as o:
        o.write("id\tfile\tkind\tdirection\tscore\tside\tsecond\trun\tspeed\n")
        for x, b in res:
            for (kd, bk), v in sorted(b.items()): o.write(f"{x[0]}\t{pathlib.Path(x[4]).stem}\t{kd}\t{'backwards' if bk else 'forwards'}\t{v[0]:.3f}\t{v[1]}\t{v[2]:.1f}\t{RUN[v[3]][0]}-{RUN[v[3]][1]}\t{v[4]:.3f}\n")
    for kd in ("tied", "loudness"):
        for bk in (0, 1): t = sorted(((b[kd, bk], pathlib.Path(x[4]).stem) for x, b in res if (kd, bk) in b), reverse=True); th[kd, bk] = t[0][0][0]; print(kd, "backwards" if bk else "forwards", "highest:", [(round(v[0], 3), nm, f"{v[2]:.0f} s", RUN[v[3]], round(v[4], 2)) for v, nm in t[:4]])
    cand = [x for x in rows_ if 250 < float(x[1]) < 1500]; host = [cand[i] for i in rng.choice(len(cand), 5, replace=False)]; ok = {"tied": 0, "loudness": 0}; tot = 0
    for x in host:
        h = load(x[4] if x[4][0] == "/" else P/x[4], rate=r)[0]
        for s in (.25, .66, 1.5, 4):
            k = int(rng.integers(5)); a = play(base[k], s, r); h2 = h.copy(); p = int(rng.integers(0, max(1, len(h)-len(a)))); a = a[:len(h)-p]; seg = h2[p:p+len(a)]; h2[p:p+len(a)] = seg+a*np.sqrt((seg**2).mean()+1e-8)/np.sqrt((a**2).mean()); b = search(bands(h2)[None]); tot += 1; out = []
            for kd in ok:
                v = b[kd, 0]; hit = v[0] > th[kd, 1] and abs(v[2]-p/r) < 3/s+3 and abs(np.log2(v[4]/s)) < .06 and v[3] == k; ok[kd] += hit; out.append(f"{kd} {v[0]:.2f} {'found' if hit else 'missed'}")
            print(f"   control: speed {s} in {pathlib.Path(x[4]).stem}: {'; '.join(out)}")
    print("controls found:", ok, "of", tot, "| limits (highest backwards):", {k[0]: round(v, 3) for k, v in th.items() if k[1]})
