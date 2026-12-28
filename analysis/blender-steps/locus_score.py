"""LOCUS's squares by their place in a 4 x 4 x 4 block of the last grid, against the chains of locus_gen.py after the same noise and placing.   nice PYTHON -B analysis/blender-steps/locus_score.py WORK REMESH_WORK > analysis/blender-steps/locus_score.txt"""
import sys, glob, os; sys.path.insert(0, "analysis/remesh-order"); import rule, numpy as np
S, W = sys.argv[1:3]; PRE = sys.argv[3] if len(sys.argv) > 3 else "lg"; H = 158.11 / 128; N = np.load(W + "/noise.npz"); r = np.random.default_rng(3); R = rule.remesh(7); n = 128
def fold(e): e = e[e >= 0]; d, x, y, z = np.unravel_index(e, (3, n, n, n)); f = np.zeros((3, 4, 4, 4)); np.add.at(f, (d, x % 4, y % 4, z % 4), 1); return f / f.mean()
def box(m): u = (m / 4) % 1; w = np.abs(u - .5); return ((w < .125).all(1).mean() * 64, (w > .375).all(1).mean() * 64)
L = np.load(W + "/locus-7-remesh.npz"); e = L["e"]; F = fold(e); a, b = fold(e[:len(e) // 2]), fold(e[len(e) // 2:]); c = lambda x, y: float(np.corrcoef(x.ravel(), y.ravel())[0, 1]); import fit
m = fit.put(np.load(W + "/locus.npz")["P"].astype(float).mean(1), L["p"], 7); print(f"LOCUS: contrast {F.std():.2f}; first half against second {c(a, b):.3f}; middle box and corners, times even: %.2f %.2f" % box(m))
sym = lambda f: (f + f[:, ::-1, :, :]) / 2; out = []
for f in sorted(glob.glob(S + "/" + PRE + "-*.npz")):
    P = np.load(f)["P"].astype(float).mean(1); P = P + r.multivariate_normal(np.zeros(3), N["mid"], len(P)) / H
    if len(P) > 700000: print(os.path.basename(f), len(P), "too long, left out"); continue
    e, _ = rule.chain(P, R, 1., 0, 1); G = fold(e); out.append((c(F, G), G.std(), *box(P), len(P), len(P) / max(1, len(np.unique((P // 4).astype(int), axis=0))), os.path.basename(f)[3:-4])); print("%.3f contrast %.2f middle %.2f corners %.2f faces %d, a cube %.0f  %s" % out[-1], flush=True)
out.sort(reverse=True); print("best five:"); [print("   %.3f contrast %.2f middle %.2f corners %.2f faces %d, a cube %.0f  %s" % o) for o in out[:5]]
