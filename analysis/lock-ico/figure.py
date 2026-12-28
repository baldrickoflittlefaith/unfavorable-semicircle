"""The figure, and the shuffled control for online.py.  nice python3 -B analysis/lock-ico/figure.py LOCK.f32 DOOM3.exe HEARTHSTONE.ico BUILD8311 BUILD9166 BUILD9554"""
import sys; A = sys.argv[:]; sys.path.insert(0, "analysis/lock-ico"); sys.argv = [A[0], A[1]]
import online; from pe_icons import icons; from measure import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = Sound(A[1]); b = np.fromfile(A[2], "u1").astype(float); C = np.r_[0, np.cumsum(b[::-1] - b.mean())]; J = np.arange(len(C)); R = {n: im for n, _, _, im, *_ in read_ico(A[3])}
def read(n):
    m = n * n * 4; D = np.stack([np.diff(np.interp((S.at[n] + 16 * k + 32 * np.arange(m + 1) - 126750) / 32.69781, J, C)) for k in range(-16, 17)] + [np.ones(m)], 1); y = S.bytes(n, 0); w = np.linalg.lstsq(D, y, rcond=1e-8)[0]
    q = (y - D @ w).reshape(n, n, 4); c = (q[..., 1:] - q[..., :1])[:, ::-1]; lo, hi = np.percentile(c, (4, 96)); return ((c - lo) / (hi - lo)).clip(0, 1)
got = {}; rng = np.random.default_rng(0)
for f in A[4:]:
    r = open(f, "rb").read(); o = next(o for o, z in icons(r)[1].values() if z == 270376) + 40 + 262144; d = np.frombuffer(r, "u1"); got[f] = online.run(d, o, f.split("/")[-1])
    if f == A[5]: e = o % 16; u = d[e:e + (len(d) - e) // 16 * 16].reshape(-1, 16); online.run(np.r_[d[:e], u[rng.permutation(len(u))].ravel()], o, "9166 shuffled")
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#bdbdbd", "ytick.color": "#bdbdbd", "axes.edgecolor": "#555555", "font.size": 17})
F = plt.figure(figsize=(17, 14.5)); g = F.add_gridspec(2, 1, height_ratios=(1.45, 1), hspace=.2, left=.09, right=.98, top=.955, bottom=.065); h = g[0].subgridspec(2, 5, wspace=.04, hspace=.04)
for i, n in enumerate((192, 64, 48, 32, 16)):
    for j, im in enumerate((read(n), np.asarray(Image.alpha_composite(Image.new("RGBA", (n, n), (12, 12, 12, 255)), Image.fromarray(R[n])))[..., :3])):
        a = F.add_subplot(h[j, i]); a.imshow(im, interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
        if j == 0: a.set_title(f"{n} pixels", fontsize=19)
        if i == 0: a.set_ylabel(("LOCK's sound", "Hearthstone.exe")[j], fontsize=19)
a = F.add_subplot(g[1])
for f, c, l, z in zip(A[4:], ("#e69f00", "#56b4e9", "#cc79a7"), ("March 2015, build 8311", "May and June 2015, builds 8834 and 9166", "July 2015, build 9554"), (2, 3, 1)): a.plot([p * 32 / 48000 / 60 for *_, p in got[f]], [k for _, k, _, _ in got[f]], "o", ms=5, color=c, label=l, zorder=z)
a.set_xlabel("Place in LOCK's sound, minutes"); a.set_ylabel("Distance from expected place, bytes"); a.set_xlim(0, 27.5); a.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=3, frameon=False, fontsize=16, handletextpad=.1)
F.savefig("analysis/lock-ico/lock-hearthstone-program.png", dpi=80)
