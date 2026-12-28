"""A: the width of BRILL's picture from the saved videos alone. nice PYTHON -B analysis/brill-page/width.py > analysis/brill-page/width.txt"""
import numpy as np
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99
x = np.full(29274, np.nan); x[z["num"][s]] = z["rgb"][s].astype(float).mean(1)
def like(k):
    a, b = x[:-k], x[k:]; m = ~(np.isnan(a) | np.isnan(b)); return float(np.corrcoef(a[m], b[m])[0, 1])
L = {k: like(k) for k in range(1, 5001)}
if __name__ == "__main__":
    print(np.sum(~np.isnan(x)), "videos. Likeness of brightness with that of the video so many numbers later (1 identical, 0 unrelated)")
    print("  ", ", ".join(f"{k}: {L[k]:.3f}" for k in (1, 2, 5, 10, 20, 50, 500, 990, 995, 998, 999, 1000, 1001, 1002, 1005, 1010, 1500, 2000, 3000, 4000, 5000)))
    for lo, hi in ((100, 1900), (1100, 2900), (2100, 3900), (3100, 4900)):
        r = sorted(range(lo, hi + 1), key=lambda k: -L[k]); far = next(k for k in r if abs(k - r[0]) > 50); print(f"   best of {lo} to {hi}:", ", ".join(f"{k} ({L[k]:.3f})" for k in r[:5]), f"; best more than 50 away: {far} ({L[far]:.3f})")
