"""Next test for 7: the same sounds at another tempo?   usage: PY -B rate16d.py > rate16d.txt"""
src = open(__file__.replace("rate16d", "rate16")).read(); G = dict(__file__=__file__); exec(src[:src.index("lev =")] + src[src.index("def slow"):src.index("hp =")], G); globals().update({x: G[x] for x in ("A", "SR", "ncc", "np", "signal")})
hp = signal.butter(4, 150, "high", fs=SR, output="sos"); a = signal.sosfiltfilt(hp, A[:, 0]); T2, T3 = 206, 404; two = a[T2 * SR:396 * SR]; L = int(.25 * SR); rg = np.random.default_rng(7)
def find(y, every): 
    o = []
    for i in range(0, len(y) - L, int(every * SR)):
        p = y[i:i + L]
        if np.sqrt((p ** 2).mean()) < .02: continue
        v = ncc(two, p); j = int(v.argmax()); o.append((i / SR, j / SR, v[j]))
    return np.array(o)
for lab, y in (("part 3", a[T3 * SR:545 * SR]), ("part 3 backwards", a[T3 * SR:545 * SR][::-1]), ("part 1", a[20 * SR:160 * SR])):
    o = find(y, .2 if lab == "part 3" else .5); g = o[o[:, 2] >= .7]; print(f"{lab}: {len(g)} of {len(o)} pieces of 0.25 s stand in part 2 with 0.7 or more; middle {np.median(o[:, 2]):.2f}", flush=True)
    if len(g) < 20: continue
    x, z = g[:, 0] / .8102, g[:, 1] / 1.00267
    for per in (1, 2, 4):
        box = lambda q: np.bincount((((q % per) / per) * 40).astype(int) % 40, minlength=40); b = box(z - x); r = [box(rg.permutation(z) - x).max() for _ in range(1000)]; print(f"   beats, modulo {per}: fullest of 40 boxes {b.max()} of {len(g)} ({b.max() / len(g):.2f}) at {(b.argmax() + .5) / 40 * per:.2f}; places in random order: middle {np.median(r):.0f}, highest {max(r)}")
    print("   first hits (time in the video, place in the video, likeness):", *[f"{T3 + p:.1f}<-{T2 + q:.2f} {s:.2f}" for p, q, s in g[:40]]); u = np.round((g[:, 0] - g[:, 1]) * 200); m, k = np.unique(u, return_counts=True); print("   commonest plain distances (s, pieces):", *[(float(m[i] / 200), int(k[i])) for i in np.argsort(-k)[:6]])
