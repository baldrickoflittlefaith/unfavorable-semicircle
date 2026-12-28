"""F7 of CHECKS.txt: every pair of seasons that shares a short one (12 or 22), lined up by color at every offset, against 500 copies in which the short one is cut in pieces of 5 to 10 videos and shuffled.
From the project folder:  PYTHON -B analysis/video-order/twice.py FOLDER > analysis/video-order/twice.txt      (FOLDER from copies.py; with the word "more" after FOLDER: the five closest pairs with 500 copies of two kinds)"""
import csv
import sys

import numpy as np

rng = np.random.default_rng(22)


def best(a, b):
    """Highest correlation of the short list a along b, with at least half of a on b."""
    n, m = len(a), len(b)
    size = 1 << int(np.ceil(np.log2(n + m)))
    c = sum(np.fft.irfft(np.fft.rfft(b[:, k], size) * np.conj(np.fft.rfft(a[:, k], size)), size) for k in range(3))
    lag = np.r_[np.arange(size // 2), np.arange(size // 2) - size // 2]
    over = np.minimum(n, m - lag) - np.maximum(0, -lag)
    return np.where(over >= n / 2, c / np.maximum(over, 1) / 3, -9).max()


for name in ("OLD", "NEW"):
    seasons = {}
    for r in csv.DictReader(open(f"{sys.argv[1]}/{name}/first.csv", encoding="utf-8")):
        if r["series"] == "unnamed":
            seasons.setdefault(int(r["season"]), []).append([int(r[c] or 0) for c in "rgb"])
    seasons = {s: np.array(v, float) for s, v in seasons.items() if len(v) >= 60}
    seasons = {s: (v - v.mean(0)) / (v - v.mean(0)).std() for s, v in seasons.items()}
    for short in (22, 12):
        a = seasons[short]
        copies = []
        for _ in range(500):
            cuts = np.cumsum(rng.integers(5, 11, len(a)))
            pieces = np.split(a, cuts[cuts < len(a)])
            copies.append(np.concatenate([pieces[i] for i in rng.permutation(len(pieces))]))
        for s, b in seasons.items():
            if len(sys.argv) > 2 and (name, short, s) in [("NEW", 22, 5), ("NEW", 22, 7), ("NEW", 12, 7), ("NEW", 12, 16), ("OLD", 12, 16)]:
                longer = []
                for _ in range(500):
                    cuts = np.cumsum(rng.integers(20, 31, len(a)))
                    pieces = np.split(a, cuts[cuts < len(a)])
                    longer.append(np.concatenate([pieces[i] for i in rng.permutation(len(pieces))]))
                real = best(a, b)
                for kind, q in (("5 to 10", copies), ("20 to 30", longer)):
                    c = np.array([best(x, b) for x in q])
                    print(f"{name} season {short} on season {s:2}: {real:.3f}; copies in pieces of {kind}: highest {c.max():.3f}, as high {(c >= real).sum()} of 500", flush=True)
            elif len(sys.argv) == 2 and len(b) > len(a) and s in (1, 3, 4, 5, 6, 7, 10, 16, 17):
                real, c = best(a, b), np.array([best(x, b) for x in copies[: 500 if len(b) < 2000 else 100]])
                print(f"{name} season {short} on season {s:2}: {real:.3f}; copies: middle {np.median(c):.3f}, highest {c.max():.3f}, as high {(c >= real).sum()} of {len(c)}", flush=True)
