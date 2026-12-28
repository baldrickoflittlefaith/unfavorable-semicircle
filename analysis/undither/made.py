"""Controls: made pictures with a known truth, at the brightness of the bottom left panel (M2, M3 and M4 on them), and trust and randomness of the real panels.
   PY -B analysis/undither/made.py WORK made > analysis/undither/made.txt ;  PY -B analysis/undither/made.py WORK "bottom left" ... > analysis/undither/trust.txt   (each panel's trust map goes to WORK)"""
import sys, json; sys.path.insert(0, "analysis/undither")
from choose import *; import panels
from PIL import Image
C8 = np.array([[(k >> 2 & 1) * 255, (k >> 1 & 1) * 255, (k & 1) * 255] for k in range(8)])
dens = lambda q, C: np.stack([np.tensordot(C[:, c] / 255., q.astype(float), 1) for c in range(3)], 2) * 255      # shades, 0 to 255
def dots(q, g): u = g.random(q.shape[1:]); return (u[None] > np.cumsum(q / q.sum(0), 0)[:-1]).sum(0)              # one draw per place
def truths(ref):
    "five pictures as shades 0 to 1; the brightest channel's values are those of ref, in order of brightness"
    import sklearn.datasets, matplotlib, os; g = np.random.default_rng(11); H, W = ref.shape[:2]; T = {}; d = os.path.join(os.path.dirname(sklearn.datasets.__file__), "images"); m = os.path.join(matplotlib.get_data_path(), "sample_data")
    for n, f in (("photograph 1", d + "/china.jpg"), ("photograph 2", d + "/flower.jpg"), ("photograph 3", m + "/grace_hopper.jpg")):
        im = Image.open(f).convert("RGB"); w, h = im.size; s = max(W / w, H / h); im = im.resize((round(w * s) + 1, round(h * s) + 1), Image.LANCZOS); a = np.asarray(im).astype(float); y0, x0 = (a.shape[0] - H) // 2, (a.shape[1] - W) // 2; T[n] = a[y0:y0 + H, x0:x0 + W]
    for n, s in (("smooth field 1", 12), ("smooth field 2", 24)): b = gaussian_filter(g.normal(size=(H, W)), s); T[n] = np.stack([b / b.std() + .35 * (lambda e: e / e.std())(gaussian_filter(g.normal(size=(H, W)), s)) for _ in range(3)], 2); T[n] = (T[n] - T[n].min()) / np.ptp(T[n]) * 255
    v = np.sort(ref.max(2).ravel()) / 255.; o = {}
    for n, a in T.items(): a = np.maximum(a, 1.); L = a.max(2) + g.random((H, W)) * 1e-3; r = np.empty(H * W); r[np.argsort(L.ravel())] = v; o[n] = a / a.max(2, keepdims=True) * r.reshape(H, W, 1)
    return o
def exact(p):
    "chances of the 8 colours, one random number per pixel"
    q = np.zeros((8,) + p.shape[:2])
    for k in range(8): on = C8[k] > 0; lo = p[..., on].min(2) if on.any() else 1.; hi = p[..., ~on].max(2) if not on.all() else 0.; q[k] = np.maximum(lo - hi, 0)
    return q
rms = lambda a: float(np.sqrt((a ** 2).mean()))
def spread(y, C, r, which, say, folds=5):
    "M3: squared deviation of the number of lit places in a cell over its expected value, the cell's fold left out"
    o = []
    for s in (2, 3, 4):
        H, W = y.shape; g = np.random.default_rng(s); f = np.kron(g.integers(0, folds, (H // s, W // s)), np.ones((s, s), int)); yy = y[:H // s * s, :W // s * s]; A = B = 0; sm = lambda a: a.reshape(H // s, s, W // s, s).sum((1, 3))
        for k in range(folds):
            z = y.copy(); z[:H // s * s, :W // s * s][f == k] = -1; p = 1 - build(z, C, r, which)[0][:H // s * s, :W // s * s].astype(float); m = (yy >= 0) & (f == k); e = sm(p * m); v = sm(p * (1 - p) * m); n = sm((yy > 0) & m); u = v > 0; A += ((n - e)[u] ** 2 ).sum(); B += v[u].sum()
        o.append(A / B)
    say("    M3 cells of 2, 3, 4: " + "  ".join("%.3f" % v for v in o) + "   " + ("random dots fit" if all(.9 <= v <= 1.1 for v in o) else "NOT random dots around this estimate")); return o
def trust(y, C, r, which, n=12, seed=0):
    "M4: root mean square difference from the estimate when new dots are drawn from it and fitted again; per place, smoothed over 3 pixels, and per channel"
    q = build(y, C, r, which); t = dens(q, C); g = np.random.default_rng(seed); E = 0
    for _ in range(n): z = dots(q, g); z[y < 0] = -1; E = E + (dens(build(z, C, r, which), C) - t) ** 2
    return t, np.sqrt(np.stack([gaussian_filter(E[..., c] / n, 3) for c in range(3)], 2))
def bins(e, t, b, say, word):
    "error by brightness of the estimate"
    s = t.max(2); ed = [0, 3, 10, 30, 80, 256]; o = []
    for lo, hi in zip(ed[:-1], ed[1:]):
        m = (s >= lo) & (s < hi)
        if m.sum() > 200: a = float(np.sqrt((b[m] ** 2).mean())); c = rms(e[m]) if e is not None else None; o.append((lo, hi, m.mean(), a, c)); say("      shades %3d to %3d: %4.1f%% of the places, %s %.1f levels%s" % (lo, hi - 1, 100 * m.mean(), word, a, "" if c is None else ", true error %.1f, factor %.2f %s" % (c, c / a, "" if 1 / 1.5 <= c / a <= 1.5 else "OUTSIDE 1.5")))
    return o
if __name__ == "__main__":
    W = sys.argv[1]; P = panels.everything(); say = lambda s: print(s, flush=True); f = lambda n: n.replace(",", "").replace(" ", "-")
    R = lambda n: json.load(open(f"analysis/undither/settings-{f(n)}.json"))
    if sys.argv[2] == "made":
        z = np.load(f"{W}/bottom-left.npz"); r = R("bottom left"); ref = dens(z["q"], z["C"]); T = truths(ref); g = np.random.default_rng(21); win = 0; say("settings of the bottom left panel: chosen %s, baseline %s" % (r["chosen"], r["base"])); keep = {}
        for n, p in T.items():
            y = dots(exact(p), g); y[P["bottom left"]["y"] < 0] = -1; t = p * 255; a = dens(build(y, C8, r, "chosen"), C8); b = dens(build(y, C8, r, "base"), C8); ws = {w: rms(dens(plain(y, 8, w, r["base"][2] if r["base"][0] == "plain" else 1.), C8) - t) for w in WIDTHS}; h = min(ws, key=ws.get); ea, eb = rms(a - t), rms(b - t); win += ea < eb
            say("%s: lit %.3f | true error in levels: chosen %.2f, plain %.2f (%.0f%% less), plain with the best width %g %.2f | likeness to the truth %.3f and %.3f" % (n, (y > 0).mean(), ea, eb, 100 * (1 - ea / eb), h, ws[h], np.corrcoef(a.ravel(), t.ravel())[0, 1], np.corrcoef(b.ravel(), t.ravel())[0, 1])); spread(y, C8, r, "chosen", say); tt, tr = trust(y, C8, r, "chosen"); bins(a - t, a, tr, say, "foretold error"); keep[n] = np.stack([t, C8[np.maximum(y, 0)], b, a])
        say("M2: better in %d of 5: %s" % (win, "PASSED" if win >= 4 else "NOT PASSED")); np.savez_compressed(f"{W}/made.npz", **{k: v.astype(np.float32) for k, v in keep.items()})
    else:
        for n in sys.argv[2:]:
            y, C = P[n]["y"], P[n]["C"]; r = R(n); say("%s: %s" % (n, r["chosen"])); spread(y, C, r, "chosen", say); t, tr = trust(y, C, r, "chosen"); bins(None, t, tr, say, "foretold error"); np.savez_compressed(f"{W}/trust-{f(n)}.npz", t=t.astype(np.float32), tr=tr.astype(np.float32))
