"""one.py DIR: is the code of each soundtrack in one file with the texts of LOCUS 9? See CHECKS.txt. python3 -I -B"""
import sys, numpy as np, scipy.fft as sf
D = sys.argv[1]; load = lambda n: np.fromfile(f"{D}/F{n}.bin", "u1").astype("i8"); t = load(9); n = len(t); pr = (t >= 32) & (t < 127); s = np.zeros(n, "f4"); s[1:-4] = (t[:-5] == 0) & pr[1:-4] & pr[2:-3] & pr[3:-2] & pr[4:-1]
sharp = lambda x: ((x < 0x40) | ((x >= 0x80) & (x < 0xc0))); print("LOCUS 9: beginnings of texts", int(s.sum()))
def vote(T, R):
    """T = targets (each once) counted from X's start; count of T-D on a beginning, for every D in 0..R"""
    T = np.unique(T[(T >= 0) & (T < R+n)]); N = sf.next_fast_len(R+2*n, real=True); h = np.bincount(T, minlength=N).astype("f4"); m = len(T); c = sf.irfft(sf.rfft(h)*np.conj(sf.rfft(s, N)), N)[:R]; mu, sd = c.mean(), c.std(); k = int(c.argmax()); v = c[k]; c[max(0, k-16):k+17] = 0; k2 = int(c.argmax()); return m, k, float(v), float((v-mu)/sd), k2, float((c[k2]-mu)/sd)
q = [t[k:n-7+k] for k in range(8)]; ok = (q[7] == 0) & (q[6] == 0) & (q[5] == 0) & (q[4] == 1) & (q[3] >= 0x80) & (q[3] < 0x84) & sharp(q[0]) & sharp(q[1]) & sharp(q[2]); r = (q[0]+(q[1] << 8)+(q[2] << 16)+((q[3]-0x80) << 24))[ok]; print("own pointers %d: LOCUS 9 begins at address 0x180000000 + %d (0x%x), %.0f hits, %.1f sd; second %d, %.1f sd" % ((lambda a: (a[0], a[1], a[1], *a[2:]))(vote(r, 70000000))), flush=True)
for x in (0, 13, 4, 3, 1, 15, 12, 8, 14):
    b = load(x); g = [b[k:len(b)-7+k] for k in range(7)]; i = np.flatnonzero((g[0] >= 0x40) & (g[0] < 0x60) & (np.abs(g[1]-0x8d) <= 1) & ((g[2] & 0xc7) == 5) & sharp(g[3]) & sharp(g[4]) & sharp(g[5]) & (g[6] < 6)); d = b[i+3]+(b[i+4] << 8)+(b[i+5] << 16)+(b[i+6] << 24); print("LOCUS %2d: %d pointers; LOCUS 9 begins %d after its start, %.0f hits, %.1f sd; second %d, %.1f sd" % ((x,)+vote(i+7+d, 75000000)), flush=True)
