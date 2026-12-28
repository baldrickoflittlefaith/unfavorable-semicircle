"""coordinator_check.py : written apart from the search. HARVEST's bottom panel against the satellite cut of the place found (satellite-cut.png, 700 x 301, the panel's own frame).
Map: 1 where HARVEST is black (all channels under 30). Places in white specks (more than 30% bright blue within 11 x 11) are left out. Picture: green of the satellite cut. Both less their average over 25 pixels, smoothed by 1.5.
Compared at the true place, at all shifts of 30 pixels or more (steps of 7 down, 13 across, overlapping part only), and mirrored or turned at all shifts in the same steps within 100 pixels.
At least 2,000 places must overlap (8,000 in a first run, which left the second comparison empty).
Second run: dry land only, water = blue over red in the satellite cut, widened by 6 pixels (90 m). No water map is used."""
import numpy as np; from PIL import Image; from scipy import ndimage as N
r = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); r = r[:, np.arange(750) % 15 != 8][326:627].astype(float)
s = np.asarray(Image.open("analysis/harvest-place/satellite-cut.png").convert("RGB")).astype(float); print(r.shape, s.shape)
blk = (r.max(2) < 30).astype(float); ok = N.uniform_filter((r[..., 2] > 127).astype(float), 11) < .3; ok[:, 632:] = False; ok[:4] = False
water = s[..., 2] > s[..., 0]; dry = ~N.binary_dilation(water, iterations=6)
def norm(a, m): f = lambda g: N.gaussian_filter(a*m, g)/np.maximum(N.gaussian_filter(m.astype(float), g), 1e-3); return f(1.5)-f(25)
def run(name, use):
    P = norm(blk, ok); g = s[..., 1]
    def at(G, U, dy, dx):
        H, W = P.shape; a = slice(max(0, dy), H+min(0, dy)), slice(max(0, dx), W+min(0, dx)); b = slice(max(0, -dy), H+min(0, -dy)), slice(max(0, -dx), W+min(0, -dx)); m = ok[a] & U[b]
        return np.corrcoef(P[a][m], G[b][m])[0, 1] if m.sum() > 2000 else np.nan
    G = norm(g, use); z = at(G, use, 0, 0); w = np.array([at(G, use, y, x) for y in range(-98, 99, 7) for x in range(-299, 300, 13) if y*y+x*x >= 900]); w = w[np.isfinite(w)]
    print("%s: %d places, likeness %.3f; %d wrong shifts: mean %.3f, spread %.3f, highest %.3f" % (name, (ok & use).sum(), z, len(w), w.mean(), w.std(), w.max()))
    for n, t in (("mirrored left-right", lambda v: v[:, ::-1]), ("mirrored top-bottom", lambda v: v[::-1]), ("turned by 180 degrees", lambda v: v[::-1, ::-1])):
        q = np.array([at(t(G), t(use), y, x) for y in range(-98, 99, 7) for x in range(-91, 92, 13)]); print("   %s: highest of %d shifts %.3f" % (n, np.isfinite(q).sum(), np.nanmax(q)))
run("everything", np.ones(blk.shape, bool)); run("dry land only", dry)
