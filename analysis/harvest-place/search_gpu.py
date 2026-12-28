"""python search_gpu.py LOW HIGH PART PARTS OUT : search.py with its first stage on the graphics card (same places, turns, scales and formula). `compare` as OUT: prints both versions for the first cell."""
import torch, search as s
from search import *
G = "cuda"
def coarse(S):
    best = {(q, h): [] for q in A for h in SIDE}
    for sc in SC:
        sm, rs, md = S.smooth(10 * sc, HALF + 350 * sc); m2 = int((HALF + 350 * sc) / (sc * D)); g = md + np.arange(-m2, m2 + 1) * sc * D / rs
        f = field(sm); yy, xx = np.meshgrid(g, g, indexing="ij"); T = (N.map_coordinates(f.real, [yy, xx], order=1) + 1j * N.map_coordinates(f.imag, [yy, xx], order=1)).astype(np.complex64)
        M = len(g); E = (np.abs(T) ** 2).astype(np.float32); floor = float(E.mean() / 4); n = F.next_fast_len(M + 48); FT = torch.fft.fft2(torch.from_numpy(T).to(G), (n, n)); FE = torch.fft.rfft2(torch.from_numpy(E).to(G), (n, n)); lim = int(HALF / (sc * D)); o = m2 - lim; span = 2 * lim + 1
        for m in (0, 1):
            for a in ANG:
                gx, gy = place(cx, cy, a, m); ix, iy = np.rint(gx / D).astype(int) % n, np.rint(gy / D).astype(int) % n
                for h in SIDE:
                    u = SIDE[h](cx); j = torch.from_numpy(iy[u] * n + ix[u]).to(G); k = torch.zeros(n * n, device=G).index_add_(0, j, torch.ones(len(j), device=G)).view(n, n)
                    den = torch.fft.irfft2(FE * torch.fft.rfft2(k).conj(), (n, n))[o:o + span, o:o + span].clamp_min(floor * u.sum()).sqrt()
                    for q in A:
                        v = turnfield(C[q][u], a, m).astype(np.complex64); t = torch.zeros(n * n, dtype=torch.complex64, device=G).index_add_(0, j, torch.from_numpy(v).to(G)).view(n, n)
                        c = torch.fft.ifft2(FT * torch.fft.fft2(t).conj())[o:o + span, o:o + span].real / den / float(np.sqrt((np.abs(v) ** 2).sum() + 1e-9))
                        z, i = c.reshape(-1).max(0); i = int(i); best[q, h].append((float(z), sc, a, m, (i % span - lim) * sc * D, (i // span - lim) * sc * D))
    return best
if __name__ == "__main__":
    cells = [l.split("\t") for l in open(HERE + "/cells.tsv").read().split("\n")[1:] if l][PART::PARTS]
    if OUT == "compare":
        S = Cell("cmp", float(cells[0][2]), float(cells[0][3])); t = time.time(); a = coarse(S); t1 = time.time(); b = s.coarse(S)
        print("seconds %.0f and %.0f; largest difference %.6f; same places %.4f" % (t1 - t, time.time() - t1, max(abs(x[0] - y[0]) for k in a for x, y in zip(a[k], b[k])), np.mean([x[1:] == y[1:] for k in a for x, y in zip(a[k], b[k])]))); sys.exit()
    s.coarse = coarse; done = {l.split("\t")[0] for l in open(OUT)} if os.path.exists(OUT) else set()
    for c in cells:
        if c[0] in done: continue
        t = time.time(); r = s.run(c[0], float(c[2]), float(c[3]))
        with open(OUT, "a") as f: f.write("".join("\t".join("%.6g" % x if isinstance(x, float) else str(x) for x in l) + "\n" for l in r))
        print(c[0], c[1], "S %.3f" % max(x[5] for x in r), "%.0f s" % (time.time() - t), flush=True)
