"""overlap.py LETTERS.npz KEY.npy : test 4 of CHECKS-source.txt. Does any stretch of 0.05 s of one noise return in another noise, or elsewhere in the same one? Averages at 11,025 samples a second; likeness 1 is identical. Planted: 0.1 s of the noise for e copied into the noise for A."""
import sys, numpy as np
from scipy.signal import resample_poly
from scipy.fft import rfft, irfft, next_fast_len
d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); pad = int(d["pad"]); G = sorted(key); N = 11020; m = 551
Y = np.array([resample_poly(d["avg"][g][pad:pad+44100], 1, 4)[:N] for g in G]); I = {key[g]: g for g in G}
def run(Y, only=None):
    y = np.concatenate([np.r_[v-v.mean(), np.zeros(m)] for v in Y]).astype("f4"); n = next_fast_len(len(y)+m, True); F = rfft(y, n); c = np.r_[0, np.cumsum(y.astype(float))]; c2 = np.r_[0, np.cumsum(y.astype(float)**2)]; E = np.sqrt(np.maximum(c2[m:]-c2[:-m]-(c[m:]-c[:-m])**2/m, 1)); st = N+m; o = []; E[np.arange(len(E)) % st > N-m] = np.inf
    for g in (range(len(Y)) if only is None else only):
        for a in range(0, N-m, m//2):
            t = Y[g][a:a+m]-Y[g][a:a+m].mean(); t = t/np.linalg.norm(t); v = []
            for q in (t, t[::-1]): z = irfft(F*np.conj(rfft(q.astype("f4"), n)), n)[:len(E)]/E; z[max(0, g*st+a-m):g*st+a+m] = 0; j = int(z.argmax()); v += [z[j], j]
            o.append((v[0], v[2], g, a, v[1]//st, v[1] % st))
    return o
def tell(word, Q, G):
    o = run(Q); b = max(q[1] for q in o); hit = [r for r in o if r[0] > .6 and r[0] > 1.5*b]; print("%s: %d stretches; highest likeness elsewhere %.3f, with the stretch backwards %.3f; shared (over 0.6 and over 1.5 times backwards): %d" % (word, len(o), max(o)[0], b, len(hit)))
    for r in sorted(o, reverse=True)[:4]: print("  %r at %.3f s and %r at %.3f s: %.3f" % (key[G[r[2]]], r[3]/11025, key[G[r[4]]], r[5]/11025, r[0]))
tell("all 34 noises", Y, G); k = [i for i, g in enumerate(G) if key[g] != "v"]; Z = Y.copy(); Z[I["A"]][3000:4102] = Y[I["e"]][5000:6102]
tell("without v", Y[k], [G[i] for i in k]); tell("without v, planted", Z[k], [G[i] for i in k])
