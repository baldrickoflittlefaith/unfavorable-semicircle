"""python leads.py > leads.txt : TEST OF THE LEADS in CHECKS.txt."""
from run import *; from marks import *; import io, contextlib
P = load(); mp = light_map(); F = WORK + "/fits/"; LAY = "s2cloudless_3857"
fine = dict(turns=np.arange(-3, 3.1, .75), sizes=1.01 ** np.arange(-4, 5.))
def other(x, y, s):
    z = min(14, int(np.ceil(np.log2(RES(0) / (s * K))))); la, lo = unmerc(x, y); h = (q.rad + 175) * s * K * np.cos(np.radians(la)); im, x0, y0 = square(LAY, z, la, lo, h); return Map(im.mean(2).astype(np.uint8), x0, y0, RES(z))
for n, f in (("HARVEST bottom", 2), ("BRING", 1), ("GOLDEN bottom right", 2), ("GOLDEN top left", 2), ("HARVEST top left, first", 2), ("HARVEST top left, second", 2), ("JALVINSACH", 3)):
    q = Picture(*shrink(*P[n], f), 1.5, 6); r = np.load(F + "%s-light-10-%d.npy" % (n.replace(" ", "_").replace(",", ""), f)); r[:, 1] *= f; cell = 25e3 * K; c = ((r[:, 4] - AX + AH) // cell).clip(0, 11) * 12 + ((AY + AH - r[:, 5]) // cell).clip(0, 11); S = np.zeros(len(r))
    for s in np.unique(r[:, 1]):
        i = np.flatnonzero((r[:, 1] == s) & (r[:, 0] == 0)); S[i] = (r[i, 6] - np.median(r[i, 6])) / (1.4826 * np.median(abs(r[i, 6] - np.median(r[i, 6]))))
    pick = []
    for a in range(144):
        i = np.flatnonzero((c == a) & (r[:, 0] == 0)); pick += [i[S[i].argmax()]]; j = np.flatnonzero((c == a) & (r[:, 0] > 0)); j = j[r[j, 6].argsort()[::-1][:40]]; pick += [j[r[j, 7].argmax()]]
    out = []
    for i in pick: v = near(q, mp, r[i, 4], r[i, 5], r[i, 1], r[i, 2], int(r[i, 3]), px=2, **fine); out.append((v, int(r[i, 3]), i))
    out.sort(key=lambda t: -t[0][0]); print("%s: %d fits refined" % (n, len(out)))
    lead = {"JALVINSACH": [(54.0, 123)], "HARVEST top left, second": [(18.7, 210)], "HARVEST top left, first": [(12.7, 0), (46.2, 123)], "GOLDEN bottom right": [(22.8, 183)], "BRING": [(37.9, 186)], "HARVEST bottom": [(16.0, 0)]}.get(n, [])
    for k, (v, m, i) in enumerate(out):
        is_lead = any(abs(r[i, 1] / f - a) < .2 and abs(r[i, 2] - b) < 4 for a, b in lead)
        if k >= 3 and not is_lead: continue
        la, lo = unmerc(v[5], v[6]); M2 = other(v[5], v[6], v[3]); g = near(q, M2, *v[5:7], v[3], v[4], m, px=4, **fine); sm = g[3] * K; R = int(q.rad / 2) + 80; N_ = 2 * R + 2 * int(q.rad / 2) + 10; o = N_ // 2
        B = Block(M2, g[5] - o * 2 * sm, g[6] + o * 2 * sm, sm, N_, q.lo, q.hi); T = [t.cpu().numpy() for t in B.likeness(q, g[4], m)]; e = np.random.default_rng(4); W_ = []
        while len(W_) < 400:
            d = e.integers(-75, 76, 2)
            if 20 <= np.hypot(*d) <= 75: W_.append([abs(t[o + d[0], o + d[1]]) for t in T])
        W_ = np.max(W_, 0); print("  %s rank %d: %.3f (halves %.3f, %.3f; before %.3f) | %.2f m, turn %.1f, mirrored %d, %.4f N %.4f W | 2016: %.3f (halves %.3f, %.3f), wrong shifts at most %.3f (%.3f, %.3f)" % ("LEAD" if is_lead else "    ", k + 1, *v[:3], r[i, 6], v[3] / f, v[4], m, la, -lo, *g[:3], W_[2], W_[0], W_[1]), flush=True)
