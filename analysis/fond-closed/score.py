"""What 9 of 10 starts agree on, and the marks of CHECKS.txt. Run: python3 score.py WORK NAME ...; writes agreed.npz beside the runs"""
from closed import *
W = pathlib.Path(sys.argv[1]); PUB = np.load(W / "fond-fill.npz"); MID = EDGE[:, 1:] + .5 * STEP[AX]
def agreed(runs):
    own = np.stack([r["own"] for r in runs]); wd = np.stack([r["wd"] for r in runs]); out = np.full(own.shape[1], -1); w = np.zeros(own.shape[1], int)
    for i in range(own.shape[1]):
        v = own[:, i] * 2 + wd[:, i]; v = v[own[:, i] >= 0]
        if len(v) >= .9 * len(runs):
            u, c = np.unique(v, return_counts=True); j = c.argmax()
            if c[j] >= .9 * len(runs): out[i] = u[j] // 2; w[i] = u[j] % 2
    return out, w
for name in sys.argv[2:]:
    d = W / name; l = np.load(d / "list.npz"); runs = [np.load(p) for p in sorted(d.glob("run-*.npz"))]; own, wd = agreed(runs); w = own >= 0; ins = np.stack([np.unpackbits(r["inside"])[:M] for r in runs]).mean(0)
    np.savez(d / "agreed.npz", own=own, wd=wd, inside=ins); u, c = np.unique(np.searchsorted(np.arange(1), []) if not w.any() else np.sort(np.stack([BOX[own[w]], np.roll(BOX[own[w]], -1, 1)], 2).reshape(-1, 2), 1) @ [n**3, 1], return_counts=True)
    print(f"{name}: starts {len(runs)}, squares placed by 9 of 10: {w.sum()} of 7600; in single starts {[int((r['own'] >= 0).sum()) for r in runs]}; sides used once {(c == 1).sum()}, twice {(c == 2).sum()}, more often {(c > 2).sum()}; rising {bool((np.diff(own[w]) > 0).all())}")
    if "truth" in l:
        t = l["truth"]; tb = np.unique(BOX[t]); fb = np.unique(BOX[own[w]]); near_ = np.linalg.norm(MID[own[w]] - MID[t[w]], axis=1) <= 1
        print(f"   boxes of the true surface {len(tb)}, found {np.isin(tb, fb).mean():.4f}; found boxes that are right {np.isin(fb, tb).mean():.4f}; squares right {(own == t).mean():.4f} of all, {(own[w] == t[w]).mean():.4f} of the placed, within one box {near_.mean():.4f}")
    if name.startswith("fond"):
        cor = corners(l["c"]); full = corners(colours()); 
        if "hidden" in l:
            h = l["hidden"]; pub = np.full(7600, -1); pub[PUB["face"]] = PUB["rank"]; e = np.linalg.norm(MID[own[h]] - MID[pub[h]], axis=1); e[own[h] < 0] = 99
            z = np.setdiff1d(PUB["face"], h); j = np.searchsorted(z, h); a = z[np.maximum(j - 1, 0)]; b = z[np.minimum(j, len(z) - 1)]; q = np.where(h - a <= b - h, a, b); g = np.linalg.norm(MID[pub[q]] - MID[pub[h]], axis=1)
            print(f"   M1 hidden squares {len(h)}: predicted {(own[h] >= 0).mean():.4f}, same edge {(e == 0).mean():.4f}, within one box {(e <= 1).mean():.4f}; simple guess (nearest placed square of the list) within one box {(g <= 1).mean():.4f}")
            V, N = known(own, wd, cor); ang = []; agu = []
            for i, qq in zip(h, q):
                if own[i] < 0: continue
                for o, out in ((own[i], ang), (pub[qq], agu)):
                    f = BOX[o, WIND[wd[i]]]; P = np.stack([f // n**2, f // n % n, f % n], 1) + .5 - O; r = np.linalg.norm(P, axis=1); x = np.isfinite(full[i, :, 0]); s = np.degrees(np.arccos(np.clip((full[i] * P / r[:, None]).sum(1), -1, 1))) * np.pi / 180 * r; out += list(s[x])
            print(f"   hidden colors against the predicted boxes, distance in boxes: median {np.median(ang):.2f}, under one box {np.mean(np.array(ang) < 1):.4f} of {len(ang)}; simple guess {np.median(agu):.2f}, {np.mean(np.array(agu) < 1):.4f}")
        print(f"   {'M2 ' if name == 'fond' else ''}placed {w.sum()}; published squares placed at the same edge: {(own[PUB['face']] == PUB['rank']).mean():.4f}")
