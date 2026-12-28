"""follow.py KEYA side tA KEYB side tB q [below Hz] [window] [span] : if tA in A is tB in B, q times slower, do the neighbours match on the same line?
For each window of A: score at its place on the line (within 4 ms x q), speed re-tuned within 0.4%, and the best score 1% off."""
from engine import *; import engine; engine.RT2 = 2.5
def line(ka, ca, ta, kb, cb, tb, q, fA=1600, d=.15, span=1.2, show=True):
    xa, xb = load(ka)[:, ca], load(kb)[:, cb]; sa, sb = SR[ka[:2]], SR[kb[:2]]; out = []; w = .004 * q
    for t in np.arange(max(.06, ta - span), min(len(xa) / sa - d - .06, ta + span), d / 2):
        p = tb + (t - ta) * q
        if p < .1 or p + q * d + .1 > len(xb) / sb: continue
        T = template(xa, sa, t, d, fA); a0 = p - .05 * q; B = cut(xb, sb, max(0, a0), p + q * d + .05 * q); base = p - max(0, a0)
        def at(z, wide=0): r, rt = score(T, q * z, fA, B); r = np.nan_to_num(r); a = max(0, int((base - w - wide) * rt)); s = r[a:int((base + w + wide) * rt) + 2]; j = int(s.argmax()); return float(s[j]), (a + j) / rt - base, z
        g = max(at(z) for z in np.linspace(.996, 1.004, 17)); out.append((t, p, g[0], g[2] * q, g[1], max(at(.99, .01 * q)[0], at(1.01, .01 * q)[0])))
    if show:
        for o in out: print("  %8.3f -> %8.3f  score %.2f at speed %.4f, off the line %+.1f ms; 1%% off %.2f" % (*o[:4], o[4] * 1000, o[5]))
    return out
if __name__ == "__main__": a = sys.argv[1:]; print(*a); line(a[0], int(a[1]), float(a[2]), a[3], int(a[4]), float(a[5]), float(a[6]), *map(float, a[7:10]))
