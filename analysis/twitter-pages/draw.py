#!/usr/bin/env python3
"""Drawings for the Twitter pages. Run from the project folder after later.py: python3 -B analysis/twitter-pages/draw.py WORK   (WORK holds later.npz)
Needs numpy, Pillow and matplotlib."""
import csv, re, sys, datetime as dt
import numpy as np
from PIL import Image
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
O = "analysis/twitter-pages/"; BG = "#0c0c0c"; plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": "#e6e6e6", "axes.labelcolor": "#cfcfcf", "xtick.color": "#a8a8a8", "ytick.color": "#a8a8a8", "axes.edgecolor": "#555", "font.size": 13})
def rgb(c):
    y, u, v = (c[:, k].astype(float) for k in range(3)); y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.clip(np.stack([y + 1.402 * v, y - .344 * u - .714 * v, y + 1.772 * u], 1), 0, 255)
def like(a, w):
    x, y = a[w:], a[:-w]; ok = ~np.isnan(x[:, 0]) & ~np.isnan(y[:, 0]); x, y = x[ok], y[ok]
    return np.mean([np.corrcoef(x[:, k], y[:, k])[0, 1] for k in range(3) if x[:, k].std() > .5 and y[:, k].std() > .5])
# 1. row lengths
fig, ax = plt.subplots(6, 1, figsize=(8, 12.5)); print("Row lengths, likeness of all colour channels")
for a, (key, total, lo, hi, best) in zip(ax, (("EL", 4891, 20, 200, 70), ("RIA", 624, 10, 100, 25), ("LEE", 16384, 20, 300, 128), ("NIL", 30663, 900, 1100, 1000), ("CAB", 1024, 10, 140, 32), ("MUL", 4096, 20, 200, 64))):
    z = np.load(f"analysis/blends/data/clips-{key}.npz"); n = np.array([int(re.match(rf"♐{key} (\d+)", s)[1]) for s in z["stem"]]); c = np.full((total, 3), np.nan); c[n] = rgb(z["whole"])
    w = np.arange(lo, hi + 1); s = np.array([like(c, int(k)) for k in w]); a.plot(w, s, color="#7ab8ff", lw=1.5); m = [k for k in range(best, hi + 1, best) if k >= lo]; a.plot(m, [s[k - lo] for k in m], "o", color="#ffa347", ms=7)
    a.set_title(f"{key}: row length {best}", loc="left", fontsize=14); a.spines[["top", "right"]].set_visible(False); a.margins(x=.01); o = np.argsort(-s)[:5]; print(f"  {key} ({lo} to {hi}): best", ", ".join(f"{w[i]} ({s[i]:.3f})" for i in o), f"; at {best} {s[best - lo]:.3f}, one less {s[best - lo - 1]:.3f}, one more {s[best - lo + 1]:.3f}; median {np.median(s):.3f}")
ax[2].set_ylabel("Likeness of clips one row apart"); ax[-1].set_xlabel("Row length tried, in clips"); fig.tight_layout(); fig.savefig(O + "row-lengths.png", dpi=90); plt.close(fig)
def grid(c, w, z):
    n = -(-len(c) // w) * w; a = np.full((n, 3), 12, np.uint8); a[:len(c)] = np.clip(c, 0, 255); im = Image.fromarray(a.reshape(-1, w, 3)); return im.resize((im.width * z, im.height * z), 0)
def pair(ims, titles, name):
    fig, ax = plt.subplots(1, len(ims), figsize=(9, 9 / sum(i.width / i.height for i in ims) + .45), gridspec_kw={"width_ratios": [i.width / i.height for i in ims]})
    for a, i, t in zip(ax, ims, titles): a.imshow(np.asarray(i), interpolation="nearest"); a.axis("off"); a.set_title(t, fontsize=14, loc="left")
    fig.tight_layout(); fig.savefig(O + name, dpi=100); plt.close(fig)
Z = np.load(sys.argv[1] + "/later.npz")
# 2. FMI
V, k = [], 0
for i in range(16): n = 511 if i == 14 else 540; c = Z["fmi"][k:k + n]; k += n; V.append(c[[not (j and j % 6 == 4) for j in range(n)]])
a, b = np.concatenate(V), np.concatenate(V[:14] + [V[15], V[14]]); print("FMI", len(a), "pictures = 78 x", len(a) / 78)
for t, c in (("as numbered", a), ("14 and 15 changed over", b)):
    s = {w: like(c, w) for w in range(8, 330)}; print(f"   {t}: best row lengths", [(w, round(float(s[w]), 3)) for w in sorted(s, key=s.get)[::-1][:5]], "; the last 876 pictures against the row above", round(float(like(c[-876 - 78:], 78)), 3))
pair([grid(a, 78, 5), grid(b, 78, 5)], ["FMI 0 to 15, as numbered", "FMI 15 before FMI 14"], "fmi-order.png")
# 3. REVI
pair([Image.open("sources/community-wiki/docs/REVI.full.png").convert("RGB").resize((380, 330), 0), grid(Z["revi"], 32, 12)], ["Every frame, 38 wide", "Repeats taken out, 32 wide"], "revi-sizes.png")
# 4. STRAND, from extra's picture
t = np.asarray(Image.open("sources/community-wiki/docs/Strand_599.full.png").convert("RGB")).reshape(-1, 3); same = np.abs(np.diff(t.astype(int), axis=0)).max(1) == 0; print("STRAND: share of extra's pixels equal to the one before, by place in six", [round(float(same[(p - 1) % 6::6].mean()), 2) for p in range(6)])
u = t[[not (i % 6 == 4) for i in range(len(t))]].astype(float)
for nm, c in (("every pixel", t.astype(float)), ("repeats out", u)): s = {w: like(c, w) for w in range(500, 800)}; print(f"   {nm}: {len(c)}; best of 500 to 799", [(w, round(float(s[w]), 3)) for w in sorted(s, key=s.get)[::-1][:4]])
for nm, c in (("rows 1 to 249", u[:249 * 599]), ("rows 251 to 499", u[250 * 599:499 * 599])): s = {w: like(c, w) for w in range(500, 800)}; print(f"   {nm}: best", [(w, round(float(s[w]), 3)) for w in sorted(s, key=s.get)[::-1][:3]])
Image.fromarray(u[:499 * 599].reshape(499, 599, 3).astype(np.uint8)).save(O + "strand-599-repeats-out.png")
# 5. 10 April in posting order
rows = re.findall(r"\| Twitter\s+\| (\S+ \S+)\s+\| \S*?(\d+)\s+\| \d+", open("sources/community-wiki/docs/April_10_twitter_series.md", encoding="utf-8").read().replace("04:3 0:44", "04:30:44")); z = np.load("analysis/blends/data/clips-April.npz"); C = dict(zip([s[1:] for s in z["stem"]], rgb(z["whole"]))); seen, first = [], set()
for w, n in sorted(rows):
    if n not in first: seen.append((dt.datetime.fromisoformat(w).timestamp(), n)); first.add(n)
c = np.array([C[n] for _, n in seen if n in C]); s = np.array([w for w, n in seen if n in C]); d = np.abs(np.diff(c, axis=0)).max(1)[np.diff(s) < 60]; r = np.random.default_rng(0); q = [np.abs(np.diff(c[r.permutation(len(c))], axis=0)).max(1).mean() for _ in range(1000)]
L = {x["number"]: x["transcript"] for x in csv.DictReader(open("transcripts/twitter/april-10.csv", encoding="utf-8"))}; txt = "".join(L[n] for _, n in seen if n in L)
print(f"10 April: {len(rows)} rows listed, {len(seen)} different numbers, {len(c)} held. Largest change of a channel from one clip to the next: mean {d.mean():.1f} levels of 255 in posting order, {np.mean(q):.1f} in 1,000 random orders (least {min(q):.1f}). {len({tuple(x) for x in z['whole']})} different colours in 932 clips. Letters in that order: the same twice running {sum(x == y for x, y in zip(txt, txt[1:]))} times, {len(txt) / 36:.1f} expected"); open(O + "april-10-in-order.txt", "w").write(txt + "\n")
fig, ax = plt.subplots(3, 1, figsize=(9, 3.6))
for a, x, tt in zip(ax, (c, c[np.argsort([int(n) for _, n in seen if n in C])], c[r.permutation(len(c))]), ("In the order they were posted", "In the order of the numbers in their names", "In a random order")): a.imshow(np.repeat(x[None].astype(np.uint8), 40, 0), aspect="auto", interpolation="nearest"); a.axis("off"); a.set_title(tt, loc="left", fontsize=14)
fig.tight_layout(); fig.savefig(O + "april-10-order.png", dpi=100)
# 6. STRAND: do the two saved copies sit where extra's picture has them, and is there a gap at number 63?
for i in (0, 1): d = np.abs(u[i * 1500:i * 1500 + 1500] - Z[f"st{i}"]).max(1); r = [np.abs(u[p:p + 1500] - Z[f"st{i}"]).max(1).mean() for p in range(3000, 290000, 997)]; print(f"STRAND {i}: mean difference from extra's picture at its place {d.mean():.1f} levels, elsewhere {np.median(r):.1f} (least {min(r):.1f})")
b = [float(u[k * 1500:k * 1500 + 1500].max(1).mean()) for k in range(199)]; print("   brightness of places 61 to 65:", [round(x, 1) for x in b[61:66]], "; darkest place of 0 to 100:", int(np.argmin(b[:101])))
# 7. POINT: a ball fitted to the colours, and the steps from one clip to the next, in the order of the series
z = np.load("analysis/blends/data/clips-POINT.npz"); C = dict(zip([str(s).lstrip("♐") for s in z["stem"]], rgb(z["whole"]))); P = {int(r["position"]): C.get(r["file"][:-4]) for r in csv.DictReader(open("transcripts/twitter/point-positions.csv", encoding="utf-8"))}; P = {k: v for k, v in P.items() if v is not None}
n = np.array(sorted(P)); p = np.array([P[k] for k in n]); A = np.c_[2 * p, np.ones(len(p))]; x = np.linalg.lstsq(A, (p ** 2).sum(1), rcond=None)[0]; m = x[:3]; R = (x[3] + m @ m) ** .5; d = np.linalg.norm(p - m, axis=1); e = (p - m) / d[:, None]; g = e.mean(0); g /= np.linalg.norm(g); s = np.linalg.norm(np.diff(p, axis=0), axis=1)[np.diff(n) == 1]; r = np.random.default_rng(0)
print(f"POINT: {len(p)} clips. Ball fitted: centre {m.round(0)}, radius {R:.0f}; middle 90% of the clips lie {np.percentile(d, 5):.0f} to {np.percentile(d, 95):.0f} from it; {100 * ((e @ g) > 0).mean():.0f}% on one side of the centre, facing {g.round(2)}. Step to the next clip: median {np.median(s):.1f} levels ({len(s)} pairs); between random clips {np.median(np.linalg.norm(p - p[r.permutation(len(p))], axis=1)):.0f}")
# the community's flat picture has 44 pixels for each number and so the colours of all 5,804 clips
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].reshape(-1, 44, 4); full = (T[..., 3] > 0).mean(1); F = np.median(T[..., :3], 1); ok = full > .5; print(f"   community picture: {ok.sum()} numbers with a colour, {(~ok).sum()} without, {((full > 0) & (full < 1)).sum()} only partly filled; saved clips against it: median difference {np.median(np.abs(F[n] - p).max(1)):.1f} levels, against the next number {np.median(np.abs(F[np.minimum(n + 1, 5818)] - p).max(1)):.1f}")
def ball(p):
    x = np.linalg.lstsq(np.c_[2 * p, np.ones(len(p))], (p ** 2).sum(1), rcond=None)[0]; m = x[:3]; R = (x[3] + m @ m) ** .5; d = np.linalg.norm(p - m, axis=1); e = (p - m) / d[:, None]; g = e.mean(0); g /= np.linalg.norm(g); return m.round(0), round(float(R)), [round(float(np.percentile(d, k))) for k in (5, 50, 95)], round(float(((e @ g) > 0).mean()), 3), g.round(2)
for nm, q in (("all", F[ok]), ("numbers 0 to 2561, not held", F[:2562][ok[:2562]]), ("2562 to 5818", F[2562:][ok[2562:]])): print("   ball,", nm, len(q), ball(q))
q = F[ok].astype(float); s = np.linalg.norm(np.diff(F, axis=0), axis=1)[ok[1:] & ok[:-1]]; print("   step to the next clip, all:", round(float(np.median(s)), 1), "; between random clips", round(float(np.median(np.linalg.norm(q - q[r.permutation(len(q))], axis=1)))))
