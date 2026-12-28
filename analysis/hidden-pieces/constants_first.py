"""constants.py [name part ...] : omissions at SoundTouch's own piece lengths (CHECKS.txt). For each side: R and eight bands, power at the first 8 overtones of 44,100/P, in one phase over parts of up to 480 s (at most 5 parts), in units of the surroundings, capped at 40, summed. The same for lengths between."""
import sys, time, numpy as np, torch; from sounds import *; import scan
torch.set_num_threads(4); OLD = [int(44100*m/1000)-352 for m in range(50, 126)]; NEW = [int(44100*m/1000)-352 for m in range(40, 91)]; PS = np.array(sorted(set(OLD+NEW))+[]); rng = np.random.default_rng(3); q = rng.uniform(PS.min()-20, PS.max()+20, 4000); NUL = q[np.abs(q[:, None]-PS[None]).min(1) > 7][:400]; ALL = np.r_[PS, NUL].astype(float)
def series(x, sr):
    """R and the loudness of eight bands, about 1,000 a second, evened by the half second; made in pieces of 60 s"""
    X = torch.from_numpy(x.copy()); R = scan.loud(scan.lines_out(X, sr)**2, 11); V = [("R", torch.log(R+1e-2).numpy(), 11025/11)]; B, rb = scan.bands(X, sr); V += [("B%d" % (i+1), b, rb) for i, b in enumerate(B.numpy())]; return V
def power(V, Ps, H=8):
    o = np.zeros((len(V), H, len(Ps)))
    for iv, (k, v, rt) in enumerate(V):
        m = int(rt/2)|1; c = np.cumsum(np.r_[0, np.pad(v, m//2, "edge")]); v = v-(c[m:]-c[:-m])/m; v = np.clip(v/(1.48*np.median(np.abs(v))+1e-9), -5, 5)*np.hanning(len(v)); N = 1 << int(np.ceil(np.log2(len(v)))+2); S = np.abs(np.fft.rfft(v, N))**2; fr = rt/N; w = max(1, int(1/fr)); n = len(S)//w; bg = np.median(S[:n*w].reshape(n, w), 1)/np.log(2)
        for h in range(1, H+1):
            f = 44100/Ps*h; j = np.round(f/fr).astype(int); ok = j < len(S)-1; j = np.minimum(j, len(S)-2); o[iv, h-1] = np.where(ok, np.maximum(np.maximum(S[j-1], S[j]), S[j+1])/(bg[np.minimum(j//w, n-1)]+1e-20), 0)
    return o
def run(n, f, ch, sr, d, part=480.):
    k = max(1, min(5, int(np.ceil(d/part)))); L = min(part, d/k); at = np.linspace(0, d-L, k); T = {}; same = None
    for a in at:
        x = read(f, a, L, ch, sr)
        if x.shape[-1] < 8*sr: continue
        if ch == 2 and same is None and x.std() > 1e-3: same = np.corrcoef(x[:, ::7])[0, 1] > .9995
        for s in range(ch):
            if (s and same) or x[s].std() < 2e-4: continue
            y = x[s]; e = np.flatnonzero(np.abs(y) > 1e-4); y = y[e[0]:e[-1]+1]
            if len(y) < 8*sr: continue
            T.setdefault(s, []).append(np.minimum(power(series(y, sr), ALL), 40))
    return {s: np.array(v) for s, v in T.items()}
if __name__ == "__main__":
    for l in table():
        n, c, sr, ch, d, f = l
        if sys.argv[1:] and not any(w in n for w in sys.argv[1:]): continue
        t = time.time(); T = run(n, P/f, min(2, int(ch)), int(sr), float(d))
        for s, A in T.items():
            q = np.log(A+.3).mean((0, 1, 2)); m, sd = q[len(PS):].mean(), q[len(PS):].std(); z = (q-m)/sd; o = np.argsort(-z[:len(PS)])[:3]; print("%-26s %d parts %d | " % (n, s, len(A))+"  ".join("%d%s z %.1f" % (PS[i], "" if PS[i] in OLD else " new", z[i]) for i in o)+" | between: highest %.1f at %.1f%s | %.0f s" % (z[len(PS):].max(), NUL[z[len(PS):].argmax()], "  <== FOUND" if z[o[0]] > z[len(PS):].max() else "", time.time()-t), flush=True); np.save("SCRATCH/hidden-pieces/const_%s_%d.npy" % (n.replace("/", "~"), s), A)
