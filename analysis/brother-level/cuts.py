"""Step 1: straight cuts.   -> cuts.txt, cuts.npz"""
from common import *
W, ST, EPS = 144, 24, 8.0**2
def D(p):
    L, raw = level(p); n = 512
    s = (L + np.roll(L, -1, 0) + np.roll(L, -2, 0)) / 3          # s[u] = lines u..u+2
    lit = np.nan_to_num(raw > 30).astype(float)
    def win(x): k = np.cumsum(np.concatenate([x, x[:, :W]], 1), 1); k = np.concatenate([np.zeros((len(x), 1)), k], 1); return (k[:, W:W + 1024] - k[:, :1024])[:, ::ST]
    ms, m2 = win(s), win(s * s)
    def cor(k):                                                  # strip u against strip u + k
        t = np.roll(s, -k, 0); a = win(s * t) - ms * np.roll(ms, -k, 0) / W
        va = np.maximum(m2 - ms**2 / W, 0) + EPS * W; return a / np.sqrt(va * np.roll(va, -k, 0))
    c = cor(3)                                                   # strip u..u+2 against u+3..u+5; the line lies between u+2 and u+3
    d = c - (np.roll(c, 3, 0) + np.roll(c, -3, 0)) / 2
    cnt = sum(np.roll(win(lit), -k, 0) for k in range(6))
    d[cnt < 12] = np.nan
    return np.roll(d, 2, 0)[:512], np.roll(c, 2, 0)[:512]        # index = the last line before the cut
def full(d): return np.concatenate([d, np.roll(d, -512 // ST if 512 % ST == 0 else 0, 1)], 0)
def find(d, q=0.5):
    """d: 512 lines x windows. Returns list of (line, first window, number, mean D)."""
    lim = np.nanpercentile(d, q); N = d.shape[1]; x = np.where(np.isnan(d), 9, d)
    # line u + 512 is the same line as u, moved by 512 along v; windows do not fit exactly, so the wrap uses the nearest window
    sh = round(512 / ST); y = np.concatenate([np.roll(x, sh, 1)[-12:], x, np.roll(x, -sh, 1)[:12]], 0)
    low = np.min([y[12 + k:12 + k + 512] for k in range(-12, 13)], 0); hit = (x <= lim) & (x <= low + 1e-12)
    out, used = [], np.zeros_like(hit)
    for u, w in zip(*np.nonzero(hit)):
        if used[u, w]: continue
        run = [(u, w)]; used[u, w] = 1
        for step in (1, -1):
            a, b = u, w
            while True:
                nb = [(a + k, (b + step) % N) for k in (0, 1, -1) if 0 <= a + k < 512 and hit[a + k, (b + step) % N] and not used[a + k, (b + step) % N]]
                if not nb: break
                a, b = nb[0]; used[a, b] = 1; run = run + [(a, b)] if step == 1 else [(a, b)] + run
        if len(run) >= 2: out.append((int(np.median([r[0] for r in run])), run[0][1], len(run), float(np.mean([x[r] for r in run]))))
    return sorted(out, key=lambda t: t[3] * t[2]), lim
def sides(cr, cc, h):
    """Sides of a square on its corner: (family, line before the cut, v from, v to)."""
    u0, v0 = cc - cr, cc + cr
    return [("u", u0 - h - 1, v0 - h, v0 + h), ("u", u0 + h, v0 - h, v0 + h), ("v", v0 - h - 1, u0 - h, u0 + h), ("v", v0 + h, u0 - h, u0 + h)]
def share(found, side, N=1024):
    """Share of the side covered by finds within 2 lines."""
    f, l, a, b = side; cov = np.zeros(1024, bool)
    if f == "v": l, a, b = l - 511, a, b                         # flip(): u' = v - 511, v' = c + 511 - r = u + 511
    if f == "v": a, b = a + 511, b + 511
    for (u, w, n, m) in found[f]:
        for k in (0, 512, -512, 1024, -1024):
            if abs(u + k - l) <= 2: cov[(np.arange(w * ST, w * ST + (n - 1) * ST + W) + k) % 1024] = 1
    return cov[np.arange(a, b) % 1024].mean()
def run(p):
    d = {"u": D(p)[0], "v": D(flip(p))[0]}; f = {k: find(x) for k, x in d.items()}
    return d, {k: x[0] for k, x in f.items()}, {k: x[1] for k, x in f.items()}
if __name__ == "__main__":
    log = open(OUT + "cuts.txt", "w")
    def say(*a): print(*a); print(*a, file=log, flush=True)
    d, f, lim = run(g); np.savez_compressed(OUT + "cuts.npz", **d)
    S = sides(0, 0, 150)
    for k in "uv":
        x = d[k]; med = np.nanmedian(x); mad = 1.4826 * np.nanmedian(abs(x - med)); say(f"family {k}: middle D {med:.3f}, spread {mad:.3f}, limit {lim[k]:.3f}, windows that cannot be judged {np.isnan(x).mean():.3f}; found {len(f[k])}")
        for u, w, n, m in f[k]:
            a = w * ST; b = a + (n - 1) * ST + W; o = 511 if k == "v" else 0
            tag = [i for i, s in enumerate(S) if s[0] == k and share({k: [(u, w, n, m)]}, s) > 0.1]
            say(f"  {'column - row' if k == 'u' else 'column + row'} = {(u + o)}|{u + o + 1}, along the other axis {a - o} to {b - o} ({(b - a) * .7071:.0f} pixels), D {m:.3f} = {(m - med) / mad:.1f} spreads; side of the known square: {tag or 'no'}")
    for i, s in enumerate(S):
        k = s[0]; l = s[1] - (511 if k == "v" else 0); a = s[2] + (511 if k == "v" else 0)
        ws = [int(np.ceil(a / ST)) + j for j in range((300 - W) // ST)]; best = []
        for j in ws: # all lines within 2 of the side
            best.append(min((d[k][(l + e) % 512, (j + (0 if (l + e) % 1024 < 512 else round(-512 / ST))) % d[k].shape[1]], e) for e in range(-2, 3)))
        x = d[k][~np.isnan(d[k])]; say(f"known side {i} ({k} line {s[1]}|{s[1] + 1}): covered by finds {share(f, s):.2f}; lowest D within 2 lines, per window {[(round(float(b), 2), e) for b, e in best]}; share of all windows lower {[round(float((x < b).mean()), 4) for b, e in best]}")
    rng = np.random.default_rng(1); q = []; other = []
    for t in range(40):
        r0, c0, = rng.integers(0, 512, 2)
        while True:
            dr, dc = rng.integers(0, 512, 2)
            if min(dr, 512 - dr) + min(dc, 512 - dc) >= 40: break
        dist = abs((R - r0 + 256) % 512 - 256) + abs((C - c0 + 256) % 512 - 256); p = np.where(dist <= 150, np.roll(g, (dr, dc), (0, 1)), g)
        dd, ff, _ = run(p); ss = sides(r0, c0, 150); q += [share(ff, s) for s in ss]
        mine = sum(1 for k in "uv" for x in ff[k] if any(s[0] == k and share({k: [x]}, s) > .1 for s in ss)); other.append(len(ff["u"]) + len(ff["v"]) - mine)
    say(f"control, 40 squares of this picture laid elsewhere, 160 sides: mean share of a side found {np.mean(q):.2f} (0.50 asked); sides found at all {np.mean(np.array(q) > .2):.2f}; other lines found per picture {np.mean(other):.1f}")
