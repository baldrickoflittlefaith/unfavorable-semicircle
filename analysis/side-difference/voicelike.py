"""The three voice-like marks of CHECKS.txt on a remainder (or, with SIDE = L or R, on a plain side).  python -I -B voicelike.py [FILE START SECONDS S|L|R]...
Prints for the best 10 s: events a second, share of their moments with a pitch, median movement in semitones, share of steps without a jump, and pass or not."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from picture import remainder, R
from scipy.signal import butter, sosfiltfilt, resample_poly
def tracks(y):
    y = resample_poly(y, 80, 441); r = 8000; z = sosfiltfilt(butter(4, [100, 3000], "band", fs=r, output="sos"), y); n = 368; h = 80
    f = np.lib.stride_tricks.sliding_window_view(z, 2*n)[::h]; e = 10*np.log10((f[:, n//2:n//2+n]**2).mean(1) + 1e-14); F = np.fft.rfft(f - f.mean(1, keepdims=True), 4*n, axis=1); a = f[:, :n]; A = np.fft.rfft(a, 4*n, axis=1)
    c = np.fft.irfft(F*A.conj(), 4*n, axis=1)[:, :n]; s = np.cumsum(np.pad(f**2, ((0, 0), (1, 0))), 1); ee = s[:, n:2*n] - s[:, :n]; c = c/np.sqrt(ee*ee[:, :1] + 1e-20); lo, hi = r//400, r//60; L = c[:, lo:hi+1]
    b = L.max(1); j = (L >= .9*b[:, None]).argmax(1)                     # shortest lag near the best, against octave slips
    while True:                                                          # climb to the top of that peak
        k = np.minimum(j+1, L.shape[1]-1); up = L[np.arange(len(L)), k] > L[np.arange(len(L)), j]
        if not up.any(): break
        j = np.where(up, k, j)
    return e, b, 12*np.log2(r/(j+lo)/60)
def marks(y):
    e, b, p = tracks(y); best = None
    for t in range(0, max(1, len(e)-1000+1), 250):
        q = slice(t, t+1000); d = e[q] - np.median(e[q]); on = np.flatnonzero(np.diff(np.concatenate([[0], d >= 6, [0]]))); ev = [(u, v) for u, v in zip(on[::2], on[1::2]) if 10 <= v-u <= 150]
        if not ev: r = (0, 0, 0, 0)
        else:
            i = np.concatenate([np.arange(u, v) for u, v in ev]); pp, bb = p[q], b[q]; mv = []; st = []
            for u, v in ev:
                w = pp[u:v][bb[u:v] >= .5]
                if len(w) >= 6: mv.append(np.quantile(w, .9)-np.quantile(w, .1)); st += list(np.abs(np.diff(w)) <= 1.5)
            r = (len(ev)/(len(d)/100), float((bb[i] >= .5).mean()), float(np.median(mv)) if mv else 0, float(np.mean(st)) if st else 0)
        ok = (.2 <= r[0] <= 6) + (r[1] >= .5) + (1 <= r[2] <= 12 and r[3] > .5)
        if best is None or (ok, r[1]) > best[:2]: best = (ok, r[1], r, t/100)
    return best
if __name__ == "__main__":
    a = sys.argv[1:]
    for f, t, d, s in zip(a[::4], a[1::4], a[2::4], a[3::4]):
        x, y = remainder(f, float(t), float(d)); y = y if s == "S" else x["LR".index(s)]; k, _, r, at = marks(y.astype(float))
        print(f"{pathlib.Path(f).name[:34]:34} {s} {float(t)+at:7.1f}s  events/s {r[0]:.1f}  pitched {r[1]:.2f}  moves {r[2]:4.1f} semitones  smooth {r[3]:.2f}  {'VOICE-LIKE' if k == 3 else str(k)+' of 3'}", flush=True)
