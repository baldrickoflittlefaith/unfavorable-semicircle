"""C: the two leads in CLEAN, by waves.  PYTHON -B o_leads.py > o_leads.txt      CHECKS.txt: 0.5 over 2 s, above the same backwards"""
from o_lib import *; Y = np.load(W/"best.npy").astype(float); r = 8000; x = Y[12*STEP+600:22*STEP-2000]; rows_ = [l.rstrip("\n").split("\t") for l in open(H.parent/"depth-elsewhere/list.tsv")]
def corr(y, s): n = sf.next_fast_len(len(y)+len(s)); c = sf.irfft(sf.rfft(y, n)*np.conj(sf.rfft(s, n)), n)[:len(y)-len(s)+1]; e = np.r_[0, np.cumsum(y**2)]; return np.abs(c/np.sqrt((e[len(s):]-e[:-len(s)])*(s@s)+1e-12)).max()
def b8(a, u=150, v=3500): F = np.fft.rfft(a); f = np.arange(len(F))*r/len(a); return np.fft.irfft(F*((f > u) & (f < v)), len(a))
from fractions import Fraction as Fr
for nm, t in (("CLEAN 1-", 543), ("CLEAN 0-", 929), ("CLEAN 2-", 929)):
    f = next(q[4] for q in rows_ if nm in q[4] and "second" in q[4] or nm in q[4]); y = load(f if f[0] == "/" else P/f, rate=r, t0=t-3, dur=16); y = np.stack([b8(a) for a in y]); o = {}
    for bk in (0, 1):
        m = 0
        for sp in np.arange(2.78, 2.965, .004):
            q = Fr(r/R/sp).limit_denominator(2000); a = b8(resample_poly(x[::-1] if bk else x, q.numerator, q.denominator)); m = max(m, max(corr(y[s], a[i:i+2*r]) for i in range(0, len(a)-2*r+1, 2*r) for s in (0, 1)))
        o[bk] = round(float(m), 3)
    print(nm.strip("-"), "at", t, "s, speeds 2.78 to 2.96, waves over 2 s: forwards", o[0], "backwards", o[1])
