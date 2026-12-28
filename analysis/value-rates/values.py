"""values.py NAME SIDE RATE START SECONDS [NAME ...]: held or joined, recording or file (NATURE TEST of CHECKS.txt)."""
import sys, subprocess, numpy as np
from rates import P, probe
from track import find
def load(k, side, a, d):
    i, D, ch, f = find(k); c, sr = probe(P/f); b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(d), "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(b, "<f4").reshape(-1, ch).T.astype(float); return (x[0] if side in ("L", "one") else x[1]), sr
SM = 5
def fold(x, sr, R, up=4, bins=40):
    n = len(x); y = np.fft.irfft(np.fft.rfft(x), n*up)*up; q = np.diff(y)**2; q = np.minimum(q, np.percentile(q, 99.5)); t = (np.arange(len(q))+1)/(up*sr); T = 1/R
    ph = (t*R) % 1; z = np.exp(-2j*np.pi*ph); B = int(up*sr*.5); m = len(q)//B; c = np.array([np.sum((q[j*B:(j+1)*B]-q[j*B:(j+1)*B].mean())*z[j*B:(j+1)*B]) for j in range(m)])/B
    c = np.convolve(np.pad(c, SM, mode="edge"), np.ones(2*SM+1), "valid"); a = np.angle(c)/2/np.pi; ph = ph[:m*B]+np.repeat(a, B); H = np.bincount(((ph % 1)*bins).astype(int) % bins, q[:m*B], bins)/np.bincount(((ph % 1)*bins).astype(int) % bins, minlength=bins); H /= H.mean()
    return H, y, a, B, up
def read(y, sr, R, a, B, up):
    """value in the middle between two moments of change; the moment of change is where phase = 0"""
    out = []; s = up*sr
    for j in range(len(a)):
        t0, t1 = j*B/s, (j+1)*B/s; k = np.arange(np.ceil(t0*R+a[j]-.5), np.ceil(t1*R+a[j]-.5)); t = (k-a[j]+.5)/R*s; i = t.astype(int); g = i+1 < len(y); i, t = i[g], t[g]; w = t-i; out.append(y[i]*(1-w)+y[i+1]*w)
    return np.concatenate(out)
def nature(v):
    u = v-v.mean(); A = [np.mean(u[k:]*u[:-k])/np.mean(u*u) for k in range(1, 9)]; d = np.diff(v)**2; S = {}
    for g in (2, 3, 4, 5, 7):
        r = []
        for s in range(0, len(d)-4095, 4096): q = d[s:s+4096//g*g].reshape(-1, g).mean(0); r.append(q.max()/q.mean()-1)
        S[g] = np.median(r) if r else np.nan
    lo, hi = np.percentile(v, [.1, 99.9]); return A, S, (np.mean(v < lo+.02*(hi-lo)), np.mean(v > hi-.02*(hi-lo)))
if __name__ == "__main__":
    for k in range(1, len(sys.argv), 5):
        n, s, R, a, d = sys.argv[k:k+5]; R = float(R); x, sr = load(n, s, float(a), float(d)); H, y, ph, B, up = fold(x, sr, R); v = read(y, sr, R, ph, B, up); A, S, C = nature(v)
        W = nature(read(y, sr, R*1.0137, ph*0, B, up)); print(f"{n} {s} R {R} from {a} s, {len(v)} values | H {H.max():.1f}, width {np.sum(H > H.max()/2)}/40 | A", " ".join("%.2f" % z for z in A), "| B", " ".join("%d:%.2f" % z for z in S.items()), "| at floor %.2f, ceiling %.2f" % C, flush=True)
