"""Every frame of MOTH against the chart (analysis/ramps/model.py used every second frame). Input: one mean colour a frame, viewer/composites/series/moth-*.rgb.
The 26 files of 1,000,001 frames open with one frame shown twice; it is skipped. Two passes: average the chart, then measure each video.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/moth-page/walk/every_frame.py > analysis/moth-page/walk/every_frame.txt"""
import numpy as np
BASIC = [(54, 55, 99), (6, 99, 0), (18, 0, 99), (54, 55, 0), (18, 0, 99)]; R = []
for s, back in ((1, 0), (3, 1), (9, 0), (3, 1)): R += [(s * h, b, a) if back else (s * h, a, b) for h, a, b in (BASIC[::-1] if back else BASIC)]
H, A, B = np.array(R).T; END = np.cumsum(H * abs(B - A) * 99); BEG = END - H * abs(B - A) * 99
def place(n):
    n = n % END[-1]; p = np.searchsorted(END, n, "right"); k = (n - BEG[p]) // H[p]
    return np.where(B[p] > A[p], A[p] * 99 + k, A[p] * 99 - 1 - k), H[p]
def video(k): x = np.fromfile(f"viewer/composites/series/moth-{k}.rgb", np.uint8).reshape(-1, 3); return x[len(x) - 1000000:] if len(x) == 1000001 else x
def runs(m): e = np.flatnonzero(np.diff(np.r_[0, m, 0])); return e[::2], e[1::2]
K = [k for k in range(56) if k != 46]; S, N = np.zeros((9801, 3)), np.zeros(9801); C = None; total = 0; far = np.zeros(4, int); byhold = {}
for turn in (0, 1):
    for k in K:
        x = video(k); p, h = place(k * 1000000 - (1668 if k > 47 else 0) + np.arange(len(x))); lit = x.max(1) > 8
        if turn == 0:
            N += np.bincount(p[lit], minlength=9801)
            for c in range(3): S[:, c] += np.bincount(p[lit], x[lit, c], 9801)
            continue
        d = np.abs(x - C[p]).max(1); d[~lit] = 0; a, b = runs(d > 8); total += len(x); far += [(d > t).sum() for t in (3, 8, 20, 50)]
        for q in np.unique(h): byhold[int(q)] = byhold.get(int(q), 0) + int((d[h == q] > 8).sum())
        print(f"MOTH {k}: {len(x)} frames, {int((~lit).sum())} black, mean miss {d[lit].mean():.2f}, over 8: {(d > 8).sum()}, over 20: {(d > 20).sum()}, largest {d.max():.0f}, longest run over 8: {int((b - a).max()) if len(a) else 0} frames", flush=True)
    C = S / N[:, None]
print("all:", total, "frames; over 3, 8, 20, 50 levels:", far.tolist(), "; over 8 by frames a colour:", byhold)
Q = C.reshape(99, 99, 3); print("corners", [Q[i, j].round(1).tolist() for i in (0, 98) for j in (0, 98)])
r, c = np.mgrid[0:99, 0:99].astype(float); M = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1); F = np.linalg.lstsq(M, C, rcond=None)[0]; E = C - M @ F; print("plain rule (start, a row, a column)", F.round(3).tolist(), "left over: sd", E.std(0).round(3).tolist(), "largest", np.abs(E).max(0).round(2).tolist())
