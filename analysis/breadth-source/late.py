"""Added at the end: the project's true-size pictures of analysis/shared-sources/set.npz (BRING among them), which units.py lacks or keeps in another form.   nice TORCH -B analysis/breadth-source/late.py WORK > analysis/breadth-source/late.txt   (after cuts.py)"""
from exact import *; import cuts
z = np.load("analysis/shared-sources/set.npz", allow_pickle=True); X = Exact(torch.stack([H0, torch.roll(H0, (42, 318), (0, 1))])); C = cuts.Cuts(cuts.M[:25]); out = []; skip = []
for k in z.files:
    a = np.asarray(z[k])
    if a.ndim == 3 and a.shape[2] in (3, 4) and min(a.shape[:2]) >= 8: a = a.astype(float)
    else: skip.append(f"{k} {a.shape} {a.dtype}"); continue
    miss = np.isnan(a[..., :3]).any(2) | ((a[..., 3] == 0) if a.shape[2] == 4 else False); a = a[..., :3]
    if miss.any() and not miss.all(): from scipy.ndimage import distance_transform_edt as edt; j = edt(miss, return_indices=True)[1]; a = a[j[0], j[1]]
    if np.nanmax(a) <= 1.01: a = a * 255
    a = np.clip(np.rint(a), 0, 255).astype(np.uint8); x = torch.tensor(a, device=D).permute(2, 0, 1).float()[None]; h, w = a.shape[:2]; e = [-1., -1.]; r = np.full(25, -1.)
    for s, y in sizes(a): b = X.run(torch.round(y))[0].tolist(); e = [max(u, v) for u, v in zip(e, b)]; r = np.maximum(r, C.run(y)[0].cpu().numpy())
    for m in (1024, 2048):
        if 128 <= round(h * m / w) <= 4096: b = X.run(F.interpolate(x, (round(h * m / w), m), mode="nearest")[0])[0].tolist(); e = [max(u, v) for u, v in zip(e, b)]
    out.append((round(e[0], 4), round(e[1], 4), round(float(r[0]), 3), round(float(r[1:].max()), 3), k, w, h))
print(len(out), "pictures; left out:", skip); print("B, B for the shifted copy, A2, A2 highest of 24 shifted, name, width, height"); [print(*o, sep=" | ") for o in sorted(out, reverse=True)]
