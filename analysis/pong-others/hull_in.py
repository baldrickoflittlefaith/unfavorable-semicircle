"""hull_in.py HULL_BYTES : test 4 of CHECKS.txt. HULL's bytes against the sounds of season 15 and backwards."""
import sys, collections, numpy as np, scipy.fft as sf
sys.path.insert(0, "analysis/pong-others"); import lib
def like(S, tm, n, FS, c1, c2):
    L = len(tm); t = tm-tm.mean(); k = sf.irfft(FS*sf.rfft(t, n).conj(), n)[:len(S)-L+1]; v = (c2[L:]-c2[:-L])-(c1[L:]-c1[:-L])**2/L; return k/np.sqrt(np.maximum(v, 30.*L)*max(t@t, 1e-9))
def rows_on(S, y, W=120, step=60, lim=.9, mx=400, ch=1):
    """share of rows of y at one distance in S, distance, share at any place, middle best likeness"""
    n = sf.next_fast_len(len(S)+W, real=True); FS = sf.rfft(S, n); c1 = np.r_[0, np.cumsum(S)]; c2 = np.r_[0, np.cumsum(S*S)]; A = [a for a in range(0, len(y)-W+1, step) if y[a:a+W].std() > 8]
    if len(A) > mx: A = [A[i] for i in np.linspace(0, len(A)-1, mx).astype(int)]
    hit = collections.Counter(); anyw = 0; top = []
    for a in A:
        r = like(S, y[a:a+W], n, FS, c1, c2); k = np.flatnonzero(r >= lim); k = k[(k-a) % ch == 0]; anyw += len(k) > 0; top.append(r.max())
        for q in k: hit[int(q)-a] += 1
    d, k = hit.most_common(1)[0] if hit else (0, 0); return k/max(1, len(A)), d, anyw/max(1, len(A)), float(np.median(top)) if top else 0, len(A)
if __name__ == "__main__":
    h = np.load(sys.argv[1]); h = h["b"] if hasattr(h, "files") else h; h = np.clip(np.round(h[:22079]), 0, 255).astype("u1")
    for c in lib.CL:
        S = lib.noise(c); e = lib.CL[c][1]; out = []
        for nm, b in (("forwards", h), ("backwards", h[::-1])):
            q = max((rows_on(S, lib.wave(b, c, ph), ch=lib.CL[c][2]) for ph in ((0, 1) if e == "s16" else (0,))), key=lambda z: (z[0], z[2])); out.append("%s: at one distance %.1f %% (distance %d), at any place %.1f %%, middle likeness %.2f, rows %d" % (nm, 100*q[0], q[1], 100*q[2], q[3], q[4]))
        print(c, e, " | ".join(out), flush=True)
