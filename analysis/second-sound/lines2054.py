"""lines2054.py : are the steady lines of SECOND 2054 the overtones of one repeating loop? The strongest narrow lines of the wave are laid on whole multiples of 1/T."""
import numpy as np; from feat import *
rng = np.random.default_rng(2)
for k in ("SECOND 2054", "SECOND 2057", "STRAND 1", "SECOND 737"):
    x = seven(k)[:, 0].astype(float); x = x[:int(70.5*SR)] if "2054" in k else x; n = len(x); S = np.abs(np.fft.rfft(x*np.hanning(n), 2*n)); f = np.fft.rfftfreq(2*n, 1/SR); m = (f > 600) & (f < 6000); S, f = S[m], f[m]; b = len(S)//4000; med = np.repeat(np.median(S[:b*4000].reshape(-1, b), 1), b); r = S[:b*4000]/med; L = []
    for _ in range(60): j = int(r.argmax()); L.append((f[j], r[j])); r[max(0, j-8):j+9] = 0
    F = np.array([q[0] for q in L]); T = np.exp(np.arange(np.log(.3), np.log(8), 2e-6*20)); 
    def best(F): 
        o = (9, 0)
        for a in range(0, len(T), 20000): q = (((F[None]*T[a:a+20000, None])+.5) % 1-.5); c = np.abs(np.exp(2j*np.pi*q).mean(1)); j = int(c.argmax()); o = min(o, (1-c[j], T[a+j]))
        return 1-o[0], o[1]
    g = best(F); q = lambda t: abs(np.exp(2j*np.pi*F*t).mean()); lk = [best(np.sort(rng.uniform(600, 6000, 60)))[0] for _ in range(20)]; print(k, "lines %.0f to %.0f times the level around them; best loop %.5f s, agreement %.3f (20 random sets: at most %.3f); at 3.75 s %.3f, at 0.1209677 s %.3f" % (L[0][1], L[-1][1], g[1], g[0], max(lk), max(q(t) for t in np.arange(3.7495, 3.7505, .00001)), q(.1209677)))
    o = [t for t in (3.75/i for i in range(1, 13))]; print("    3.75 s divided by 1 to 12:", [round(float(max(q(t*(1+e)) for e in np.linspace(-1e-4, 1e-4, 21))), 2) for t in o])
