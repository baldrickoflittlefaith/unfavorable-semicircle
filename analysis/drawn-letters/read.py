"""Can a word be read at a candidate's place? Real words against shuffled ones (C2 of CHECKS.txt).   nice PY -B analysis/drawn-letters/read.py WORK > analysis/drawn-letters/read.txt"""
import sys; sys.path.insert(0, "analysis/drawn-letters"); _a = sys.argv; sys.argv = [_a[0], _a[1]]
import words as WD
from words import *
def lexicon(n=3000):
    t = " ".join(open(f"analysis/widths-and-delock/public/{k}.txt", encoding="utf-8", errors="ignore").read() for k in ("1342-0", "43-0", "59", "75", "136", "93-0")); c = Counter(re.findall(r"(?<![\w’'])[a-z]{3,10}(?![\w’'])", t)); g = np.random.default_rng(4); real = [w.upper() for w, _ in c.most_common(n)]; S = {w.upper() for w in c}; sh = []
    for w in real:
        for _ in range(20):
            q = "".join(g.permutation(list(w)))
            if q not in S: break
        sh.append(q)
    return real, sh
REAL, SHUF = lexicon(); WD.WORDL[:] = REAL + SHUF; G = groups(); LEN = np.array([len(w) for w in WD.WORDL]); NR = len(REAL)
def read(c, turns, heights=None):
    "c: 3 x h x w part of a picture -> for each word the best likeness as standard units of the shuffled words of its length"
    B = torch.zeros(2 * len(WD.WORDL), device=dev)
    for k in (1, 2, 4):
        if min(c.shape[1:]) // k < 10: continue
        for r in turns:
            for pn, pl in planes(c, k, r):
                for (L, cap, fi, st, low), (ix, t) in G.items():
                    if k > 1 and cap == SIZES[0] or heights and not heights[0] <= cap * k <= heights[1]: continue
                    z = pl.like(t)
                    if z is not None: j = torch.from_numpy(ix + low * len(WD.WORDL)).to(dev); B[j] = torch.maximum(B[j], z[0])
    B = B.cpu().numpy(); Z = np.full(len(B), -9.); n = len(WD.WORDL)
    for low in (0, 1):
        for L in range(3, 11):
            i = np.flatnonzero(LEN == L) + low * n; s = i[i - low * n >= NR]
            if B[s].max() > 0 and len(s) > 20: Z[i] = (B[i] - B[s].mean()) / (B[s].std() + 1e-6)
    o = np.argsort(-Z); isr = (o % n) < NR; top = o[0]; bs = Z[[j for j in range(len(Z)) if j % n >= NR]].max(); br = max(Z[j] for j in range(len(Z)) if j % n < NR); d = list(dict.fromkeys(o % n))[:20]; return WD.WORDL[top % n], float(br), float(bs), int(sum(j < NR for j in d)), [WD.WORDL[j % n] for j in o[:4]]
ok = lambda t: t[1] > t[2] and t[3] >= 15
def main():
    P = pictures(W); g = np.random.default_rng(21); FO = [ImageFont.truetype(p, 48) for p in FONTS]; C = list(csv.DictReader(open(HERE + "candidates.tsv"), delimiter="\t")); print("real words", NR, "shuffled", len(SHUF), "| candidates", len(C), flush=True); done = set()
    for c in C:
        n = c["picture"]; a, fam = P[n]; T = torch.from_numpy(a / 255).permute(2, 0, 1).to(dev); y0, x0, y1, x1 = [int(float(c[k])) for k in ("row0", "column0", "row1", "column1")]; e = max(12, min(y1 - y0, x1 - x0) // 2); q = T[:, max(0, y0 - e):y1 + e, max(0, x0 - e):x1 + e]; r = int(c["position"]); t = read(q, [r % 2, r % 2 + 2, r % 2 + 4, r % 2 + 6]); print(f"{c['kind']:9s} {n:38s} position {r} rows {y0}-{y1} columns {x0}-{x1}: best real {t[1]:.2f}, best shuffled {t[2]:.2f}, real among the best 20: {t[3]} -> {'WORD' if ok(t) else 'best word above all shuffled, but too few real ones among the best' if t[1] > t[2] else 'no word'} (highest: {' '.join(t[4])})", flush=True)
        if n in done: continue
        done.add(n); res = []; h, w = a.shape[:2]
        for cap in (6, 9, 14, 24):
            hit = tot = weak = 0
            for _ in range(5):
                s = str(g.choice([v for v in REAL if 5 <= len(v) <= 8])); s = s if g.random() < .5 else s.lower(); t = draw(s, FO[g.integers(len(FO))], cap, 1., 0, "fill"); th, tw = t.shape
                if th + 4 > h or tw + 4 > w: continue
                y, x = int(g.integers(0, h - th)), int(g.integers(0, w - tw)); o = (a / 255).astype(np.float32).copy(); reg = o[y:y + th, x:x + tw]; dark = not np.nanmean(reg) >= .5
                blend(o, t, y, x, g, "replace" if dark else "add", 1., (1, 1, 1), False, 1 if dark else -1); O_ = torch.from_numpy(o[max(0, y - 12):y + th + 12, max(0, x - 12):x + tw + 12]).permute(2, 0, 1).to(dev); v = read(O_, [0]); tot += 1; hit += ok(v) and s.upper() == v[0]; weak += v[1] > v[2] and s.upper() == v[0]
            if tot: res.append(f"{cap}: {weak}/{tot} ({hit})")
        print("            planted by this program in", n, "| height: read rightly and above all shuffled (with 15 of 20)", ", ".join(res), flush=True)
if __name__ == "__main__": main()
