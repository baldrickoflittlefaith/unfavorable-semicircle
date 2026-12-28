"""Parts A, C, D, E, F. Reads the decoded rows of decode.py. python3 -B analysis/locus-gaps/runs.py FOLDER_OF_NPZ > analysis/locus-gaps/results/runs.txt"""
import numpy as np, sys, glob, os
D = sys.argv[1]; rng = np.random.default_rng(7)
def load(n): z = np.load(f"{D}/{n}.npz"); return z["t"], z["key"], z["size"], z["yuv"]
def rgb(s):   # BT.601, limited range, from the frame's mean Y, Cb, Cr
    y, b, r = 1.164 * (s[:, 0] - 16), s[:, 3] - 128, s[:, 6] - 128; return np.clip(np.stack([y + 1.596 * r, y - .392 * b - .813 * r, y + 2.017 * b], 1), 0, 255)
def runs(b): e = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0])); return e[::2], e[1::2]   # first, one past last
hms = lambda t: "%d:%02d:%06.3f" % (t // 3600, t // 60 % 60, t % 60)
exact = lambda s: ((s[:, [1, 2]] == 16).all(1) & (s[:, [4, 5, 7, 8]] == 128).all(1))
W = {}; R = {}
print("A, C. BLACK RUNS OF 60 FRAMES OR MORE, both versions")
for v in range(16):
    for ver in ("webm", "rar"):
        t, key, size, s = load(f"LOCUS-{v}.{ver}"); c = rgb(s); b = c.max(1) < 60; x, y = runs(b); long = [(i, j) for i, j in zip(x, y) if j - i >= 60]
        if ver == "webm": W[v] = (t, c, b, s, key)
        nm = "VP8  " if ver == "webm" else "H.264"; d = np.diff(t)
        one = b.copy(); [one.__setitem__(slice(i, j), False) for i, j in long]
        print(f"LOCUS {v} {nm}: {len(t)} frames, keyframes {int(key.sum())}, steps in time {d.min():.3f} to {d.max():.3f} s, single black frames {int(one.sum())}, of which every sample 16,128,128: {exact(s)[one].mean():.4f}; long runs {len(long)}")
        for i, j in long:
            q = s[i:j]; k = np.flatnonzero(key); R.setdefault(v, {})[ver] = (i, j, t[i], t[j])
            print(f"    RUN frames {i} to {j-1} ({j-i} frames), {hms(t[i])} to {hms(t[j-1])}, next frame {hms(t[j])}; length to next frame {t[j]-t[i]:.3f} s; steps in time inside {np.diff(t[i-1:j+1]).min():.3f} to {np.diff(t[i-1:j+1]).max():.3f}")
            print(f"      Y {q[:,1].min():.0f}-{q[:,2].max():.0f}, Cb {q[:,4].min():.0f}-{q[:,5].max():.0f}, Cr {q[:,7].min():.0f}-{q[:,8].max():.0f}; frames with every sample 16,128,128: {exact(q).mean():.4f}, not so: {(i+np.flatnonzero(~exact(q)))[:8].tolist()}; coded bytes a frame, median {np.median(size[i:j]):.0f} (elsewhere {np.median(size[~b]):.0f})")
            print(f"      colour before {c[i-3:i].round().astype(int).tolist()} after {c[j:j+3].round().astype(int).tolist()}; place in the group of six: first black {(i-1)%6}, first colour {(j-1)%6}; nearest keyframe to start {k[np.abs(k-i).argmin()]-i:+d}, to end {k[np.abs(k-j).argmin()]-j:+d}; keyframes inside {int(key[i:j].sum())}")
print("\nC. SAME RUN IN BOTH VERSIONS? difference of start and end, in frames of 1/30 s (H.264 minus VP8)")
for v in R:
    if len(R[v]) == 2: a, b = R[v]["webm"], R[v]["rar"]; print(f"  LOCUS {v}: start {30*(b[2]-a[2]):+.2f}, end {30*(b[3]-a[3]):+.2f}")
    else: print("  LOCUS", v, "ONLY IN", list(R[v]))
H = 131025
def held(v):
    c = W[v][1].copy(); c[W[v][2]] = np.nan; c = np.concatenate([c[1:], np.full((6 * H - len(c) + 1, 3), np.nan)])[:6 * H].reshape(-1, 6, 3); n = (~np.isnan(c[..., 0])).sum(1); return np.where(n[:, None] > 0, np.nan_to_num(c).sum(1) / np.maximum(n, 1)[:, None], np.nan)
C = {v: held(v) for v in range(16)}; ok = lambda x: ~np.isnan(x[:, 0])
print("\nD. AFTER THE RUN. The map from the other copies is fitted only on colours BEFORE the run (up to 100 held colours short of it). Miss = mean distance per direction in levels, of 300 held colours")
def test(v, i, j, label):
    a, z = (i - 1) // 6, -(-(j - 1) // 6); refs = []
    for o in range(v % 2, 16, 2):
        if o == v or (o in R and not (R[o]["webm"][1] // 6 + 400 < a - 400 or R[o]["webm"][0] // 6 - 6000 > z + 400)): continue
        m = np.arange(a - 100); g = ok(C[o][m]) & ok(C[v][m]); X = np.c_[C[o][m][g], np.ones(g.sum())]; M = np.linalg.lstsq(X, C[v][m][g], rcond=None)[0]; refs.append(np.c_[C[o], np.ones(H)] @ M)
    ref = np.nanmean(refs, 0); f = lambda at, sh: np.nanmean(np.abs(C[v][at] - ref[at + sh]))
    after, before = np.arange(z + 1, z + 301), np.arange(a - 300, a); n = z - a; sh = np.arange(-5000, 5001); q = np.array([f(after, s) for s in sh]); u = np.argsort(q)
    print(f"  LOCUS {v}{label}: {len(refs)} other copies; before the run {f(before, 0):.2f}; after, time ran on {q[5000]:.2f}, resumes where it stopped (shift -{n}) {f(after, -n):.2f}; best of 10,001 shifts {sh[u[0]]} ({q[u[0]]:.2f}), next {sh[u[1]]} ({q[u[1]]:.2f})")
    d = np.abs(np.diff(W[v][1], axis=0)).sum(1); d[W[v][2][1:] | W[v][2][:-1]] = np.nan
    for nm, lo, hi in (("before", i - 6000, i), ("after", j, j + 6000)): p = np.arange(lo, hi - 1); print(f"      change of colour by place in six, 6,000 frames {nm}: {[round(float(np.nanmean(d[p[p % 6 == k]])), 2) for k in range(6)]}; black among them {W[v][2][lo:hi].mean():.4f}")
for v in sorted(R): test(v, *R[v]["webm"][:2], "")
print("  Controls: LOCUS 0, 2, 6 have no run; the same frames are treated as if they had been black")
for v, w in ((0, 4), (2, 8), (6, 10)): test(v, *R[w]["webm"][:2], f" at the frames of LOCUS {w}'s run")
print("\n   last coloured frame, a video:", [int(np.flatnonzero(~W[v][2])[-1]) for v in range(16)])
print("\nE. PLACES"); st = {v: R[v]["webm"] for v in sorted(R)}; N = 786151; P = 262050
for v, (i, j, *_ ) in st.items(): print(f"  LOCUS {v}: start frame {i} ({i/N:.3f} of the video), {j-i} frames; held colour {(i-1)//6 + H*(v%2)} of the piece ({((i-1)//6 + H*(v%2))/P:.3f}); start mod 30, 1800: {i%30}, {i%1800}")
def gap(x): x = np.sort(x); return np.diff(x).min()
a = np.array([st[v][0] for v in st]); b = np.array([(st[v][0] - 1) + 6 * H * (v % 2) for v in st]); s1 = np.sort(rng.integers(0, N, (100000, 6)), 1); s2 = np.sort(rng.integers(0, 6 * P, (100000, 6)), 1)
print(f"  closest two starts: {gap(a)} frames in the video, {gap(b)} frames in the piece (mark 300). Chance of 300 or less among six at random: {(np.diff(s1).min(1) <= 300).mean():.4f} and {(np.diff(s2).min(1) <= 300).mean():.4f}; chance of a pair as close as seen: {(np.diff(s1).min(1) <= gap(a)).mean():.3f}, {(np.diff(s2).min(1) <= gap(b)).mean():.3f}")
print("  All six starts lie between %.3f and %.3f of the video; chance that six at random span no more: %.4f (noticed after looking)" % (a.min() / N, a.max() / N, (np.ptp(s1, 1) <= np.ptp(a)).mean()))
print("\nF. OTHER VIDEOS: runs over 200 frames under 60 and under 30")
for f in sorted(glob.glob(D + "/*.npz")):
    n = os.path.basename(f)[:-4]
    if n.startswith("LOCUS"): continue
    t, key, size, s = load(n); c = rgb(s); out = []
    for lim in (60, 30): x, y = runs(c.max(1) < lim); L = y - x; out.append(f"under {lim}: {int((c.max(1) < lim).sum())} frames, longest run {int(L.max()) if len(L) else 0}, runs over 200 {[(int(i), int(j - i), 'edge' if i == 0 or j == len(t) else 'inside') for i, j in zip(x, y) if j - i > 200][:12]}")
    print(f"  {n}: {len(t)} frames | " + " | ".join(out))
