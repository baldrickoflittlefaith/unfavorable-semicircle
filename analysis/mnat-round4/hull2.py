"""hull2.py HULL.wav [HULL2.wav] : the second, louder piece of HULL. Marks: CHECKS.txt, step 1"""
import sys; from box import *
R = 1829.7245; S = "This node is disabled and will not be called. Drag off pins to build functionality."; T = np.array([len(S) + 1, 0, 0, 0, *S.encode(), 0, 0, 0], float)
def run(x, r, t0, m, g, cut=.98, c=0., **k): B = Box(m, cut); return B.solve(grid(x, r, t0, R, m), g, 128 + c, **k)
for f in sys.argv[1:] if __name__ == "__main__" else []:
    x, r = load(f); best = []; m = int(1.8 * R)
    for cut in (.955, .98):
        for d in np.arange(0, 1, .1):
            for g in (2.7, 2.8, 2.85, 2.9, 3.0): best.append((run(x, r, 16.2 + d / R, m, g, cut, it=120)[1].item(), round(d, 3), g, cut))
    best.sort(); _, d, g, cut = best[0]; best = []
    for dd in np.arange(-.08, .081, .02):
        for gg in np.arange(-.08, .081, .02): best.append((run(x, r, 16.2 + (d + dd) / R, m, g + gg, cut, it=200)[1].item(), d + dd, g + gg))
    best.sort(); e, d, g = best[0]; print(f[-10:], "start %.2f, strength %.2f, cut %.3f, misfit %.2f bytes; next %s" % (d, g, cut, e, [round(b[0], 2) for b in best[1:4]]))
    M = int((20.25 - 16.2) * R); t0 = 16.2 + d / R; z = grid(x, r, t0, R, M)
    for pull in (.02, .3, 2.):
        b, e, q = run(x, r, t0, M, g, cut, it=1500, pull=pull); b = b[0].cpu().numpy(); L = len(T); hi = T > 85
        E = np.array([np.abs(b[i:i + L] - T)[hi].mean() for i in range(M - L)]); P = Box(L + 40, cut); w = P.model(torch.tensor(np.r_[np.zeros(20), T, np.zeros(20)], dtype=torch.float32, device=dev)[None], g).clamp(0, 255)[0].cpu().numpy()[20 * OS:(20 + L - 3) * OS]; D = np.array([np.sqrt(((z[i * OS:i * OS + len(w)] - w) ** 2).mean()) for i in range(M - L)]); o = np.argsort(D)[:2]
        for i in sorted(o):
            v = np.abs(b[i:i + L] - T); print("  pull %.2f misfit %.2f | sentence at %.2f s (wave misses by %.1f; elsewhere %.1f): letters over 85: middle error %.1f, within 8: %.0f%%; all letters %.1f, zeros %.1f | best other place %.1f" % (pull, e.item(), 16.2 + (i + d) / R, D[i], np.sort(D)[4], np.median(v[hi]), 100 * (v[hi] < 8).mean(), np.median(v[4:-3]), np.median(v[1:4]), np.sort(np.delete(E, o))[0]))
            print("    ", "".join(chr(int(a)) if 32 <= a < 127 else "." for a in np.round(b[i + 4:i + L - 3])))
    np.save(f + ".piece2.npy", b)
