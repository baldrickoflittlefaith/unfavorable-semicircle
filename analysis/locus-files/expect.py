"""expect.py DIR: the expected distances only (CHECKS.txt); from one.py. Is the code of each soundtrack in one file with the texts of LOCUS 9? See CHECKS.txt. python3 -I -B"""
import sys, numpy as np, scipy.fft as sf
D = sys.argv[1]; load = lambda n: np.fromfile(f"{D}/F{n}.bin", "u1").astype("i8"); t = load(9); n = len(t); pr = (t >= 32) & (t < 127); s = np.zeros(n, "f4"); s[1:-4] = (t[:-5] == 0) & pr[1:-4] & pr[2:-3] & pr[3:-2] & pr[4:-1]
sharp = lambda x: ((x < 0x40) | ((x >= 0x80) & (x < 0xc0))); print("LOCUS 9: beginnings of texts", int(s.sum()))
E = {0: 28302476, 13: 14151713, 4: 9434817, 3: 54635506, 1: 49918609, 15: 45201713, 12: 40484817, 8: 35767921}; R = 75000000
for x, e in E.items():
    b = load(x); g = [b[k:len(b)-7+k] for k in range(7)]; i = np.flatnonzero((g[0] >= 0x40) & (g[0] < 0x60) & (np.abs(g[1]-0x8d) <= 1) & ((g[2] & 0xc7) == 5) & sharp(g[3]) & sharp(g[4]) & sharp(g[5]) & (g[6] < 6)); T = np.unique(i+7+b[i+3]+(b[i+4] << 8)+(b[i+5] << 16)+(b[i+6] << 24)); T = T[(T >= 0) & (T < R+n)]
    N = sf.next_fast_len(R+2*n, real=True); c = sf.irfft(sf.rfft(np.bincount(T, minlength=N).astype("f4"))*np.conj(sf.rfft(s, N)), N)[:R]; w = float(c[e-1:e+2].max()); inside = int(((T >= e) & (T < e+n)).sum()); print(f"LOCUS {x:2d}: expected {e}: {w:.0f} of {inside} pointers into LOCUS 9 land on a beginning; {(c > w-.5).mean():.1e} of all distances have as many; middle count {np.median(c[e-2000000:e+2000000]):.0f}", flush=True)
