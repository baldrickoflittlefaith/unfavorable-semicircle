"""confirm.py FILE L|R|D FROM TO ROW_MS CLOCK [BYTES_A_VALUE]: K1 to K4 of CHECKS.txt for one candidate. CLOCK in values a second (0: not known, the row is cut into 64 places). D = half difference."""
import sys, subprocess, numpy as np
from scipy.signal import resample_poly
SR = 48000
def load(f, ch, a, b):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % max(0, a), "-t", "%.4f" % (b-max(0, a)), "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout; x = np.frombuffer(q[:len(q)//8*8], "<f4").reshape(-1, 2).astype(float); return {"L": x[:, 0], "R": x[:, 1], "D": (x[:, 0]-x[:, 1])/2}[ch]
def level(x, lo, hi):
    F = np.fft.rfft(x-x.mean()); f = np.fft.rfftfreq(len(x), 1/SR); F[(f < lo) | (f > hi)] = 0; return np.fft.irfft(F, len(x))
def rows(y, T, n, p=0.):
    N = int((len(y)/SR-p-1e-3)/T); t = (p+T*(np.arange(N)[:, None]+np.arange(n)[None]/n))*SR; return np.interp(t, np.arange(len(y)), y)
def limits(y, T, n, a, b, t0):
    """likeness of each row to the mean row of the inside; where it crosses half height, and how many rows the change takes (10 to 90%)"""
    M = rows(y, T, n); M = M-M.mean(1, keepdims=True); i = np.arange(len(M))*T+t0; c = (i >= a) & (i+T <= b); s = M[c].sum(0); q = np.array([np.corrcoef(M[k], s-M[k]*c[k])[0, 1] if M[k].std() > 1e-7 else 0 for k in range(len(M))]); return i, q
if __name__ == "__main__":
    f, ch, a, b, T, clock = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7]); T /= 1000; pad = max(20*T, .4*(b-a)); x = load(f, ch, a-pad, b+pad); t0 = max(0, a-pad); y = level(x, 15 if clock > 1000 or not clock else 2, clock*.49 if clock else SR*.45); n = round(T*clock) if clock else 64
    print(f"{f.split('/')[-1]} {ch} {a:.2f} to {b:.2f} s, row {T*1000:.4f} ms", f"= {T*clock:.3f} values at {clock:g} a second" if clock else "")
    i, q = limits(y, T, max(n, 24), a, b, t0); ins = (i >= a) & (i+T <= b); hi, lo = np.median(q[ins]), np.median(q[~ins]) if (~ins).any() else 0; h = np.convolve(q, np.ones(3)/3, "same") > (hi+lo)/2; g = np.flatnonzero(h); 
    best = (0, 0); s = None
    for k in range(len(h)+1):
        if k < len(h) and h[k]: s = k if s is None else s
        elif s is not None: best = max(best, (k-s, s)); s = None
    print(f"K1 likeness of a row to the mean row: inside {hi:.2f}, outside {lo:.2f}; longest stretch above half: {i[best[1]]:.3f} to {i[best[1]]+best[0]*T:.3f} s, {best[0]} rows"); e = best[1], best[1]+best[0]; print("   start:", " ".join("%.2f" % v for v in q[max(0, e[0]-6):e[0]+6]), "| end:", " ".join("%.2f" % v for v in q[max(0, e[1]-6):e[1]+6]))
    if not clock: sys.exit()
    z = y[int((i[e[0]]-t0)*SR):int((i[e[0]]-t0+best[0]*T)*SR)]; ph = max(np.arange(10)/10/clock, key=lambda p: rows(z, T, n, p).mean(0).std()); M = rows(z, T, n, ph); m, s = M.mean(0), M.std(0); al = M.std(); print("K3 place: mean/spread, in units of the whole spread:", " ".join(f"{k}:{u/al:+.1f}/{v/al:.1f}" for k, (u, v) in enumerate(zip(m, s))))
    lo, hi = np.percentile(y, [.5, 99.5]); B = (M-lo)/(hi-lo)*256; rng = np.random.default_rng(1); w = [k for k in range(n) if s[k] > .5*np.median(np.sort(s)[-max(3, n//4):])]
    for name, C in (("downwards", B), ("upwards", B[::-1])):
        d = np.diff(C, axis=0); o = []
        for p in w:
            for r in w:
                if min((p-r) % n, (r-p) % n) < 2: continue
                g = lambda v: abs(np.exp(2j*np.pi*(d[:, r]-v)/256).mean()); S = [g(C[rng.permutation(len(C)-1), p]) for _ in range(200)]; o.append(((g(C[:-1, p])-np.mean(S))/np.std(S), p, r))
        o.sort(reverse=True); print(f"K4 {name}: {len(o)} pairs of varying places {w if len(w) < 24 else len(w)}; b grows by a:", [(round(float(v), 1), p, r) for v, p, r in o[:4]])
        k = [(abs(np.exp(2j*np.pi*d[:, r]/256).mean()), float(np.angle(np.exp(2j*np.pi*d[:, r]/256).mean())*128/np.pi), r) for r in range(n) if s[r] > .5*np.median(s)]; k.sort(reverse=True); print("   grows by a constant (evenness, step of 256, place):", [(round(float(v), 2), round(u), r) for v, u, r in k[:4]])
