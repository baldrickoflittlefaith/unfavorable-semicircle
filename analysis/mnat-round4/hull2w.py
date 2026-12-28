"""hull2w.py HULL.wav OUT : HULL's second piece with a pull towards 0 that depends on the value; words by list. Marks: CHECKS.txt, step 1"""
import sys, re, collections; from box import *; from hull2 import T, R, S
def words(tsv):
    L = collections.defaultdict(set)
    for l in open(tsv):
        w = l.split("\t")[0]
        if w.isascii() and w.isalpha(): L[len(w)] |= {w.lower(), w.capitalize()}
    for w in "Drag build functionality disabled called node pins Construction Script Event Tick every frame Default Location transform spawn components setup function param CreateBlueprint Target execute then Return Value Object Actor Vector Float".split(): L[len(w)] |= {w, w.lower(), w.capitalize()}
    return {k: sorted(v) for k, v in L.items()}
def dist(v, c):
    """distance of the run v from each word, one alternating part free (at most 6 units)"""
    M = np.array([list(w.encode()) for w in c], float); D = v[None] - M; low = M < 86; D = np.where(low & (v[None] < 86), 0, D); a = np.where(np.arange(len(v)) % 2, -1., 1.); k = np.clip((D @ a) / len(v), -6, 6); return np.sqrt(((D - k[:, None] * a) ** 2).mean(1))
if __name__ == "__main__":
    x, r = load(sys.argv[1]); W = words(sys.argv[3]); g, cut, t1 = 2.984, .975, 18.31859; a = int((t1 - 16.05) * R); M = int((20.25 - 16.05) * R); z = torch.tensor(grid(x, r, t1 - a / R, R, M), dtype=torch.float32, device=dev)[None]; B = Box(M, cut); L = len(T); hi = T > 85; n2 = 387
    def reweigh(lam, zz, rounds=8):
        b = None; p = .05
        for i in range(rounds): b, e, q = B.solve(zz, g, 128., it=150, pull=p, b=b, switch=100 if i == 0 else 0); p = lam / (b + 12) 
        return b[0].cpu().numpy(), e.item()
    best = None
    for lam in (1., 3., 6., 12., 25., 50., 100.):
        b, e = reweigh(lam, z); o = []
        for i in (a, a + n2): v = np.abs(b[i:i + L] - T); o += [np.median(v[hi]), 100 * (v[hi] < 3).mean(), 100 * (v[hi] < 8).mean()]
        print("weight %5.0f misfit %.2f | first (used to choose): middle %.1f, within 3 %.0f%%, within 8 %.0f%% | second (test): %.1f, %.0f%%, %.0f%% | %s" % (lam, e, *o, "".join(chr(int(a)) if 32 <= a < 127 else "." for a in np.round(b[a + n2 + 4:a + n2 + L - 3]))), flush=True)
        if best is None or o[0] < best[0]: best = (o[0], lam, b)
    lam, b = best[1:]; print("weight chosen on the first sentence:", lam); np.save(sys.argv[2], b)
    for i, nm in ((a, "first"), (a + n2, "second")):
        res = []
        for m in re.finditer(r"[A-Za-z]{4,}", S):
            w = m.group(); v = b[i + 4 + m.start():i + 4 + m.end()]; d = dist(v, W[len(w)]); res.append("%s: place %d of %d (%.1f)" % (w, 1 + (d < d[W[len(w)].index(w)]).sum(), len(d), d[W[len(w)].index(w)]))
        print(nm, "sentence:", "; ".join(res))
