"""python halves.py : each half of the panel alone, the whole cell claim1, fine smoothing. See CHECKS.txt."""
import sys; sys.argv = ["x", "9", "18", "0", "1", "/dev/null"]
import torch, search as s; from search import *
G = "cuda"; D = 4; S = Cell("halves", 53.9, -73.3); out = {h: [] for h in SIDE}; U = {h: SIDE[h](fx) for h in SIDE}
for sc in 9 * 1.04 ** np.arange(19):
    sm, rs, md = S.smooth(5 * sc, HALF + 350 * sc); m2 = int((HALF + 350 * sc) / (sc * D)); g = md + np.arange(-m2, m2 + 1) * sc * D / rs; f = field(sm); yy, xx = np.meshgrid(g, g, indexing="ij")
    T = (N.map_coordinates(f.real, [yy, xx], order=1) + 1j * N.map_coordinates(f.imag, [yy, xx], order=1)).astype(np.complex64); E = (np.abs(T) ** 2).astype(np.float32); floor = float(E.mean() / 4); n = F.next_fast_len(len(g) + 96)
    FT = torch.fft.fft2(torch.from_numpy(T).to(G), (n, n)); FE = torch.fft.rfft2(torch.from_numpy(E).to(G), (n, n)); lim = int(HALF / (sc * D)); o = m2 - lim; span = 2 * lim + 1
    for m in (0, 1):
        for a in range(0, 360, 3):
            gx, gy = place(fx, fy, a, m); ix, iy = np.rint(gx / D).astype(int) % n, np.rint(gy / D).astype(int) % n
            for h, u in U.items():
                j = torch.from_numpy(iy[u] * n + ix[u]).to(G); k = torch.zeros(n * n, device=G).index_add_(0, j, torch.ones(len(j), device=G)).view(n, n); v = turnfield(Fi["black"][u], a, m).astype(np.complex64)
                t = torch.zeros(n * n, dtype=torch.complex64, device=G).index_add_(0, j, torch.from_numpy(v).to(G)).view(n, n); den = torch.fft.irfft2(FE * torch.fft.rfft2(k).conj(), (n, n))[o:o + span, o:o + span].clamp_min(floor * u.sum()).sqrt()
                c = torch.fft.ifft2(FT * torch.fft.fft2(t).conj())[o:o + span, o:o + span].real / den / float(np.sqrt((np.abs(v) ** 2).sum())); z, i = c.reshape(-1).max(0); i = int(i); out[h].append((float(z), float(sc), a, m, (i % span - lim) * sc * D, (i // span - lim) * sc * D))
os.remove("%s/cells/r%g_halves.bin" % (WORK, LO))
for h in out:
    L = sorted(out[h], reverse=True); top = []
    for r in L:
        if not any(same(r, t) for t in top): top.append(r)
    print(h, "half alone, %d turns and scales, every place:" % len(L)); [print("  %.3f at %.1f m per pixel, turn %d, mirrored %d, %.1f km east, %.1f km south of the cell's middle" % (*r[:4], r[4] / 1e3, r[5] / 1e3)) for r in top[:4]]
