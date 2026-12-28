"""The same as resized.py with its inner loop on the graphics card (torch); give W and stretch as well to run only one, for comparison. Check 3: columns of a picture against columns of MOTH laid out at many widths, stretched by any amount. nice python -B analysis/cullet-moth/resized_gpu.py TARGET [W STRETCH]"""
from search import *; from PIL import Image; import torch; Image.MAX_IMAGE_PIXELS = None
tn = sys.argv[1]; U = moth_uv()[::3]; U = np.r_[U, U[:400000]]; NR = PERIOD // 3
W = [99, 297, 891, 1782, 2673, 1336.5, 445.5, 192, 160, 320, 333.33, 500, 640, 166.67]; SS = np.exp(np.arange(np.log(.125), np.log(8), .04)); H = 113
if tn == "COMPOSITE": P = np.array(Image.open(DOCS + "/MOTH_composite.full.png").convert("RGB")).astype(np.float32); W = [15969 / 6, 2673]; P = P[:, ::1]
elif tn == "THUMB": P = np.array(Image.open(DOCS + "/MOTH_composite.png").convert("RGB")).astype(np.float32); W = [15969 / 6, 2673]; H = len(P); SS = np.r_[SS, 2744 / len(P)]
else: X = steps(tn)[:86880]; P = X[: len(X) // 192 * 192].reshape(-1, 192, 3)
if tn != "THUMB": SS = np.r_[SS, 1.]
r0 = np.linspace(0, len(P) - H, 4).astype(int) if len(P) > H else [0]; cx = ((np.arange(8) + .5) / 8 * P.shape[1]).astype(int); Y = np.stack([P[r:r + H, c] for r in r0 for c in cx]); Y = Y - Y.mean(1, keepdims=True); v = (Y ** 2).mean(1).sum(1); best = np.zeros((len(Y), 5))
if len(sys.argv) > 2: W = [float(sys.argv[2])]; SS = [float(sys.argv[3])]
G = "cuda"; Ug = torch.tensor(U, device=G); vg = torch.tensor(v, device=G, dtype=torch.float32); TT = {d: torch.tensor(Y[:, ::d].transpose(1, 0, 2).reshape(H, -1).astype(np.float32) / H, device=G) for d in (1, -1)}; BL = 200000; t0 = time.time()
for w in W:
    ph = (np.arange(8 if w < 300 else 32) + .5) / (8 if w < 300 else 32) * w; R = int(NR / w); base = (np.arange(R)[:, None] * w + ph).ravel(); bg = torch.tensor(base, device=G, dtype=torch.float64)
    for s in SS:
        off = np.floor(s * np.arange(H) + 1e-9)
        if tn != "THUMB" and off[-1] * w > 1.9 * NR: continue
        og = torch.tensor(off * w, device=G, dtype=torch.float64); top = {d: [] for d in TT}
        for z0 in range(0, len(base), BL):
            M = Ug[(bg[z0:z0 + BL, None] + og).long() % NR]; M = M - M.mean(1, keepdim=True); a = (M[..., 0] ** 2).mean(1) + 1e-3; b = (M[..., 1] ** 2).mean(1) + 1e-3; c = (M[..., 0] * M[..., 1]).mean(1); det = a * b - c * c
            for d, T in TT.items():
                p = (M[..., 0] @ T).reshape(len(M), -1, 3); q = (M[..., 1] @ T).reshape(len(M), -1, 3); r = ((p * p).sum(2) * b[:, None] + (q * q).sum(2) * a[:, None] - 2 * (p * q).sum(2) * c[:, None]) / det[:, None] / vg
                z, j = r.max(0); top[d].append((z.cpu().numpy(), j.cpu().numpy() + z0))
        for d, L in top.items():
            Z = np.stack([l[0] for l in L]); J = np.stack([l[1] for l in L]); k = Z.argmax(0)
            for g in range(len(Y)):
                if Z[k[g], g] > best[g, 0]: best[g] = Z[k[g], g], w, s * d, base[J[k[g], g]], g
np.save(TMP + f"/r_{tn}.npy", best); print("%.0f s, at most %.1f GB on the card" % (time.time() - t0, torch.cuda.max_memory_allocated() / 1e9), file=sys.stderr)
print("%s: rows used %d of %d, %d column windows | best R2 %.3f, median %.3f" % (tn, H, len(P), len(Y), best[:, 0].max(), np.median(best[:, 0])))
print("   best five (R2, W, stretch, start):", [tuple(np.round(b[:4], 3).tolist()) for b in best[best[:, 0].argsort()[::-1][:5]]], flush=True)
