"""s15undo.py WORK PROJECT > s15undo.txt: test N4 of CHECKS.txt."""
import sys, glob; src = open(__file__.replace("s15undo", "s15match")).read(); src = src.split("T = psd(cl)")[0].replace('__file__.replace("s15match"', '__file__.replace("s15undo"')+src[src.index("LU = D.LAW"):src.index("def predict")]; exec(src)
def codes(x, k):
    a, b = np.percentile(x, [.2, 99.8]); z = (x-(a+b)/2)/(b-a)*4095; return D.fit(z, k)[0]
def rank(v): return np.argsort(np.argsort(v+np.random.default_rng(1).uniform(0, .01, len(v)))).astype(float)
def test(b, x, shift, n):
    """b bytes; x sound whose first point of byte j is 2*(j+shift)"""
    o = []; want = rank((~b >> 4) & 7)
    for k in (0, 1):
        c = codes(x, k); hi = c[0::2] & 7; lo = c[1::2] & 7; f = lambda s: float(np.corrcoef(rank(hi[shift+s:shift+s+n]), want[:n])[0, 1]); sg = float(np.mean((c[0::2][shift:shift+n] >> 3) != (b[:n] >> 7))); o += [f(0), max(abs(f(s)) for s in range(7, 707, 7)), sg]
    return o
def show(n, o): print("%s: VOX %.4f (luck %.4f), IMA %.4f (luck %.4f), lead of VOX %+.4f; sign bits right VOX %.3f, IMA %.3f" % (n, o[0], o[1], o[3], o[4], o[0]-o[3], o[2], o[5]), flush=True)
for q in ("jpeg1", "jpeg2", "random"):
    u8 = aac(LU[B[q]], 1); by = bytes_of(u8, 1/np.percentile(abs(u8), 99.9))
    for k in (0, 1): show("ours_%s, truly %s" % (q, ("VOX", "IMA")[k]), test(by, aac(dec(B[q], k), 1), 0, 190000))
u = ul[1600:]; c = cl[1600:]; b = bytes_of(u, 1/np.percentile(abs(u), 99.9)); e = np.flatnonzero(abs(u) > .02)[-1]-900
s = [(abs(np.corrcoef(np.sign(u[:e]), np.diff(c, prepend=0)[2*(224+j):2*(224+j)+2*e:2][:e])[0, 1]), 224+j) for j in (-3, -2, -1, 0, 1, 2, 3)]; print("shift by the sign, as before:", max(s))
show("456844", test(b, c, 224, min(e, len(c)//2-224-720)))
