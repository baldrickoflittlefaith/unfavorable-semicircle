"""comb.py : one rate and its overtones in the averaged spectra (CHECKS.txt). rates(z, key, fam) -> list of [rate, z, height of the first line, share of stretches with it, overtones over 1.5], best first, families merged."""
import pathlib, numpy as np
def rates(z, key, fam, lo=4.2, hi=120., H=5, zmin=8., top=6, near=None):
    """z = mean logarithm of the first H overtones over that of the surroundings, in standard errors. A rate counts if at least 3 overtones (or all that fit) stand over 1.5 times the surroundings or z is reached with the first line among them."""
    K = int(z["n"]); S = z[key] if key != "B" else np.exp(np.mean([np.log(z["B%d" % i]+.02) for i in range(1, 9)], 0)); n = len(S); h = z["h"+key] if key != "B" else np.max([z["hB%d" % q] for q in range(1, 9)], 0)
    bad = np.zeros(n, bool)
    for b in fam:
        for q in np.arange(1, int(n/60/b)+2)*b*60: bad[int(max(0, np.floor(q-4.5))):int(q+5.5)] = True
    W = np.log(np.maximum(np.maximum(S, np.roll(S, 1)), np.roll(S, -1))+.02); f = np.arange(lo, hi, .004); V = np.full((H, len(f)), np.nan)
    for r in range(1, H+1):
        i = np.round(f*r*60).astype(int); ok = i < n-2; j = np.where(ok, i, 0); ok &= ~bad[j]; V[r-1] = np.where(ok, W[j], np.nan)
    ref = W[(np.arange(n) > 240) & ~bad]; mu = np.median(ref); sd = 1.48*np.median(np.abs(ref-mu))+1e-6; m = (~np.isnan(V)).sum(0); s = np.nansum(V, 0)/np.maximum(m, 1); q = (s-mu)/sd*np.sqrt(np.maximum(m, 1)); up = (V > mu+np.log(1.5)).sum(0); need = np.minimum(3, m); q[(m < 2) | np.isnan(V[0]) | ~(V[0] > mu+3*sd) | (up < need)] = 0
    if near is not None: i = np.abs(f-near).argmin(); j = np.arange(max(0, i-5), i+6); i = j[q[j].argmax()]; return [f[i], q[i], float(np.exp(np.nan_to_num(V[0, i]))), h[int(f[i]*60)-1:int(f[i]*60)+3].max()/K, int(up[i])]
    o = []; g = q*m**.0
    while len(o) < top:
        i = int(g.argmax())
        if g[i] < zmin: break
        for r in (5, 4, 3, 2):                       # the highest rate that explains nearly as much
            j = np.flatnonzero(np.abs(f-f[i]*r) < .02*r)
            if len(j) and q[j].max() > .9*q[i]: i = j[q[j].argmax()]; break
        b = int(round(f[i]*60)); o.append([f[i], q[i], float(S[max(0, b-1):b+2].max()), h[max(0, b-1):b+2].max()/K, int(up[i])])
        for a in range(1, 13):
            for c in range(1, 7): g[np.abs(f-f[i]*a/c) < .05*max(1, a/c)] = 0
        g[i] = 0
    return o
