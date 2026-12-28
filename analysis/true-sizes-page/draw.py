"""The drawings on the wiki page "The pictures' true sizes". Colours are the videos' own, nothing stretched. Run from the project folder:
nice python3 -B analysis/true-sizes-page/draw.py"""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
BG, INK, DIM, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#e76624"; O = "analysis/true-sizes-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK})
rgb = lambda n: np.fromfile(f"viewer/composites/one-offs/{n}.rgb", np.uint8).reshape(-1, 3)
P = rgb("port"); s = np.floor(np.arange(len(P)) * 25 / 30 + 1e-9).astype(int); d = np.abs(np.diff(P.astype(int), axis=0)).max(1) > 1
ph = min(np.arange(0, 1, 1 / 60), key=lambda p: d[np.diff(np.floor(np.arange(len(P)) * 25 / 30 + p + 1e-9)) == 0].sum()); rep = np.r_[False, np.diff(np.floor(np.arange(len(P)) * 25 / 30 + ph + 1e-9)) == 0]; K = P[~rep]
print("PORT", len(P), "frames,", rep.sum(), "repeats,", len(K), "left; first repeat at frame", np.flatnonzero(rep)[0])
wrap = lambda x, w: x[:len(x) // w * w].reshape(-1, w, 3)

# 1. right and wrong
fig = plt.figure(figsize=(10, 11.2)); k = .47
for i, (im, t) in enumerate([(wrap(P, 332), "Every frame, 332 to a row"), (wrap(P, 398), "Every frame, 398 to a row"), (wrap(K, 398), "Repeats out, 398 to a row"), (wrap(K, 332), "Repeats out, 332 to a row")]):
    x = fig.add_axes([.02 + i % 2 * .49, .505 - i // 2 * .5, k, k * 10 / 11.2]); x.imshow(im, interpolation="antialiased", aspect="auto"); x.set_xticks([]); x.set_yticks([]); [v.set(color="#55555a", lw=1.5) for v in x.spines.values()]
    x.set_title(t, loc="left", fontsize=24, pad=9, color=ORANGE if i == 3 else INK)
fig.savefig(O + "port-widths.png", dpi=100); plt.close()

def strip(ax, cols, y, xs, w=.9, h=1.0, cross=(), ring=()):
    for j, (c, x) in enumerate(zip(cols, xs)):
        ax.add_patch(plt.Rectangle((x + (1 - w) / 2, y), w, h, fc=np.array(c) / 255, ec=ORANGE if j in ring or j in cross else "#66666b", lw=4 if j in ring or j in cross else 1.5))
        if j in cross: ax.plot([x + .15, x + .85], [y + .1, y + h - .1], color=ORANGE, lw=4)

# 2. repeats: 12 frames of PORT, 10 pixels
best = max((np.abs(np.diff(P[i:i + 12].astype(int), axis=0)).max(1)[~rep[i + 1:i + 12]].min() + .2 * P[i:i + 12].mean(), i) for i in range(50000, 110000) if rep[i + 5] and rep[i + 11])[1]
fig = plt.figure(figsize=(10, 5.3)); ax = fig.add_axes([.02, .01, .96, .98]); ax.set_xlim(0, 12); ax.set_ylim(-1.1, 5.26); ax.axis("off")
ax.text(0, 4.75, "In the saved video: 12 frames, 0.4 seconds", va="center"); strip(ax, P[best:best + 12], 3.2, range(12), ring=(5, 11))
for j in (5, 11): ax.text(j + .5, 2.85, "repeat", ha="center", va="center", color=ORANGE, fontsize=20)
new = [j for j in range(12) if not rep[best + j]]
for a, b in enumerate(new): ax.plot([b + .5, a + .5], [2.5 if b not in (5, 11) else 2.5, 1.65], color=DIM, lw=2)
strip(ax, P[best:best + 12][new], .6, range(10)); ax.text(0, .05, "In the picture: 10 pixels", va="center"); fig.savefig(O + "repeats.png", dpi=100); plt.close(); print("repeats: PORT frames", best, "to", best + 11, P[best:best + 12].tolist())

# 3. dropped: 19 pixels of LOCK, 15 frames
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3); V = rgb("lock"); pix = np.floor(np.arange(len(V)) * 19 / 15 + .35).astype(int)
best = max((np.abs(np.diff(Q[pix[t]:pix[t] + 19].astype(int), axis=0)).max(1).clip(0, 60).sum() * (Q[pix[t]:pix[t] + 19].max(1) > 60).mean() ** 2, t) for t in range(0, len(V) - 20, 15) if pix[t] % 250 < 230)[1]
a = pix[best]; idx = pix[best:best + 15] - a; lost = [j for j in range(19) if j not in idx]
fig = plt.figure(figsize=(10, 4.7)); ax = fig.add_axes([.02, .01, .96, .98]); ax.set_xlim(0, 19); ax.set_ylim(-1.6, 7.33); ax.axis("off")
ax.text(0, 6.5, "In the picture: 19 pixels", va="center"); strip(ax, Q[a:a + 19], 4.1, range(19), h=1.6, cross=lost)
for f, j in enumerate(idx): ax.plot([j + .5, f + .5], [3.9, 2.5], color=DIM, lw=2)
strip(ax, V[best:best + 15], .7, range(15), h=1.6); ax.text(0, -.2, "In the saved video: 15 frames, half a second", va="center"); ax.text(0, -1.15, "Crossed out: never shown", va="center", color=ORANGE)
fig.savefig(O + "dropped.png", dpi=100); plt.close(); print("dropped: LOCK frames", best, "to", best + 14, "pixels", a, "to", a + 18, "row", a // 250, "lost", lost, "largest difference between frame and pixel", int(np.abs(V[best:best + 15].astype(int) - Q[pix[best:best + 15]]).max()))

# 4. the likeness at each distance, PORT with and without its repeats
bright = lambda x: x.astype(float).mean(1); like = lambda a, w: np.corrcoef(a[:-w], a[w:])[0, 1]
D = np.arange(280, 451); ya, yk = [np.array([like(bright(x), int(d)) for d in D]) for x in (P, K)]
fig = plt.figure(figsize=(10, 9.8)); plt.rcParams["font.size"] = 34
for j, (y, t, c, w) in enumerate(((ya, "Every frame", INK, 398), (yk, "Repeats taken out", ORANGE, 332))):
    ax = fig.add_axes([.11, .60 - j * .51, .86, .30]); ax.plot(D, y, color=c, lw=3.5); ax.set_xlim(280, 450); ax.set_ylim(-.08, .8); ax.set_yticks([0, .5]); ax.set_xticks([300, 332, 365, 398, 430]); ax.tick_params(colors=DIM, length=6)
    [v.set_visible(False) for v in ax.spines.values()]; ax.axhline(0, color="#55555a", lw=1.5); ax.set_title(t, loc="left", fontsize=36, color=c, pad=8)
    i = int(np.argmax(y)); ax.annotate(f"{y[i]:.2f} at {D[i]}", (D[i], y[i]), xytext=(D[i] + (6 if j == 0 else 8), y[i] - .02), color=c, fontsize=34, va="center") if j else ax.annotate(f"{y[i]:.2f} at {D[i]}", (D[i], y[i]), xytext=(D[i] - 6, y[i] - .02), color=c, fontsize=34, va="center", ha="right")
    print("curve:", t, "best", D[i], round(float(y[i]), 3), "| at 332", round(float(y[332 - 280]), 3), "at 398", round(float(y[398 - 280]), 3))
fig.savefig(O + "curve.png", dpi=100); plt.close()

# 5. REVI one pixel too narrow, and right
R = rgb("revi"); d = np.r_[False, np.abs(np.diff(R.astype(int), axis=0)).max(1) > 1]; sets = [np.r_[False, np.diff(np.floor(np.arange(len(R)) * 25 / 30 + p + 1e-9).astype(int)) == 0] for p in np.arange(0, 1, 1 / 60)]; r = R[~min(sets, key=lambda q: d[q].sum())]
fig = plt.figure(figsize=(10, 5.9))
for i, w in enumerate((31, 32)):
    ax = fig.add_axes([.015 + i * .495, .02, .475, .82]); m = np.full((34, 32, 3), 12, np.uint8); n = -(-len(r) // w); z = np.full((n * w, 3), 12, np.uint8); z[:len(r)] = r; m[:n, :w] = z.reshape(n, w, 3); ax.imshow(m, interpolation="nearest", aspect="equal"); ax.axis("off")
    ax.set_title(f"{w} to a row", loc="left", fontsize=34, pad=8, color=ORANGE if w == 32 else INK)
fig.savefig(O + "one-off.png", dpi=100); plt.close(); print("REVI", len(R), "frames,", len(r), "left;", 1024 - 31 * 33, "left over at 31")

# 6. LOCK's frames at two speeds: the same picture, one wider. Lost pixels copy their left neighbour
def lay(F, W, start):
    i = np.floor(np.arange(len(V)) * F / 30 + start).astype(int); i = i[i < W * 250]; m = np.zeros((W * 250, 3), np.uint8); have = np.zeros(W * 250, bool); m[i] = V[:len(i)]; have[i] = True
    last = np.maximum.accumulate(np.where(have, np.arange(W * 250), 0)); return m[last].reshape(250, W, 3), have.mean()
fig = plt.figure(figsize=(10, 4.6)); s = 1.42 / 1000; x0 = .012
for F, W, st, t in ((38, 250, .35, "250 × 250"), (64, 421, .7, "421 × 250")):
    m, h = lay(F, W, st); ax = fig.add_axes([x0, .03, W * s, 250 * 1.42 / 460]); ax.imshow(np.clip(m * 1.5, 0, 255).astype(np.uint8), interpolation="antialiased", aspect="auto"); ax.axis("off"); ax.set_title(t, loc="left", fontsize=34, pad=8, color=ORANGE if W == 250 else INK); x0 += W * s + .02
    print(f"LOCK at {F} a second, {W} wide: {h:.1%} of the pixels shown")
fig.savefig(O + "lock-two-widths.png", dpi=100); plt.close()
