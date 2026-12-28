"""clock.py : step 1. Clock, length of a round and number of rounds of every long stretch of CLEAN's left channel. Run: PYTHON -B clock.py"""
from lib import *
ST = [(1, "webm", 667.0, 998.5), (1, "webm", 168.0, 339.0), (1, "webm", 42.0, 85.0), (1, "webm", 10.4, 21.4), (0, "webm", 724.6, 1056.0), (0, "webm", 42.0, 85.0), (2, "webm", 719.9, 1051.3), (0, "mp4", 724.6, 1056.0), (1, "mp4", 667.0, 998.5)]
def lag(x, k0, w):
    """Round length near k0 samples: likeness peak at every number of rounds up to 42, straight line through the places."""
    n = 1 << int(np.ceil(np.log2(2*len(x)))); y = x-x.mean(); a = np.fft.irfft(np.abs(np.fft.rfft(y, n))**2)[:len(x)]; out = []; k = k0
    for m in range(1, 42):
        c = int(round(k*m)); lo = max(1, c-w); j = lo+int(a[lo:c+w].argmax()); p, q, r = a[j-1:j+2]; pl = j+(p-r)/2/(p-2*q+r); k = pl/m; out.append((m, pl, a[j]/a[0]*len(x)/(len(x)-j)))
    o = np.array(out); s = np.polyfit(o[:, 0], o[:, 1], 1, w=43-o[:, 0]); return s[0], (o[:, 1]-np.polyval(s, o[:, 0])).std(), o[:, 2].min()
if __name__ == "__main__":
    for n, kind, a, b in ST:
        x = left(video(n, kind), a, b); i = np.flatnonzero(np.abs(x) > 12); s, e = i[0], i[-1]+1; y = x[s:e]; L = e-s; k0 = L/43.0
        # the line at a quarter of the clock, fine search round 257 turns a round
        t = np.arange(L); D = max(1, int(k0/1028/6)); m = L//D; z = y[:m*D].reshape(m, D).mean(1); z = z-z.mean(); tt = (np.arange(m)*D+(D-1)/2)
        P = 64; seg = m//P; f0 = 257/k0; best = max(((abs((z*np.exp(-2j*np.pi*f*tt)).sum()), f) for f in f0*(1+np.linspace(-.01, .01, 2001)))); f = best[1]
        ph = np.unwrap([np.angle((z[j*seg:(j+1)*seg]*np.exp(-2j*np.pi*f*tt[j*seg:(j+1)*seg])).sum()) for j in range(P)]); c = np.arange(P)*seg*D+seg*D/2; q = np.polyfit(c, ph, 1); f += q[0]/2/np.pi; sc = (ph-np.polyval(q, c)).std()
        r, rs, lk = lag(y, k0, max(20, int(k0/400))); clock = 4*f*FS
        print("CLEAN %d %-4s %.4f to %.4f s: %.4f s; clock %.5f values a second (phase scatter %.3f of a value); round %.3f samples (scatter %.2f), least likeness %.4f; values in a round %.4f; values in the stretch %.2f; rounds %.4f" % (n, kind, a+s/FS, a+e/FS, L/FS, clock, sc/2/np.pi*4, r, rs, lk, r*4*f, L*4*f, L/r), flush=True)
