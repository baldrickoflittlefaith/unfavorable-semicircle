"""Deciding test for 7: are RATE's second and third parts one sound at two speeds?   usage: PY -B rate16c.py > rate16c.txt"""
src = open(__file__.replace("rate16c", "rate16")).read(); G = dict(__file__=__file__); exec(src[:src.index("lev =")] + src[src.index("def slow"):src.index("hp =")], G); globals().update({x: G[x] for x in ("A", "SR", "slow", "ncc", "np", "signal")})
hp = signal.butter(4, 150, "high", fs=SR, output="sos")
for ch, s in ((0, "left"), (1, "right")):
    a = signal.sosfiltfilt(hp, A[:, ch]); two, three = a[206 * SR:396 * SR], a[404 * SR:545 * SR]
    for f, back in ((1.23756, 0), (1.23756, 1), (1.20, 0), (1.27, 0), (1., 0)):
        y = slow(three, f)[::-1] if back else slow(three, f); L = int(.55 * SR); v = np.array([ncc(two, y[i:i + L]).max() for i in range(0, len(y) - L, int(1.5 * SR))]); print(f"{s}: third part slowed {f}{' and turned' if back else ''}: {np.mean(v >= .5):.2f} of {len(v)} pieces reach 0.5; middle {np.median(v):.2f}, highest {v.max():.2f}", flush=True)
    for lab, lag in (("17.6048 (part 1)", 17.60485), ("4 bars of 1.00267 (part 2)", 4.01069), ("4 bars of 0.8102 (part 3)", 3.2408)):
        k = int(round(lag * SR)); w = 8 * SR; print(f"{s}: likeness with itself {lab} later, windows of 8 s:", *[f"{t}:{np.dot(a[t * SR:t * SR + w], a[t * SR + k:t * SR + k + w]) / np.sqrt((a[t * SR:t * SR + w] ** 2).sum() * (a[t * SR + k:t * SR + k + w] ** 2).sum() + 1e-9):.2f}" for t in range(0, 546 - 8 - int(lag) - 2, 8)])
