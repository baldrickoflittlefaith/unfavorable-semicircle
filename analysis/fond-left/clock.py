"""Do the jumps of a two-level wave fall on the ticks of a clock?  PY -B clock.py NAME=FILE.f32[:channels:channel[:middle]] ...
FILE is raw 32-bit samples at 44.1 kHz. Prints, for pieces of 2, 10 and 60 s, the rates (20 to 20,000 a second) whose line stands highest."""
import sys, numpy as np
from scipy.ndimage import median_filter
from scipy.fft import rfft
SR = 44100
def jumps(x, mid=-.15, back=.2):
    """Times (s) at which x passes mid, counted only if it had been more than `back` beyond it on the other side; straight line between samples."""
    s = np.where(x > mid + back, 1, np.where(x < mid - back, -1, 0)); i = np.flatnonzero(s); i = i[np.r_[True, np.diff(s[i]) != 0]]   # first sample of every new side
    up = x > mid; c = np.flatnonzero(up[1:] != up[:-1]); k = np.searchsorted(c, i[1:]) - 1; k = c[k[k >= 0]]
    a, b = x[k] - mid, x[k + 1] - mid
    return (k + a / (a - b)) / SR
def spectrum(t, secs, lo=20, hi=20000, over=4):
    """Mean of R squared over the pieces, R of each piece at each rate. The impulses are laid on a fine grid with linear sharing (rate 160 kHz)."""
    g = 163840; n = int(secs * g); m = n * over; ks = np.arange(int(lo * secs * over), int(hi * secs * over)); f = ks / (secs * over); tot = np.zeros(len(ks)); num = 0; Rs = []
    sinc = np.sinc(f / g) ** 2
    for p in range(int(t[-1] // secs)):
        u = t[(t >= p * secs) & (t < (p + 1) * secs)] - p * secs
        if len(u) < 20: continue
        z = np.zeros(m, np.float32); w = u * g; j = w.astype(int); d = w - j; np.add.at(z, j, 1 - d); np.add.at(z, np.minimum(j + 1, m - 1), d)
        R = np.abs(rfft(z)[ks]) / sinc / len(u); tot += R ** 2; num += 1; Rs.append(R.astype("f4"))
    return f, tot / max(1, num), Rs
def report(name, x, mid=-.15, back=.2):
    t = jumps(x, mid, back); print(f"\n{name}: {len(x)/SR:.0f} s, {len(t)} jumps, {len(t)/(len(x)/SR):.1f} a second", flush=True); out = {}
    for secs in (2, 10, 60):
        f, P, Rs = spectrum(t, secs)
        if not Rs: continue
        q = 20                                  # median over 5% either side, by joining the axis into logarithmic bins of 0.25%
        b = np.floor(np.log(f / 20) / .0025).astype(int); e = np.flatnonzero(np.r_[True, np.diff(b) > 0]); md = np.array([np.median(P[a:c]) for a, c in zip(e, np.r_[e[1:], len(P)])]); ub = b[e]; md = median_filter(md, 2 * q + 1); H = P / np.interp(b, ub, md)
        o = np.argsort(-H); seen = []
        for i in o[:20000]:
            if all(abs(f[i] / f[j] - 1) > .001 for j in seen): seen.append(i)
            if len(seen) == 5: break
        print(f"  pieces of {secs:2d} s ({len(Rs):3d}): " + "; ".join(f"{f[i]:.3f}/s height {H[i]:.1f}, R {P[i]**.5:.3f}, R>=.5 in {np.mean([r[max(0,i-3):i+4].max() >= .5 for r in Rs])*100:.0f}%" for i in seen), flush=True); out[secs] = (f, P, H, Rs)
    return t, out
if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, s = a.split("="); s = s.split(":"); ch, c = (int(s[1]), int(s[2])) if len(s) > 1 else (1, 0); mid = float(s[3]) if len(s) > 3 else -.15
        x = np.fromfile(s[0], "f4").reshape(-1, ch)[:, c]; report(n, x, mid)
