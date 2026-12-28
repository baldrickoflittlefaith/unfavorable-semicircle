"""tofile.py VDIR NAME START OUT [END]: file bytes of a stretch of NAME. START (- = the first) = place of a HIGH byte (its low byte is one before). Pieces of 16,384 values with 1,024 of overlap.
The low bytes take only the values -2 to 5; they fix the slow drift that the sound lacks. The file byte is the high byte, plus one where the low byte is negative.
Writes OUT.bin (nearest byte) and OUT.npy (height at each high byte, with the borrow put back as height of the high byte itself, float)."""
import resource, sys, numpy as np, scipy.fft as sf; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from decode import law, load, parity
L = law("alaw"); LO = np.array([0, 1, 2, 3, 4, 5, 255, 254]); PL = np.array([.38, .05, .15, .04, .05, .01, .2, .12])
def piece(y, c0=None, cut=.032):
    """y starts with a low byte. returns heights with drift restored"""
    n = len(y); F = sf.rfft(y); q = np.arange(len(F))/n; free = q < cut; hist = None; best = None; t = L[LO]
    def run(x, ss, H):
        for s in ss:
            e = np.empty(n); l = x[::2]; W = np.exp(-.5*((l[:, None]-t)/s)**2)*PL+1e-12*np.exp(-np.abs(l[:, None]-t)/9); e[::2] = (W@t)/W.sum(1); h = x[1::2]; j = np.clip(np.round((h+170)*4).astype(int), 0, 1360); G = np.arange(1361)/4-170; K = np.exp(-.5*((G[:, None]-L)/s)**2)*H+1e-12; z = K.sum(1); e[1::2] = ((K@L)/z)[j]; H = (K/z[:, None]*np.bincount(j, minlength=1361)[:, None]).sum(0)+1; H /= H.sum(); Y = sf.rfft(e); Y[~free] = F[~free]; x = sf.irfft(Y, n)
        s = ss[-1]; l = x[::2]; ll = np.log((np.exp(-.5*((l[:, None]-t)/.6)**2)*PL).sum(1)+1e-6).mean()+np.log((np.exp(-.5*((x[1::2][:, None]-L)/.6)**2)*H).sum(1)+1e-6).mean(); return x, H, ll
    for c in ([c0] if c0 is not None else np.arange(-32, 10, 6.)):
        x, H, ll = run(y+c, np.geomspace(5, .8, 9), np.full(256, 1/256))
        if best is None or ll > best[2]: best = (x, H, ll, c)
    x, H, ll = run(best[0], np.geomspace(.8, .35, 8), best[1]); return x, ll, best[3]
def whole(V, name, low, start, end, out, M=16384, O=1024):
    """piece by piece from memory-mapped files; heights go straight into OUT.npy (memory-mapped, 32-bit), so memory does not grow with the length"""
    N = len(np.load(f"{V}/{name}.npy", mmap_mode="r")); n = (min(end or N, N)-(start-1))//2*2; X = np.lib.format.open_memmap(out+".npy", "w+", "f4", (n,)); LLs = []
    for a in range(0, n, M-2*O):
        s = max(0, min(a, n-M)); x, ll, c = piece(load(V, name, low, s+start-1, min(s+M, n)+start-1)); k = 0 if s == 0 else O; X[s+k:s+len(x)] = x[k:]; LLs.append(round(ll, 2))
        if s+M >= n: break
    X.flush(); return X, LLs
def tobytes(X, out, B=65536):
    """nearest bytes, 65,536 values at a time, written as they come"""
    c = np.zeros(256, int); q = 0.
    with open(out+".bin", "wb") as f:
        for i in range(0, len(X), B):
            x = np.asarray(X[i:i+B], "f8"); l, h = x[::2], x[1::2]; lo = LO[np.abs(l[:, None]-L[LO]).argmin(1)]; hi = np.abs(h[:, None]-L).argmin(1); f.write(((hi+(lo > 127)) & 255).astype("u1").tobytes()); c += np.bincount(lo, minlength=256); q += ((l-L[lo])**2).sum()
    return c, (q/c.sum())**.5
if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); low = parity(*sys.argv[1:3]); st = int(sys.argv[3]) if sys.argv[3] != '-' else 14+(low+14+1) % 2
    X, ll = whole(sys.argv[1], sys.argv[2], low, st, int(sys.argv[5]) if len(sys.argv) > 5 else None, sys.argv[4]); c, e = tobytes(X, sys.argv[4])
    print(sys.argv[2], "first high byte at value", st, "bytes", c.sum(), "scatter of the low bytes", round(e, 3), "low bytes", {int(v): round(float(c[v]/c.sum()), 3) for v in np.flatnonzero(c)}, "likelihood by piece, min/median", min(ll), float(np.median(ll)), "| most memory used %.2f GB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20))
