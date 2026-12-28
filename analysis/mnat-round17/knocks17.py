"""Test 2 of CHECKS.txt: is speech under the 33 knock sounds of 12 June 2015?   PY -B knocks17.py SILERO.onnx fdr.npy > knocks17.txt"""
import sys; from common17 import *
R = 16000; rng = np.random.default_rng(17); S = seasons(); T = bank(S); K = [(f, t) for f, t in S["12"].values()]; X = [dec(D + f) for f, _ in K]; B = backwards(T, rng); names = list(T); rms = lambda x: np.sqrt((x ** 2).mean())
print(len(K), "sounds,", len(T), "characters, lengths of the sounds %.1f to %.1f s" % (min(map(len, X)) / R, max(map(len, X)) / R)); M = [Matched(x, R, 150, 7500) for x in X]
own = [max(m.score(b)[0] for b in B) for m in M]; real = [max((m.score(t)[0], c) for c, t in T.items()) for m in M]; lim = max(own)
print("KNOWN VOICE. common limit %.3f; highest real %.3f (%s); over the common limit %d of %d; over their own limit %d" % (lim, *max(real), sum(a[0] > lim for a in real), len(X), sum(a[0] > b for a, b in zip(real, own))))
print("   real scores and own limits:", " ".join("%s %s%.2f/%.2f" % (K[i][0][-15:-4], real[i][1], real[i][0], own[i]) for i in range(len(X))), flush=True)
for lev in (0, -10, -20, -30, -40):
    a = b = 0
    for _ in range(40):
        j = rng.integers(len(X)); x = X[j]; c = names[rng.integers(36)]; t = T[c]; p = rng.integers(0, len(x) - len(t) - R // 5); y = x.copy(); y[p:p + len(t)] += t / rms(t) * rms(x) * 10 ** (lev / 20); m = Matched(y, R, 150, 7500); q, k = m.score(t); w = max((m.score(u)[0], d) for d, u in T.items()); a += q > lim and abs(k - p) < .02 * R and w[1] == c; b += w[0] > lim
    print(f"   planted at {lev} dB: right character and place, over the limit {a} of 40; anything over the limit {b}", flush=True)
vad = Vad(sys.argv[1]); V = voices(sys.argv[2]); print("DETECTOR. clean speech:", sorted(round(vad(v)[0], 2) for v in V)[:5], "lowest five of 20; real sounds, share of pieces over 0.5:", sorted((round(vad(x)[0], 2) for x in X), reverse=True))
for lev in (0, -10, -20, -30, -40):
    h = 0
    for v in V:
        x = X[rng.integers(len(X))]
        while len(x) < 2 * R: x = X[rng.integers(len(X))]
        n = min(len(v), len(x)); y = x[:n] + v[:n] * rms(x) * 10 ** (lev / 20); h += vad(y)[0] > .1
    print(f"   other voices planted at {lev} dB: {h} of {len(V)}", flush=True)
