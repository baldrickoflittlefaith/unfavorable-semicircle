"""Pictures that the search did not recognise, laid straight on the frames: pixel i of the picture, row by row, on frame i + s, in eight directions and with s from -3 to 3. The best of the 56 places is found from brightness,
then the colour order. The next best direction is given. For a neighbour's colour see F8.      OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/straight.py > analysis/composite-check/straight.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
def straight(name, P, ok, V):
    best = []
    for k in range(8):
        Q, o = turn(P, k), turn(ok, k); x = Q.reshape(-1, 3); m = np.flatnonzero(o.ravel()); b = []
        for s in range(-3, 4):
            i = m[(m + s >= 0) & (m + s < len(V))]; c = corr(x[i].mean(1), V[i + s].mean(1)); b.append((abs(c), c, s, k, i))
        best.append(max(b, key=lambda q: q[0]))
    best.sort(key=lambda q: -q[0]); a, c, s, k, i = best[0]; Q = turn(P, k); x = Q.reshape(-1, 3)[i]; v = verdict(x if c > 0 else 255 - x, V[i + s], i // Q.shape[1]); q = ["RGB".index(z) for z in v["best"]] if v["verdict"].startswith("EXCH") else [0, 1, 2]; W = V[:, q]
    at = np.full(Q.shape[:2], -1, np.int64); at.ravel()[i] = i + s; a2, n1, n2 = neighbours(at, Q, W, 1 if c > 0 else -1); w = W[a2.ravel()[i]]; d = np.abs(x - w)
    print(f"\n== {name}: {P.shape[1]} x {P.shape[0]}, {ok.sum()} pixels, {len(V)} frames\n   {TURNS[k]}{', INVERTED' if c < 0 else ''}, start {s:+d}, brightness {c:.4f}; next direction {TURNS[best[1][3]]} {best[1][1]:.4f}"
          f"\n   colours: {v['verdict']}, strength {v['colour']}, best {v['best']} {v['table'][v['best']]}, next {v['second']} {v['table'][v['second']]}, as it is {v['table']['RGB']}, strips {v.get('strips')}"
          f"\n   after correction: difference {d.mean():.2f}, likeness {np.mean([corr(x[:, c], w[:, c]) for c in range(3)]):.4f}, far {(d.max(1) > 24).mean():.4f}, pixels with the colour of the frame before {n1}, after {n2}; strength {[round(float(np.polyfit(w[:, c].astype(float), x[:, c].astype(float), 1)[0]), 3) for c in range(3)]}, raised by {[round(float(np.polyfit(w[:, c].astype(float), x[:, c].astype(float), 1)[1]), 1) for c in range(3)]}"
          f"\n   shown {len(np.unique(a2.ravel()[i])) / len(V):.2%} of the frames, places {i.min() + s} to {i.max() + s}", flush=True)
if __name__ == "__main__":
    for f, v in (("BREADTH_composite.full.jpg", "series/breadth-*.rgb"), ("STEM_Composite_by_hellajt.png", "one-offs/stem.rgb"), ("GOLDEN.png", "one-offs/golden.rgb"), ("GOLDEN_text.png", "one-offs/golden.rgb"), ("Harvest_composite_by_hellajt.png", "one-offs/harvest.rgb"), ("QUOT_composite.full.png", "one-offs/quot.rgb"), ("DIFF_6.full.png", "one-offs/diff.rgb"), ("FOLD_37.png", "one-offs/fold.rgb"), ("Broad_combined.full.png", "series/broad-*.rgb"),
                 ("ROOT-alpha.full.png", "one-offs/root.rgb"), ("574016_composite.full.png", "one-offs/574016.rgb"), ("DUAL_real.full.png", "series/dual-*.rgb"), *[("Locus_composite_by_hellajt.full.png", f"series/locus-{n}.rgb") for n in range(16)], ("ROOT-alpha.full.png", "series/locus-12.rgb"), ("Form0+1+2.png", "one-offs/form-*.rgb"), ("Cullet_composite.full.png", "one-offs/cullet.rgb")):
        P, ok = pic(D + f); straight(f"{f}, against {v}", P, ok, rgb(v))
