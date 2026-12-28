"""search(picture, map, middle x, y and half width in Mercator metres, scales) -> table of the best fits. See CHECKS.txt."""
from lib import *
ANG = np.arange(0, 360, 3)
def search(pic, mp, X, Y, half, scales, floor=None, sub=12500., keep=3, say=False, ang=ANG, mir=(0, 1)):
    """For every scale (ground metres at 54 N), stretch of about `sub` metres and list (0 whole, 1 left, 2 right): the best fit over all turns.
    Columns: list, scale, turn, mirrored, x, y (Mercator, middle of the picture), likeness, likeness of the other half there (best within 4 pixels, same sign; list 0: the smaller half)."""
    out = []
    for s in scales:
        t0 = time.time(); hx, hy = half if isinstance(half, tuple) else (half, half); sm = s * K; g = 2 * sm; r = int(pic.rad / 2) + 3; N0 = int(2 * max(hx, hy) / g) + 1; n = next(q for q in (512, 1024, 2048, 3072) if q >= min(3 * r + 64, 3072) and (q - 2 * r >= min(N0, 1400) or q == 3072)) if r < 400 else 3072
        U = max(4, min(int(np.ceil(sub * K / g)), n - 2 * r)); b = max(1, min((n - 2 * r) // U, int(np.ceil(N0 / U)))); V = b * U; nb, ny = int(np.ceil(2 * hx / g / V + 1e-6)), int(np.ceil(2 * hy / g / V + 1e-6))
        P0 = r
        for i in range(ny):
            for j in range(nb):
                x0, y0 = X - hx + (j * V - P0) * g, Y + hy - (i * V - P0) * g; B = Block(mp, x0, y0, sm, n, pic.lo, pic.hi, floor)
                best = torch.full((3, b * b), -1., device=G); info = torch.zeros((3, b * b, 3), device=G)
                for a, m in sorted(((a, m) for a in ang for m in mir), key=lambda t: (t[0] % 180, t)):
                    if True:
                        L, R, A = [v[P0:P0 + V, P0:P0 + V] for v in B.likeness(pic, a, m)]
                        for q, (S_, O) in enumerate(((A, None), (L, R), (R, L))):
                            z, at = S_.abs().reshape(b, U, b, U).permute(0, 2, 1, 3).reshape(b * b, U * U).max(1); up = z > best[q]
                            if not up.any(): continue
                            w = up.nonzero()[:, 0]; ty, tx = (w // b) * U + at[w] // U, (w % b) * U + at[w] % U; sg = S_[ty, tx].sign()
                            if O is None: h = torch.minimum(L[ty, tx] * sg, R[ty, tx] * sg)
                            else: d = torch.arange(-2, 3, device=G); h = (O[(ty[:, None, None] + d[None, :, None]).clamp(0, V - 1), (tx[:, None, None] + d[None, None]).clamp(0, V - 1)] * sg[:, None, None]).amax((1, 2))
                            best[q, w] = z[w]; info[q, w] = torch.stack([ty * V + tx + 0., h, torch.full_like(h, a + 1000. * m)], 1).float()
                bz, inf = best.cpu().numpy(), info.cpu().numpy()
                for q in range(3):
                    p = inf[q, :, 0].astype(int); ty, tx = p // V, p % V; x, y = x0 + (P0 + tx) * g, y0 - (P0 + ty) * g; ok = (abs(x - X) <= hx) & (abs(y - Y) <= hy)
                    out += [(q, s, inf[q, k, 2] % 1000, inf[q, k, 2] // 1000, x[k], y[k], bz[q, k], inf[q, k, 1]) for k in np.flatnonzero(ok)]
        if say: w = [o for o in out if o[1] == s]; print("scale %.1f m, grid %d, %d x %d blocks, %.0f s | best whole %.3f, left %.3f, right %.3f, best held out %.3f" % (s, n, nb, ny, time.time() - t0, *[max(o[6] for o in w if o[0] == q) for q in range(3)], max(o[7] for o in w if o[0])), flush=True)
    return np.array(out, np.float64)
def scales(lo, hi, step=1.04): return lo * step ** np.arange(int(np.log(hi / lo) / np.log(step) + 1e-6) + 1)
AX, AY = merc(54.0, -73.2); AH = 150e3 * K
def water_map():
    import subprocess; f = WORK + "/water_A.bin"; r = 40.; h = 178e3 * K; n = int(2 * h / r)
    if not os.path.exists(f): subprocess.run(["gdalwarp", "-q", "-overwrite", "-wm", "500", "-t_srs", "EPSG:3857", "-te", *map(str, (AX - h, AY - h, AX - h + n * r, AY - h + n * r)), "-ts", str(n), str(n), "-r", "near", "-srcnodata", "None", "-of", "ENVI", ROOT + "/work/harvest-place/water.vrt", f], check=True)
    a = np.fromfile(f, np.uint8).reshape(n, n); return Map((((a >= 50) & (a <= 100)) * 255).astype(np.uint8), AX - h, AY - h + n * r, r)
def light_map():
    f = WORK + "/s2cloudless-2020_3857_12_54_-73.2.npz"; g = WORK + "/light_A.npy"
    if not os.path.exists(g):
        im = np.load(f)["im"]; o = np.empty(im.shape[:2], np.uint8)
        for i in range(0, len(o), 512): o[i:i + 512] = im[i:i + 512].mean(2, dtype=np.float32)
        np.save(g, o)
    d = np.load(f); return Map(np.load(g), float(d["x"]), float(d["y"]), RES(12))
def near(pic, mp, x, y, s, a, m, floor=None, turns=(-3, -1.5, 0, 1.5, 3), sizes=(.96, .98, 1, 1.02, 1.04), px=4):
    "highest whole likeness within px pixels and a few degrees and per cent of a known pose; and the halves there"
    r = int(pic.rad / 2) + 3; w = px // 2; n = 2 * r + 2 * w + 2; n += n % 2; best = (-1,)
    for z in sizes:
        sm = s * z * K; o = r + w; B = Block(mp, x - o * 2 * sm, y + o * 2 * sm, sm, n, pic.lo, pic.hi, floor)
        for t in turns:
            L, R, A = [v[o - w:o + w + 1, o - w:o + w + 1] for v in B.likeness(pic, (a + t) % 360, m)]; i = int(A.abs().argmax()); v = float(A.flatten()[i])
            if abs(v) > best[0]: best = (abs(v), float(L.flatten()[i] * np.sign(v)), float(R.flatten()[i] * np.sign(v)), s * z, (a + t) % 360, x + (i % (2 * w + 1) - w) * 2 * sm, y - (i // (2 * w + 1) - w) * 2 * sm)
    return best
