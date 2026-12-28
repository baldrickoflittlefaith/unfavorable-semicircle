#!/usr/bin/env python3
"""Where the level round which the wave moves (DC offset) jumps in the long BRILL 49999, and whether the jumps stand on the grid of blocks and at the joins of the two maps.
Fixed before running: level = mean over 0.4 s; jump = level after minus level before; the 40 largest jumps of each side, 1 s or more apart, their time set to the steepest 10 ms;
counted: within 25 ms of a place of the grid (chance 6 %), within 0.1 s of a join of the left map and of the right map; control: the same times moved by 1 to 300 s, 300 times.
Usage: nice python -B analysis/brill49999-page/offset.py TEMP > analysis/brill49999-page/offset.txt"""
import sys, numpy as np
s = np.memmap(sys.argv[1]+"/s.raw", np.int16, "r").reshape(-1, 2); B, P0, n = .78331644, .71512, 441; H = "analysis/brill-blocks/"
R = [l.split() for l in list(open(H+"placed.tsv"))[1:]]; L = [l.split() for l in list(open(H+"smap.tsv"))[1:]]
J = {"left map": np.array(sorted({P0+x*B for l in L if float(l[6]) >= .035 for x in (int(l[0]), int(l[1])+1)})), "right map": np.array(sorted({P0+x*B for l in R for x in (int(l[0]), int(l[1])+1)}))}
near = lambda t, j: np.abs(np.asarray(t)[:, None]-j[None]).min(1)
T = {}
for ch, name in ((0, "left"), (1, "right")):
    m = np.array([s[i*n:(i+1)*n, ch].astype(float).mean() for i in range(len(s)//n)])/32768; c = np.cumsum(np.r_[0, m]); w = 40
    i = np.arange(w, len(m)-w); d = (c[i+w]-2*c[i]+c[i-w])/w; pick = []
    for j in np.argsort(-np.abs(d)):
        if all(abs(i[j]-q) >= 100 for q, _ in pick): pick.append((i[j], d[j]))
        if len(pick) == 40: break
    t = []
    for q, v in pick:
        z = np.arange(q-15, q+16); z = z[(z > 5) & (z < len(m)-5)]; e = [(c[x+5]-2*c[x]+c[x-5])*np.sign(v) for x in z]; t.append(z[int(np.argmax(e))]/100)
    T[name] = t = np.array(t); g = np.abs((t-P0)/B-np.round((t-P0)/B))*B
    print(f"{name}: jumps of {abs(pick[-1][1]):.3f} to {abs(pick[0][1]):.3f} of full scale; on the grid within 25 ms {np.sum(g < .025)} of 40")
    rng = np.random.default_rng(1)
    for k, j in J.items():
        q = [np.sum(near((t+x) % 1324, j) < .1) for x in rng.uniform(1, 300, 300)]; print(f"   within 0.1 s of a join of the {k}: {np.sum(near(t, j) < .1)}; moved copies mean {np.mean(q):.1f}, highest {max(q)}")
    print("   ", " ".join(f"{int(x//60)}:{x%60:05.2f}({v:+.2f}{'g' if y < .025 else ''})" for x, y, v in sorted(zip(t, g, [v for _, v in pick]))))
print("jumps of the right side with one of the left side within 50 ms:", np.sum(near(T["right"], T["left"]) < .05))
