"""Additions to test 7.   usage: PY -B rate16b.py > rate16b.txt"""
src = open(__file__.replace("rate16b", "rate16")).read(); i = src.index("lev ="); j = src.index("hp ="); k = src.index("def repeats"); m = src.index("for ch, s in"); G = dict(__file__=__file__); exec(src[:i] + src[j - src[i:j].__len__() + src[i:j].index("def slow"):j] + src[k:m] + src[src.index("def half"):src.index("print(\"share of energy")], G); globals().update({x: G[x] for x in ("A", "B", "SR", "slow", "ncc", "repeats", "half", "np", "signal")})
hp = signal.butter(4, 150, "high", fs=SR, output="sos"); a = signal.sosfiltfilt(hp, A[:, 0]); x = signal.sosfiltfilt(hp, slow(B[:, 0], 1.132)); L = int(.45 * SR); print(f"BROTHER 16 slowed 1.132 times lasts {len(x) / SR:.2f} s"); print("piece of RATE, likeness, place in the slowed BROTHER 16:", *[(lambda v: f"{t}:{v.max():.2f}@{int(v.argmax()) / SR:.1f}")(ncc(x, a[int(t * SR):int(t * SR) + L])) for t in range(180, 216)])
print("larger side, by half seconds, left:", *[f"{t}:{half(A[int(t * SR):int((t + .5) * SR), 0]):.2f}" for t in np.r_[np.arange(200, 216, .5), np.arange(244, 256, .5)]])
F = []
for t in range(200, 540, 20):
    o = repeats(A[t * SR:min(t + 40, 546) * SR, 0], .9, 25); F += [z for z in o if z[1] >= .3]; print(f"   {t}-{t + 40} s, left: repeats of 0.9 s and more", *o)
F = np.array(sorted({z[0] for z in F if z[0] > 3.5 or True})); print("repeats of likeness 0.3 or more:", F.tolist())
def miss(b, v): return np.abs(v / b - np.round(v / b)) * b
S = [v for v in F if v > 1.5]; bars = np.linspace(.9, 1.1, 1001); near = lambda b: sum(miss(b, np.array(S)) < .003); print("within 3 ms of a multiple of 1.00267 s:", near(1.00267), "of", len(S), "| other bars from 0.9 to 1.1 s: middle", float(np.median([near(b) for b in bars])), "highest", max((near(b), round(float(b), 4)) for b in bars))
