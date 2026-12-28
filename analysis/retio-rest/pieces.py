"""pieces.py SOUND RECORD START LONG T0 T1 q ... [P=pieces,comma] : does a layer follow the record resampled by q, in pieces? c(t, d) = squared likeness of a window of RETIO at t with the record played at q times its speed, at the source place t/LONG + d. Within a piece begun at T the source place is T/LONG + e + q (t-T).
Score of a saw (P, phase, e): mean of c along it, over the mean of all c, in standard errors of windows taken as independent. e is free over -60 to +60 ms in steps of 1 ms, gathered over a search width of 1, 8 or 15 ms."""
import sys, numpy as np; from snd import *; from scipy.signal import butter, sosfiltfilt; from scipy.fft import rfft, irfft
W, HOP, D, DS = 1024, 256, 100, 1.         # window, step (samples); distances -100 to +100 ms of the source, each ms
def cmap(a, b, q, LONG, t0, t1, band=(110, 690)):
    """rows: windows; columns: source distance e_ms from t/LONG, -D..D"""
    s = butter(3, band, "band", fs=SR, output="sos"); a = sosfiltfilt(s, a); m = int(len(b)/q); y = shift_rate(b, q, m); y = sosfiltfilt(s, y)
    t = np.arange(int(t0*SR), int(t1*SR)-W, HOP); R = int(D*SR/1000/q)+int(SR/1000/q)+2; N = 1 << int(np.ceil(np.log2(2*R+2*W))); h = np.hanning(W); out = np.zeros((len(t), 2*D+1), "f4"); col = np.round(np.arange(-D, D+1)*SR/1000/q).astype(int); hh = np.conj(rfft(h*h, N))
    Y = np.pad(y, (R+W, R+2*W)); 
    for k0 in range(0, len(t), 256):
        T = t[k0:k0+256]; c0 = np.round(T/LONG/q).astype(int); A = np.stack([a[i:i+W]*h*h for i in T]); ok = (c0 > 0) & (c0+W+R < len(y)); B = np.stack([Y[np.clip(i, 0, len(y)-W)+W:np.clip(i, 0, len(y)-W)+W+2*R+W] for i in c0])
        r = irfft(np.conj(rfft(A, N))*rfft(B, N), N)[:, :2*R+1]; e = irfft(hh*rfft(B*B, N), N)[:, :2*R+1]; v = r*r/(np.maximum(e, 1e-9)*((np.stack([a[i:i+W] for i in T])*h)**2).sum(1)[:, None]+1e-12)
        ms = max(1, int(SR/1000/q)); vv = np.stack([v[:, max(0, R+c-ms//2):R+c+ms//2+1].max(1) for c in col], 1); vv[~ok] = np.nan; out[k0:k0+256] = vv
    return t+W/2, out
def shift_rate(b, q, m):
    from scipy.signal import resample_poly; from fractions import Fraction; f = Fraction(q).limit_denominator(400); y = resample_poly(b, f.denominator, f.numerator); return y
def saw(t, C, q, LONG, P, phases=24):
    """best mean of C along saws of period P"""
    mu = np.nanmean(C); sd = np.nanstd(C); best = (-9,); g = np.isfinite(C[:, 0]); t = t[g]; C = C[g]; n = len(t)*HOP/W
    for ph in range(phases):
        x = (t-ph*P/phases) % P; col = x*(q-1/LONG)*1000/SR+D; i = np.round(col).astype(int); ok0 = (i >= 40) & (i < 2*D+1-40); m = np.array([C[ok0, i[ok0]+e].mean() for e in range(-40, 41)])
        for w in (1, 8, 15): v = np.convolve(m, np.ones(w)/w, "valid"); j = int(v.argmax()); z = (v[j]-mu)/sd*np.sqrt(n*w); best = max(best, (z, ph*P/phases, j-40+w/2, w, v[j]/mu))
    return best
if __name__ == "__main__":
    a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); L = float(sys.argv[4]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); t0, t1 = float(sys.argv[5]), float(sys.argv[6]); P = [float(p) for z in sys.argv[7:] if z[0] == "P" for p in z[2:].split(",")] or [1853.]; rng = np.random.default_rng(2)
    for q in [float(z) for z in sys.argv[7:] if z[0] != "P"]:
        t, C = cmap(a, b, q, L, t0, t1); m = np.nanmean(C, 0); k = m[:5].tolist(); z = (m-m.mean())/np.nanstd(C)*np.sqrt(len(t)*HOP/W); i = int(z.argmax()); print("q %.4f: mean squared likeness %.4f; without pieces: highest distance %+d ms (%.1f standard errors)" % (q, np.nanmean(C), i-D, z[i]))
        o = np.array([saw(t, C, q, L, p)[0] for p in np.r_[rng.uniform(1400, 1840, 30), rng.uniform(1866, 4200, 50)]])
        for p in P: s = saw(t, C, q, L, p); print("   pieces of %7.1f: saw %.1f standard errors (from %.0f samples, source %+.0f ms, width %d ms, %.3f of the mean) | 80 other lengths: middle %.1f, highest %.1f" % (p, *s, np.median(o), o.max()), flush=True)
