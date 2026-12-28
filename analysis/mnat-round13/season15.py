"""Test 19 of CHECKS.txt: rows of 28 and 68 bytes in the noises of season 15. nice PY -B analysis/mnat-round13/season15.py > analysis/mnat-round13/season15.txt   (from the project folder)"""
import pickle, numpy as np; w = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")); LAG = np.arange(20, 81)
def runs(a):
    n = 1024; B = []
    for i in range(0, len(a) - 2 * n, n // 2):
        s = a[i:i + n + 80]; s = s - s.mean(); q = np.array([np.dot(s[:n], s[l:l + n]) / np.sqrt(np.dot(s[:n], s[:n]) * np.dot(s[l:l + n], s[l:l + n]) + 1e-12) for l in LAG]); B.append((int(LAG[q.argmax()]), q.max()))
    best, cur, at = 0, 0, 0; k28 = sum(b in (28, 56) and v > .15 for b, v in B)
    for i, (b, v) in enumerate(B):
        cur = cur + 1 if b in (68, 34) and v > .15 else 0
        if cur > best: best, at = cur, i - cur + 1
    return len(B), best, k28, (np.median([v for b, v in B[at:at + best]]) if best else 0), sorted(set(b for b, _ in B[at:at + best]))
for h, v in w.items():
    if not any(k in str(v.get("label")) for k in ("glitchy", "brief noise", "buzz", "smooth")) or int(v["ids"][0][0]) > 34700: continue
    a = np.asarray(v["a"], float); a = a[:, None] if a.ndim == 1 else a; lab = f"{v.get('label', '')} {str(v.get('ids', ''))[:60]}"
    r = [runs(a[:, c]) for c in range(a.shape[1])]; r = max(r, key=lambda z: z[1]); print(f"{lab[:75]:75s} blocks {r[0]:4d}; longest run with rows of 68 (34): {r[1]:3d} blocks, distances {r[4]}, likeness {r[3]:.2f}; blocks with rows of 28: {r[2]}")
