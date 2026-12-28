"""pairs.py LETTERS.npz KEY.npy NAME : the pair test. Run once for the real averages and once for each of our rows."""
import sys; av = sys.argv; sys.argv = av[:3]+["sinc", "40"]
import numpy as np, edge as E
K = E.K; A, key, pad, n, m0, fs, S, H = K.A, K.key, K.pad, K.n, K.m0, K.fs, K.S, K.H; N = np.load(av[1])["n"]; k = E.curve(.475); ok = 0; tot = 0; v2 = 0
for g in sorted(key):
    if g >= len(N) or N[g] < 5: continue
    y = A[g][pad+m0:pad+n-m0]; fr = []
    for p in range(0, 24, 2): v, m, _ = E.fit(y, K.matrix(k, p*fs/5000/24), np.zeros(5000+4*H+10), np.arange(0), 15); fr.append(m)
    p = 2*int(np.argmin(fr)); v, m, _ = E.fit(y, K.matrix(k, p*fs/5000/24), np.zeros(5000+4*H+10), np.arange(0), 80); s = v[H:H+4992] > 0; r = []
    for a in range(4): c = s[a:a+4988]; c = c[:len(c)//4*4].reshape(-1, 4); r.append((np.mean(c[:, 0] == c[:, 1]), np.mean(c[1:, 0] != c[:-1, 0]), np.mean(c[:, 0])))
    q = [z for z in r if z[1] >= .3 and z[0] >= .95]; b = max(r, key=lambda z: z[0]*(z[1] >= .3)); tot += 1; ok += len(q) > 0; v2 += len(q) == 2; print("  %-4r miss %.0f  best pair: agree %.3f flip %.2f at the top %.2f  %s" % (key[g], m, *b, "PAIR x%d" % len(q) if q else ""), flush=True)
print("%s: PAIR in %d of %d characters, two pairs in %d" % (av[3], ok, tot, v2))
