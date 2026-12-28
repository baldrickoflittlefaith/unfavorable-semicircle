"""U1, U2: flat areas of red.   nice PYTHON -B analysis/breadth-dither/levels.py WORK2 > analysis/breadth-dither/levels.txt   (WORK2: folder for maps.npz, used by analysis/breadth-hidden/compare.py)   Writes analysis/breadth-dither/breadth-red-levels.png"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from lowred import *; from PIL import Image, ImageDraw, ImageFont; import matplotlib
def label(H, slack):
    ok = H >= 0; s, n = share(np.isin(H, (0, 1, 5)), ok); u, _ = share(H == 6, ok); full = n > 24.5; a, b = (s < slack + .5) & full, (u < slack + .5) & full; return np.where(a & (s <= u), 0, np.where(b & (u < s), 2, 1))        # 0 = red 0, 1 = open, 2 = red 1 or more
def gaps(L):
    g = []
    for c in range(1, 1023): z, o = np.flatnonzero(L[:, c] == 0), np.flatnonzero(L[:, c] == 2); g += [int(np.abs(o - y).min()) for y in z] if len(o) else []
    return np.percentile(g, (1, 10, 50)).round(1).tolist() if g else None
if __name__ == "__main__":
    F = family(); REF = p1(H0); keep = None
    for n in (6, 8, 10, 12, 20):
        r = []
        for pn, a in F:
            S = six(times(a, n)); H = spoil(S, rng)
            if (S[:, 1:-1] == -2).mean() > .05 or max(abs(x - y) for x, y in zip(p1(H), REF)) >= .08: continue
            L = label(H, 2); t = a[..., 0]; z, o = L == 0, L == 2; r.append((z.mean(), o.mean(), (t[z] == 0).mean() if z.any() else np.nan, (t[o] >= 1).mean() if o.any() else np.nan, gaps(L) if z.any() and o.any() else None))
            if keep is None and z.mean() > .08 and o.mean() > .08: keep = (a, H, L, pn, n)
        ok = np.array([x[:4] for x in r]); lab = ok[:, 0] + ok[:, 1]; right = np.nansum(np.nan_to_num(ok[:, :2] * ok[:, 2:]).sum(1)) / lab.sum()
        print(f"U1 {n} passes, {len(r)} pictures by us meeting P1: labelled 0 {ok[:, 0].mean():.3f}, 1 or more {ok[:, 1].mean():.3f}; right {np.nanmean(ok[:, 2]):.3f}, {np.nanmean(ok[:, 3]):.3f}; all labelled places right {right:.3f}, lowest picture {np.nanmin(np.nan_to_num(ok[:, :2] * ok[:, 2:]).sum(1) / np.maximum(lab, 1e-9)):.3f} | U2 distances (1st, 10th, 50th of 100):", [x[4] for x in r if x[4]])
    X = np.full(H0.shape, -1); X[H0 >= 0] = rng.permutation(H0[H0 >= 0])
    for sl in (0, 1, 2): L = label(H0, sl); Q = label(X, sl); print(f"BREADTH, up to {sl} other readings: 0 {np.mean(L == 0):.3f}, 1 or more {np.mean(L == 2):.3f}, open {np.mean(L == 1):.3f}; shuffled labelled {np.mean(Q != 1):.4f}; U2 distances {gaps(L)}")
    L = label(H0, 0); np.savez(sys.argv[1] + "/maps.npz", M=(L - 1.)[None]); np.save("analysis/breadth-dither/red-levels.npy", L.astype(np.uint8))
    C = np.array([[38, 84, 124], [70, 70, 70], [239, 160, 90]], np.uint8); FT = ImageFont.truetype(matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf", 18); tr = np.where(keep[0][..., 0] == 0, 0, 2); P = [("BREADTH's second picture: blue = red was 0 there; orange = red was 1 or a little more, and even; gray = not known", L), ("Control: BREADTH's pixels in random order", label(X, 0)), (f"Test picture made by this project: true red before sharpening (blue 0, orange 1 or more)", tr), (f"The same test picture after {keep[4]} passes of sharpening and loss of pixels, calculated like BREADTH", keep[2])]
    im = Image.new("RGB", (1576, len(P) * 434 + 10), (12, 12, 12)); d = ImageDraw.Draw(im)
    for i, (t, m) in enumerate(P): d.text((20, 10 + i * 434), t, font=FT, fill=(205, 205, 205)); im.paste(Image.fromarray(C[m]).resize((1536, 384), 0), (20, 38 + i * 434))
    im.save("analysis/breadth-dither/breadth-red-levels.png", optimize=True); print("test picture:", keep[3])
