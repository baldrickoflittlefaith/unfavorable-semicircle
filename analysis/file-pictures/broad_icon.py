"""broad_icon.py BROAD.webm SILVERLIGHT_DIR WORK > broad_icon.txt : the two icons of Silverlight.ConfigurationUI.dll in BROAD's sound. The clock is fitted on bytes before and after the icons only."""
import sys, numpy as np
from PIL import Image
from losses import decode
F, SL, W = sys.argv[1:4]; b = np.fromfile(SL+"/silverlightconfigurationuiDLL", "u1").astype("f8"); T0 = 1766.; fs = 44100; x = decode(F, fs, ("-ss", str(T0), "-t", "44"))[:, 0].astype("f8")
c = np.r_[0, np.cumsum(x)]; R = 4419.1909
def ticks(first, n, shift, rate=R):
    """the wave at the bytes first ... first+n-1; shift: seconds from T0 at which byte 47079 begins"""
    t = shift+(np.arange(n)+first-47079)/rate; g = lambda s: np.interp(s*fs, np.arange(len(c)), c); return (g(t+.75/rate)-g(t+.25/rate))/(fs/rate/2)
def hp(v): return v-np.convolve(v, np.ones(9)/9, "same")
def like(a, z): a = a-a.mean(); z = z-z.mean(); return float((a*z).sum()/np.sqrt((a*a).sum()*(z*z).sum()+1e-12))
BEFORE, AFTER = (40000, 7000), (59000, 5000); best = max((like(hp(ticks(*BEFORE, s)), hp(b[BEFORE[0]:sum(BEFORE)]))+like(hp(ticks(*AFTER, s)), hp(b[AFTER[0]:sum(AFTER)])), s) for s in np.arange(2.70, 3.15, .00002)); s = best[1]
print("clock from the bytes before and after: byte 47,079 at %.5f s; likeness of those two stretches %.3f each on average" % (T0+s, best[0]/2))
V = ticks(38000, 170000, s); rng = np.random.default_rng(3); ims = []
def norm(q): q = q-q.mean(0); return q
for a, n in ((47880+40, 48), (57520+40, 16)):
    w = 4*n; v = V[a-38000:a-38000+w*n].reshape(n, w); g = b[a:a+w*n].reshape(n, w); k = lambda u: like(u, g); true = k(v); o = [k(V[i:i+w*n].reshape(n, w)) for i in rng.integers(0, 170000-w*n, 4000) if abs(i-(a-38000)) > w*n][:2000]
    all_ = [like(b[i:i+w*n], v.ravel()) for i in rng.integers(100000, 760000, 2000)]; sh = [k(v[rng.permutation(n)]) for _ in range(1000)]; mir = v.reshape(n, n, 4)[:, ::-1].reshape(n, w)
    print("%d x %d: bytes %d to %d, heard from %.2f to %.2f s; likeness %.3f (without slow changes %.3f); upside down %.3f, mirrored %.3f; rows in 1,000 other orders at most %.3f; the sound at %d other places at most %.3f; the genuine bytes of 2,000 other places at most %.3f" % (n, n, a, a+w*n, T0+s+(a-47079)/R, T0+s+(a+w*n-47079)/R, true, like(hp(v.ravel()), hp(g.ravel())), k(v[::-1]), k(mir), max(sh), len(o), max(o), max(all_)))
    for c0, m in ((0, "blue"), (1, "green"), (2, "red"), (3, "solid")): print("    %s %.3f" % (m, like(v[:, c0::4], g[:, c0::4])), end="")
    print()
    np.savez(W+"/icon%d.npz" % n, v=v, g=g)
