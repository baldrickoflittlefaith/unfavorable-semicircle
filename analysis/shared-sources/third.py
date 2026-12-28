"""Third test: does the likeness hold in every part of the overlap? Marks in CHECKS.txt (T3).
nice PY -B analysis/shared-sources/third.py PHOTOFOLDERS... > analysis/shared-sources/third.txt   Reads second.tsv."""
import sys; sys.path.insert(0, "analysis/shared-sources")
from second import *
def line_of(s):
    for r in rows("search_a.tsv" if s["search"] == "A" else "search_b.tsv"):
        if all(r[k] == s[k] for k in ("laid", "shape", "upon", "shape2", "view", "turn", "ratio", "row", "column", "height", "width", "score")) and r.get("window", "whole") == s["window"]: return r
def pieces(r, which):
    c = VIEW.index(r["view"]); u = TURN.index(r["turn"]); B = pic(r["upon"], r["shape2"], r["kind"] == "shuffled"); A = pic(r["laid"], r["shape"], False)
    if which == "A": h, w = A.shape[1:]; y, x, p, q = dict(windows(A))[r["window"]]; A = A[:, y:y + p, x:x + q]
    A = turn(A, u); bh0, bw0 = int(r["upon_height"]), int(r["upon_width"]); ha, wa, y0, x0 = (int(r[k]) for k in ("height", "width", "row", "column")); f = min(SIDE / math.sqrt(bh0 * bw0), TOP / max(bh0, bw0), max(1., B.shape[1] / bh0)); b = resize(B, round(bh0 * f), round(bw0 * f))
    best = None
    for dr in (.94, .96, .98, 1, 1.02, 1.04, 1.06):
        for dz in (.94, .97, 1, 1.03, 1.06):
            h, w = max(8, round(ha * f * dr * dz ** .5)), max(8, round(wa * f * dr / dz ** .5)); T = resize(A, h, w); v, m = views(T); vb, mb = views(b); g, _ = fit((v[c], m), (vb[c], mb), need=.5); cy, cx = round(y0 * f + ha * f / 2 - h / 2), round(x0 * f + wa * f / 2 - w / 2); ys = (torch.arange(-6, 7, device=dev) + cy) % g.shape[0]; xs = (torch.arange(-6, 7, device=dev) + cx) % g.shape[1]; z = g[ys][:, xs]; i = int(z.abs().argmax()); s = float(z.flatten()[i])
            if best is None or abs(s) > abs(best[0]): best = (s, T, cy + i // 13 - 6, cx + i % 13 - 6)
    s, T, y, x = best; h, w = T.shape[1:]; ya, yb, xa, xb = max(0, y), min(b.shape[1], y + h), max(0, x), min(b.shape[2], x + w); P = b[:, ya:yb, xa:xb]; Q = T[:, ya - y:yb - y, xa - x:xb - x]; L = []
    for i in range(4):
        for j in range(4):
            e = np.s_[:, i * P.shape[1] // 4:(i + 1) * P.shape[1] // 4, j * P.shape[2] // 4:(j + 1) * P.shape[2] // 4]; p, q = P[e], Q[e]
            if min(p.shape[1:]) < 2 or min(float(p[3].sum()), float(q[3].sum())) < 4: L.append(0.); continue
            k = p[3] * q[3]; pv, qv = views(p)[0][c] * k, views(q)[0][c] * k; n = k.sum().clamp_min(1); pv, qv = (pv - pv.sum() / n) * k, (qv - qv.sum() / n) * k; L.append(float((pv * qv).sum() / ((pv * pv).sum() * (qv * qv).sum()).clamp_min(1e-6).sqrt()) * (1 if s > 0 else -1))
    return s, L, P, Q
if __name__ == "__main__":
    N = {}
    for s in rows("second.tsv"):
        r = line_of(s); g, L, _, _ = pieces(r, s["search"]); n = sum(v >= .2 for v in L); N.setdefault((s["search"], s["group"]), []).append((n, s["passed"] == "PASS")); print(s["search"], s["group"], s["rank"], s["passed"], s["laid"], s["window"], "|", s["upon"], "| likeness %.2f | pieces that agree %d of 16%s" % (g, n, "  STAYS" if n >= 12 else ""), flush=True)
    for k, v in N.items(): print(k, "pairs", len(v), "| pass second test", sum(p for _, p in v), "| stay after third", sum(n >= 12 for n, _ in v), "| both", sum(n >= 12 and p for n, p in v))
