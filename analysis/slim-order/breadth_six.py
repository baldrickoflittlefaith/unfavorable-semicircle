"""BREADTH: are its 15 repeats in 90 frames what is left of six-point groups 1 2 3 3 4 1 after an even dropping of frames?   python3 analysis/slim-order/breadth_six.py > analysis/slim-order/breadth_six.txt"""
import numpy as np
R = {3, 9, 14, 19, 30, 32, 35, 46, 51, 56, 67, 72, 83, 85, 88}
for v in (0, 1):
    P = np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(int); d = np.abs(P[1:] - P[:-1]).sum(1); m = len(d) // 90; s = (d[:m * 90].reshape(m, 90) <= 2).mean(0); print(f"BREADTH {v}: places with a repeat (share of frames within 2 levels of the one before, over half): {np.flatnonzero(s > .5).tolist()} | lowest of these {s[s > .5].min():.2f}, highest of the others {s[s <= .5].max():.2f}")
res = []
for a in range(15):
    k = np.array([(n * 102 + a * 6) // 90 for n in range(91)])
    for g in range(6): p = (k + g) % 6; rep = {n for n in range(90) if k[n + 1] == k[n] + 1 and p[n] == 2}; res.append((len(rep & R), len(rep - R), a, g, sorted(rep)))
res.sort(key=lambda r: (r[1] + 15 - r[0])); print("best starts (right, extra, start in 15ths, group phase, places):", *res[:4], sep="\n  "); print("trials 90; exact:", sum(r[0] == 15 and r[1] == 0 for r in res))
rng = np.random.default_rng(0); c = [max(len(set(rng.choice(90, 15, replace=False).tolist()) & set(r[4])) for r in res) for _ in range(20000)]; print("20,000 random sets of 15 places, best of the same 90 trials: highest number right", max(c), "| average %.1f" % np.mean(c))
