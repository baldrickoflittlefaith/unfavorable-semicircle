"""Part 1b: five discs, both sides, three rounds averaged in the model's own units; outline, rows, controls.   nice PYTHON -B analysis/stem-blender/pooled.py WORK > analysis/stem-blender/pooled.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from square import *
S = dict(first=7, A=11225, B=13401, D=17023, E=19199, between=21375, F=23551)
def pieces(M, names="ABDEF"): return [M[r, S[k] + s:S[k] + s + 1024] for k in names for s in (0, 1024) for r in range(3)]
def pool(P, B):
    X = []; w = []
    for x in P: f, d = turn(B, x); X.append(f(x)[:, :2]); w.append(1 / d["k"] ** 2)
    X, w = np.array(X), np.array(w); w /= w.sum(); m = (w[:, None, None] * X).sum(0); s2 = (w[:, None, None] * (X - m) ** 2).sum((0, 2)).mean() * (w ** 2).sum() / (1 - (w ** 2).sum()); return m, s2, X, w
def chi(P, B): m, s2, *_ = pool(P, B); f, _ = turn(np.c_[m, 0 * m[:, 0]], B); e = ((f(B)[:, :2] - m) ** 2).sum(1) / s2; return e, m, s2, _
def report(P, out=True, names=None):
    e0, m, s2, _ = chi(P, sub); r = {}
    for n in names or MODELS:
        e = chi(P, MODELS[n])[0]; d = (e - e0).reshape(16, 64).mean(1); r[n] = (e.mean(), d.mean(), d.std(ddof=1) / 4)
        if out: print(f"   {n:48s} chi-square a place {e.mean():8.2f}   over the first {d.mean():8.2f} +- {d.std(ddof=1)/4:.2f}")
    return r, s2
def outline(P):
    """fourfold part of the outline: the outermost places (last row and last column of each block), r = r0 (1 + a cos 4(angle - corner))"""
    m, s2, X, w = pool(P, MODELS["square pressed to a circle"]); i = np.flatnonzero(np.abs(flat[:, :2]).max(1) > 1 - 1.5 / 16 / 2); t = MODELS["square pressed to a circle"][i, :2]
    def a(q): q = q[i] - q.mean(0); r = np.hypot(*q.T); th = np.arctan2(q[:, 1], q[:, 0]); A = np.c_[np.ones(len(i)), np.cos(4 * th) * -1, np.sin(4 * th)]; z = np.linalg.lstsq(A, r, rcond=None)[0]; return z[1] / z[0], z[2] / z[0]
    one = np.array([a(x) for x in X]); W_ = w / w.sum(); av = W_ @ one; se = np.sqrt((W_[:, None] ** 2 * (one - av) ** 2).sum(0) * len(w) / (len(w) - 1)); return av, se, {n: a(B[:, :2])[0] for n, B in MODELS.items() if len(B) == 1024}
def rows(q): q = q.reshape(4, 16, 16, 2); return np.linalg.norm(q[:, :, :2].mean((2)) - 0, axis=-1).mean(0)   # distance from the middle of each row's inner end
if __name__ == "__main__":
    M = rounds().mean(2); P = pieces(M); print("FIVE DISCS, two sides, three rounds: 30 pieces"); r, s2 = report(P); u = np.mean([1 / turn(sub, x)[1]["k"] for x in P]); print(f"noise of the pool: {np.sqrt(s2):.5f} of half the square's side = {np.sqrt(s2)*u:.3f} levels at the mean size")
    print("half side of the square, levels, by disc:", {k: round(float(np.mean([1 / turn(sub, x)[1]["k"] for x in pieces(M, [k])])), 2) for k in S})
    av, se, mo = outline(P); print(f"\nOUTLINE, fourfold part a: {av[0]:.4f} +- {se[0]:.4f}, crosswise part (0 expected) {av[1]:.4f} +- {se[1]:.4f}"); print("   models:", {k: round(float(v), 4) for k, v in list(mo.items())[:1] + list(mo.items())[5:13]})
    m = pool(P, MODELS["square pressed to a circle"])[0]; print("\nROWS: distance of the inner end of row 1 to 16 from the middle, share of row 16"); f = lambda q: (rows(q - q.mean(0)) / rows(q - q.mean(0))[-1]).round(3).tolist(); print("   STEM  ", f(m))
    for n in list(MODELS)[:1] + list(MODELS)[5:8]: print("   " + n, f(MODELS[n][:, :2]))
    print("\nCONTROL YES: our own disc, sizes, noise a frame and rounding as STEM's, 5 discs x 2 sides x 3 rounds"); T = []
    from scipy.stats import special_ortho_group as so
    for x in P: k = 1 / turn(sub, x)[1]["k"]; R_ = so.rvs(3, random_state=rng); sg = np.sqrt(((turn(x, sub)[0](sub) - x) ** 2).sum(1).mean() / 3); T.append(np.round((sub * k) @ R_ + rng.random(3) + rng.normal(0, sg, (1024, 3))) * 1.)
    report(T); av, se, _ = outline(T); print(f"   its outline: {av[0]:.4f} +- {se[0]:.4f}")
    print("CONTROL, the same with a circle filled with a grid instead (must be refused)"); T = []; Bc = MODELS["circle filled with a grid"]
    for x in P: k = 1 / turn(Bc, x)[1]["k"]; T.append(np.round((Bc * k) @ so.rvs(3, random_state=rng) + rng.normal(0, .65, (1024, 3))))
    report(T, names=["subdivided square, 2.78 order", "circle filled with a grid"])
    print("\nCONTROL NO: other stretches of 1,024, best of every 8th start: miss over spread (1 = nothing explained; STEM's discs 0.07 to 0.24)")
    B_ = corners(groups("series/breadth-1")).mean(1); f = lambda X, st: min((two(X[a:a + 1024], sub)[0] / np.sqrt(((X[a:a + 1024] - X[a:a + 1024].mean(0)) ** 2).sum(1).mean()), a) for a in st)
    print("   BREADTH 1, every 8th start of", len(B_), f(B_, range(0, len(B_) - 1024, 8))); print("   STEM groups 2,200 to 10,000:", f(AV, range(2200, 10000, 8))); print("   STEM groups 26,000 to 48,000:", f(AV, range(26000, 48000, 8)))
    print("   the five discs, slid by 100 to 900 but not near a quarter:", min(two(AV[S[k] + d:S[k] + d + 1024], sub)[0] / np.sqrt(((AV[S[k] + d:S[k] + d + 1024] - AV[S[k] + d:S[k] + d + 1024].mean(0)) ** 2).sum(1).mean()) for k in "ABDEF" for d in range(100, 900, 4) if min(d % 256, -d % 256) > 8))
    print("   the five discs in place:", [round(float(two(AV[S[k]:S[k] + 1024], sub)[0] / np.sqrt(((AV[S[k]:S[k] + 1024] - AV[S[k]:S[k] + 1024].mean(0)) ** 2).sum(1).mean())), 3) for k in S])
