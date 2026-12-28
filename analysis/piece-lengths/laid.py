"""laid.py : own versions of the rules for the next place, from the published sources. stretch(x, slow, rule, ...) gives the sound AND the true places. x: sides x samples.
Rules: 1.4 (reference weighted to the middle of the fade, no preference); 1.6 (the same, normalised, middle of the window preferred); 1.7 (no weighting of the reference; Audacity 2.0.6 and later);
1.8 (as 1.7, but place 0 is not weighed down; to 1.9.2); 1.7 quick (four rounds of the table _scanOffsets); plain (1.7 without the preference); sox (least difference, no preference)."""
import numpy as np
QUICK = [[124, 186, 248, 310, 372, 434, 496, 558, 620, 682, 744, 806, 868, 930, 992, 1054, 1116, 1178, 1240, 1302, 1364, 1426, 1488], [-100, -75, -50, -25, 25, 50, 75, 100], [-20, -15, -10, -5, 5, 10, 15, 20], [-4, -3, -2, -1, 1, 2, 3, 4]]
def corr(seg, mid, OV, sloped=False):
    """normalised likeness of the tail with every place of the window; seg: sides x (K+OV)"""
    K = seg.shape[1]-OV; h = np.arange(OV)*(OV-np.arange(OV))/OV**2*4 if sloped else np.ones(OV); N = 1 << int(np.ceil(np.log2(seg.shape[1]+OV))); c = 0; e = 0
    for s, m in zip(seg, mid):
        c = c+np.fft.irfft(np.fft.rfft(s, N)*np.conj(np.fft.rfft(m*h, N)), N)[:K]; q = np.r_[0, np.cumsum(s*s)]; e = e+q[OV:OV+K]-q[:K]
    return c, e
def place(seg, mid, rule="1.7"):
    OV = mid.shape[1]; K = seg.shape[1]-OV; i = np.arange(K); w = 1-.25*((2*i-K)/K)**2; c, e = corr(seg, mid, OV, rule in ("1.4", "1.6")); g = c/np.sqrt(np.where(e < 1e-9, 1, e))
    if rule == "1.4": return int(c.argmax())
    if rule == "sox": return int((e-2*c).argmin())
    if rule == "plain": return int(g.argmax())
    v = (g+.1)*w
    if rule == "1.8": v[0] = g[0]
    if rule == "1.7 quick":
        o, b = 0, 1e-37
        for r, T in enumerate(QUICK):
            base = o
            for t in T:
                j = base+t
                if j >= K: break
                if j >= 0 and v[j] > b: b, o = v[j], j
        return o
    return int(v.argmax()) if v.max() > 0 else 0
def stretch(x, slow, rule="1.7", S=5160, OV=352, K=1102, choose=None):
    x = np.atleast_2d(np.asarray(x, float)); D = S/slow; f = np.arange(OV)/OV; mid = np.zeros((len(x), OV)); q = 0.; out = []; pos = []
    while int(q)+S+OV+K <= x.shape[1]:
        a = int(q); o = place(x[:, a:a+K+OV], mid, rule) if choose is None else choose(); b = x[:, a+o:a+o+S+OV]; out += [b[:, :OV]*f+mid*(1-f), b[:, OV:S]]; mid = b[:, S:]; pos.append(a+o); q += D
    return np.concatenate(out, 1), np.array(pos)
