"""claim.py KEYA side t d fA KEYB side [lo hi [from to]]: one sound of A at every slower speed, over all of B. Best places and speeds."""
from engine import *
import time, engine; engine.RT2 = 2.5
def tops(out, qs, n=5):
    o = out.copy(); r = []
    for _ in range(n):
        i = int(o[:, 0].argmax()); r.append((qs[i], *out[i])); o[abs(np.log(qs / qs[i])) < .01, 0] = -1
    return r
def get(k):
    if k.startswith("/"): return decode(k, 32000) * 32000, 32000
    return load(k), SR[k[:2]]
def run(ka, sa, t, d, fA, kb, sb, lo=.98, hi=9.05, a=0, b=1e4):
    x, r = get(ka); T = template(x[:, sa], r, t, d, fA); y, rb = get(kb); B = cut(y[:, sb], rb, a, b); t0 = time.time(); step = .7 / (fA * d); qs = grid(lo, hi, step); out = scan(T, fA, B, qs); print(f"{ka}{'LR'[sa]} {t:.3f}+{d} s below {fA} Hz, slowed, over {kb}{'LR'[sb]}: {len(qs)} speeds, {time.time()-t0:.0f} s")
    S = Track(x[int(t*r)-r//10 if t > .1 else 0:int((t+d)*r)+r//10, sa], r); print("   against itself 1%% slower: %.2f" % score(T, 1.01, fA, S)[0].max())
    for q, s, p in tops(out, qs):
        qq = q * np.exp(np.linspace(-step, step, 25)); o = scan(T, fA, B, qq) if s > .3 else [(s, p)]; i = int(np.argmax([z[0] for z in o])); s, p = o[i]; q = qq[i] if s > .3 else q
        def near(z): c, rt = score(T, q*z, fA, B); j = int(p*rt); return c[max(0, j-int(.02*q*d*rt)-2):j+int(.02*q*d*rt)+3].max()
        c, rt = score(T, q, fA, B, eq=False); raw = c[max(0, int(p*rt)-2):int(p*rt)+3].max() if int(p*rt)-2 < len(c) else 0
        print("   x%.4f (%+.2f semitones) score %.3f at %.3f s; without equaliser %.3f; same place 1%% off %.2f %.2f; backwards %.2f" % (q, 12*np.log2(q), s, p+a, raw, near(.99), near(1.01), score(T, q, fA, B, rev=True)[0].max()), flush=True)
if __name__ == "__main__":
    a = sys.argv[1:]; run(a[0], int(a[1]), float(a[2]), float(a[3]), float(a[4]), a[5], int(a[6]), *map(float, a[7:11]))
