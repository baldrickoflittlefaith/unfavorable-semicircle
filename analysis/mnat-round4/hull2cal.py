"""hull2cal.py HULL.wav OUT.npy : start, strength and pulse of HULL's second piece from one known sentence, test on the other. Marks: CHECKS.txt, step 1"""
import sys; from box import *; from hull2 import S, T, R
x, r = load(sys.argv[1]); pad = 60; L = len(T); m = L + 2 * pad; K = np.full(m, np.nan); K[pad:pad + L] = T
def sent(t0, g, c, cut, it=150, H=None): return Box(m, cut, H=H).solve(grid(x, r, t0 - pad / R, R, m), g, 128 + c, it=it, known=K)[1].item()
def seek(ts, g=2.85, c=0., cut=.96):
    A = min((sent(t, g, c, cut, 60), t) for t in ts)[1]
    return A
if __name__ == "__main__":
    t1 = seek(np.arange(18.24, 18.36, .25 / R)); t2 = seek(np.arange(18.44, 18.56, .25 / R)); print("sentences at %.4f and %.4f s, %.2f values apart" % (t1, t2, (t2 - t1) * R))
    p = [t1, 2.85, 0., .96]; st = [.1 / R, .05, 2., .01]; best = sent(*p, it=250)
    for _ in range(5):
        for j in range(4):
            for s in (-1, 1):
                while True:
                    q = list(p); q[j] += s * st[j]; e = sent(*q, it=250)
                    if e < best - 1e-4: best, p = e, q
                    else: break
        st = [s / 1.8 for s in st]
    print("fitted on the first: start %.5f, strength %.3f, middle %+.2f, edge %.3f, misfit %.2f bytes" % (*p, best)); t1, g, c, cut = p; n2 = round((t2 - t1) * R); print("second at %d values: misfit with the same settings %.2f; half a value off %.2f" % (n2, sent(t1 + n2 / R, g, c, cut), sent(t1 + (n2 + .5) / R, g, c, cut)))
    a = int((t1 - 16.05) * R); M = int((20.25 - 16.05) * R); t0 = t1 - a / R; z = grid(x, r, t0, R, M); P = Box(M, cut); hi = T > 85
    for pull in (.02, .1, .3, 1., 3.):
        b, e, q = P.solve(z, g, 128 + c, it=1500, pull=pull); b = b[0].cpu().numpy()
        for i in (a, a + n2):
            v = np.abs(b[i:i + L] - T); print("pull %.2f misfit %.2f, sentence %d: letters over 85 middle error %.1f, within 3 %.0f%%, within 8 %.0f%%; zeros %.0f | %s" % (pull, e.item(), 1 + (i > a), np.median(v[hi]), 100 * (v[hi] < 3).mean(), 100 * (v[hi] < 8).mean(), np.median(v[1:4]), "".join(chr(int(a)) if 32 <= a < 127 else "." for a in np.round(b[i + 4:i + L - 3]))))
        np.save(sys.argv[2] + ".%.2f.npy" % pull, b)
