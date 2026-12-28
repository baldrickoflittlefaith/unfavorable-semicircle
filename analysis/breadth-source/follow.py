"""Stage B at 2,048 wide.   nice TORCH -B analysis/breadth-source/follow.py WORK > analysis/breadth-source/follow.txt   (after cuts.py)"""
from exact import *
r = np.load(W + "/cuts.npz")["r"][:, 0]; P = [i for i in range(len(L)) if L[i]["kind"] == "p"]; own = [i for i in P if L[i]["group"] == "own picture"]; top = sorted(P, key=lambda i: -r[i])[:150]; X = Exact(torch.stack([H0, torch.roll(H0, (42, 318), (0, 1))])); out = []; n = 0
for i in sorted(set(own + top)):
    a = np.load(f"{W}/c/{L[i]['number']}.npy"); x = torch.tensor(a, device=D).permute(2, 0, 1).float()[None]; h, w = a.shape[:2]
    for m in (1024, 2048):
        k = round(h * m / w)
        if not 128 <= k <= 4096 or w == m: continue
        V = [("repeated", F.interpolate(x, (k, m), mode="nearest")[0])] if m == 2048 or i in own else []
        if m == 2048: V.append(("smooth", torch.round(F.interpolate(x, (k, m), mode="bicubic", antialias=True, align_corners=False)[0].clamp(0, 255))))
        for nm, y in V: b, q = X.run(y); n += 1; out.append((round(b[0].item(), 4), round(b[1].item(), 4), L[i]["group"], L[i]["name"], m, nm, *q[0].tolist()))
print(len(set(own + top)), "pictures,", len(own), "of them own,", n, "enlargements; highest for the shifted copy", max(o[1] for o in out)); print("score, shifted copy, picture, width, enlargement, channel, darkening step, way round, row, column"); [print(*o, sep=" | ") for o in sorted(out, reverse=True)[:10]]; print("HARVEST's flag:"); [print(*o, sep=" | ") for o in out if "flag" in o[3]]
