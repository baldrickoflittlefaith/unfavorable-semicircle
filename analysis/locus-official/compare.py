"""compare.py SOUND.bin AT FILE START LENGTH NAME [CONTROL...]: file bytes START..START+LENGTH against the decoded sound (one byte a value) from value AT, one line. A-law heights, each block less its mean, correlation; blocks 4,096 and 256.
CONTROL = PATH:OFFSET, another file cut from OFFSET. Bytes are only read. Run with python -I -B."""
import sys, numpy as np, scipy.fft as sf
a = np.arange(256) ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; v = np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0)); L = (np.where(a & 128, v, -v)/256).astype("f8")
def score(u, x, W):
    n = min(len(u), len(x))//W; U = L[u[:n*W]].reshape(n, W); X = L[x[:n*W]].reshape(n, W); fu, fx = X.std(1), U.std(1)
    U = U-U.mean(1)[:, None]; X = X-X.mean(1)[:, None]; r = (U*X).sum(1)/np.sqrt((U*U).sum(1)*(X*X).sum(1)+1e-9); return r, fu, fx
def line(tag, u, x, W, show=False):
    r, sf_, ss = score(u, x, W); k = sf_ >= (2 if W == 4096 else 4); g = r[k]
    print(f"  {tag:34s} blocks of {W:4d}: {len(r):6d}, nearly constant {np.sum(~k):5d}, judged {k.sum():6d}, at 0.95 {np.sum(g >= .95):6d} = {100*np.mean(g >= .95):6.2f}%, middle {np.median(g):.4f}, lowest {g.min():.3f}, highest {g.max():.3f}")
    if show: B = np.flatnonzero(k & (r < .95)); print("   misses (block, place in file, likeness, spread file, spread sound, bytes unequal):", len(B)); [print(f"    {i} {START+i*W} {r[i]:.3f} {sf_[i]:.1f} {ss[i]:.1f} {np.sum(u[i*W:i*W+W] != x[i*W:i*W+W])}") for i in B]
if __name__ == "__main__":
    S, AT, F, START, N, name = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    U = np.fromfile(S, "u1"); X = np.fromfile(F, "u1"); u = U[AT:AT+N]; x = X[START:START+N]; n = min(len(u), len(x)); print(name, "bytes on the line", n, "equal bytes", f"{100*np.mean(u[:n] == x[:n]):.2f}%", "differences of height, middle and 99th in 100", np.percentile(np.abs(L[u[:n]]-L[x[:n]]), [50, 99]).round(2))
    for W in (4096, 256):
        line("the file", u, x, W, True); line("control: backwards", u, X[::-1][START:START+N], W); line("control: 4,096 bytes beside", u, np.roll(X, 4096)[START:START+N], W); line("control: 1 byte beside", u, np.roll(X, 1)[START:START+N], W)
        for c in sys.argv[7:]: p, o = c.rsplit(":", 1); line("control: "+p.rsplit("/", 1)[1][-20:], u, np.fromfile(p, "u1")[int(o):int(o)+N], W)
    M = 1 << 25; Q = sf.rfft(L[X], M); c = np.cumsum(np.r_[0, L[X]]); q = np.cumsum(np.r_[0, L[X]**2]); W = 4096; sd = np.sqrt(np.maximum(q[W:]-q[:-W]-(c[W:]-c[:-W])**2/W, W*4)); ok = 0; T = 0; out = []
    r, fu, _ = score(u, x, W); C = np.flatnonzero(fu >= 2); J = C[np.linspace(0, len(C)-1, 10).astype(int)]
    for i in J:
        z = L[u[i*W:i*W+W]]; z = z-z.mean(); g = sf.irfft(Q*np.conj(sf.rfft(z, M)), M)[:len(sd)]/sd/np.sqrt((z*z).sum()); k = int(g.argmax()); out.append((k-i*W-START, round(float(g[k]), 3))); ok += k == i*W+START
    print("  free search of ten stretches over the whole file: on the line", ok, "of 10; (off by, likeness)", out)
