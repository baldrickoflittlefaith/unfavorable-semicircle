"""LOCUS's closed surface from the second attempt (again.py): locus-closed.obj for 3D programs and locus-closed.png. Run: python3 figure.py WORK
Inside is what at least half of the starts call inside. A square counts as shown by colors if all three starts give it the same number and its own colors fit (median distance of its corners from the middles of their boxes under one box); all others rest on the count and the closure."""
from again import *
from scipy.ndimage import label
sys.path[:0] = [str(ROOT / "analysis/shorter-pages")]
from kit import sheet, words, BG, INK, ORANGE; from PIL import Image, ImageDraw
r = result("locus", "P", "all", {}); g, own, wd, runs, u, blank = r["g"], r["own"], r["wd"], r["runs"], r["v"], r["blank"]; I = np.mean([np.unpackbits(x["inside"])[:g.M] for x in runs], 0); ins = I >= .5; act = np.where(ins[g.LO] != ins[g.HI])[0]; dr = ins[g.HI[act]].astype(int)
w, d = fits(g, own, wd, u, blank); num = np.full(g.NK, -1); num[own[w[d < 1]]] = w[d < 1]; k = num[act]; good = (k >= 0) & (wd[np.maximum(k, 0)] == dr); X = ins.reshape((g.n + 1,) * 3); lab, m = label(X); hol, h = label(~X); size = np.sort(np.bincount(lab.ravel())[1:])[::-1]; hs = np.sort(np.bincount(hol.ravel())[1:])[::-1]
print(f"starts {len(runs)}; closed surface {len(act)} squares; with fitting colors of their own {good.sum()}, resting on count and closure {(~good).sum()}; grid corners inside {ins.sum()}, on which the starts differ {((I > 0) & (I < 1)).sum()}"); print(f"separate pieces {m}, largest {size[:6].tolist()} grid corners, share of the largest {size[0] / size.sum():.4f}, pieces of one corner {(size == 1).sum()}; hollows closed on all sides {h - 1}, largest {hs[1:6].tolist()} grid corners"); e = g.middle(act); print("extent in boxes", np.ptp(e, 0), "from", e.min(0))
q = np.argwhere(X); full = np.bincount((q // 4) @ [1024, 32, 1], minlength=32768); sq = np.bincount((g.E[act, 1:] // 4) @ [1024, 32, 1], minlength=32768); on = sq >= 10; print(f"cubes of 4 x 4 x 4 boxes with ten squares or more {on.sum()}: squares {sq[on].mean():.1f}, inner grid corners {full[on].mean():.1f} of 64"); ph = [np.bincount(q[:, a] % 4, minlength=4) / len(q) for a in range(3)]; print("inner grid corners by place in fours, three axes", np.round(ph, 3).tolist())
V, N = known(g, own, wd, np.where(blank[:, None], 0, u.mean(1)), u - u.mean(1, keepdims=True), blank, SET["shrink"]); B = g.boxes(act, dr); used, F = np.unique(B, return_inverse=True); F = F.reshape(B.shape); C = np.stack([used // g.n**2, used // g.n % g.n, used % g.n], 1) + .5; P = np.where(N[used][:, None] > 0, V[used] / np.maximum(N[used], 1)[:, None], C); P = np.clip(P, C - .49, C + .49)
sides = np.unique(np.sort(np.stack([F, np.roll(F, -1, 1)], 2).reshape(-1, 2), 1) @ [len(P), 1], return_counts=True)[1]; print("corners", len(P), "| sides used an odd number of times", int((sides % 2).sum()), "| four times", int((sides == 4).sum()))
with open(HERE / "locus-closed.obj", "w") as f:
    f.write("# LOCUS, closed surface calculated by this project, in boxes of 1.24 color levels; each corner lies in the box given by its whole numbers\n"); f.writelines("v %.2f %.2f %.2f\n" % tuple(p) for p in P)
    for name, i in (("own_colors", good), ("count_and_closure", ~good)): f.write(f"g {name}\n"); f.writelines("f %d %d %d %d\n" % tuple(s) for s in F[i] + 1)
def view(ax, ay, w_, h_, s, S=2):
    ca, sa, cb, sb = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay); Q = (P - (P.max(0) + P.min(0)) / 2) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T @ np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]).T; T = Q[F]; nr = np.cross(T[:, 2] - T[:, 0], T[:, 3] - T[:, 1]); nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9; L = .16 + .84 * (nr @ np.array([.4, .5, .77])).clip(0, 1); im = Image.new("RGB", (w_ * S, h_ * S), BG); dd = ImageDraw.Draw(im); s *= S
    z = T[..., 2].mean(1); near = np.clip((z - z.min()) / np.ptp(z), 0, 1) * .6 + .4
    for i in np.argsort(z):
        if nr[i, 2] > -.05: dd.polygon([(w_ * S / 2 + x * s, h_ * S / 2 - y * s) for x, y in T[i, :, :2]], fill=tuple(int(c * L[i] * near[i]) for c in ((215, 215, 210) if good[i] else (255, 138, 61))))
    return im.resize((w_, h_), Image.LANCZOS)
im, dd = sheet(1600); sc = 470 / max(np.ptp(P, 0).max() * 1.15, 1)
for j, (ax, ay, name) in enumerate(((0, 0, "From one side"), (np.pi / 2, 0, "From the next side"))): x = 10 + 495 * j; words(dd, x + 10, 48, name, n=34); im.paste(view(ax, ay, 485, 470, sc), (x, 60))
lo_, hi_ = q.min(0) - 1, q.max(0) + 2
for j, t in enumerate(np.linspace(lo_[0], hi_[0], 6)[1:-1].round().astype(int)):
    c = X[t, lo_[1]:hi_[1], lo_[2]:hi_[2]]; s = 4; a = np.where(c, 215, 12).astype(np.uint8).repeat(s, 0).repeat(s, 1); x, y = 20 + 495 * (j % 2), 590 + 520 * (j // 2); words(dd, x, y, f"Slice {t - lo_[0]} of {hi_[0] - lo_[0]}", n=34); im.paste(Image.fromarray(a).convert("RGB"), (x, y + 14))
im.save(HERE / "locus-closed.png", optimize=True)
