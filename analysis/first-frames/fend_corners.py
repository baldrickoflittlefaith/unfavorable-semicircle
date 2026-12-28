"""K and L of CHECKS.txt.   nice PYTHON -B analysis/first-frames/fend_corners.py > analysis/first-frames/fend_corners.txt     (project folder)"""
import glob, re, subprocess, numpy as np
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; P = {int(re.search(r"FEND (\d+)-", p)[1]): p for p in glob.glob(A + "*FEND *.webm")}
def read(p, n=32, at=None):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"] + (["-ss", str(at)] if at else []) + ["-i", p, "-an", "-fps_mode", "passthrough", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(r, np.uint8).reshape(-1, 2500, 3).astype(float); o = []
    for x in f: m = np.median(x, 0); g = np.abs(x - m).max(1) < 6; o.append(x[g].mean(0))
    return np.array(o)
B = {k: read(P[k]) for k in P}; E = {k: read(P[k], 400, 1660)[-14:] for k in P}; L = lambda a, b: float(np.linalg.norm(a - b))
def judge(x, prev, s):                                   # s: frame of corner a of the square; frames s-2, s-1, s are read
    b, c = x[s + 1], x[s + 2]; sq = [q for q in range(5, 29, 3) if q != s and q + 2 < len(x)]; ab = np.median([x[q + 1] - x[q] for q in sq], 0); bc = np.median([x[q + 2] - x[q + 1] for q in sq], 0); a = b - ab; size = min(L(ab, 0 * ab), L(bc, 0 * bc), L(ab + bc, 0 * ab))
    f = x[s - 2:s + 1]; R = {"SLIM's: c a b": (c, a, b), "held: a a a": (a, a, a), "before: b' c' a": (prev[0], prev[1], a), "late: b c a": (b, c, a)}
    return size, {n: np.mean([L(u, v) for u, v in zip(f, r)]) for n, r in R.items()}
def table(rows, title):
    print(title); rows = [(k, s, r) for k, s, r in rows if s >= 1.5]; n = list(rows[0][2]) if rows else []; 
    for k, s, r in rows[:20]: print(f"   {k}: smallest side {s:.1f} | " + " | ".join(f"{a} {v:.2f}" for a, v in r.items()))
    print(f"   {len(rows)} count; lowest: " + ", ".join(f"{a} in {sum(min(r, key=r.get) == a for *_, r in rows)}" for a in n) + "; mean " + ", ".join(f"{a} {np.mean([r[a] for *_, r in rows]):.2f}" for a in n))
print("K. first 8 frames of each file (dots left out)"); [print(f"   FEND {k}: {B[k][:8].round(1).tolist()}") for k in range(20)]
table([(f"FEND {k}", *judge(B[k], E[k - 1][-2:] if k else np.full((2, 3), 999.), 2)) for k in range(20)], "K. frames 0, 1, 2 of the files")
table([(f"FEND {k} square {q}", *judge(B[k], B[k][3 * q:3 * q + 2], 3 * q + 2)) for k in range(20) for q in range(1, 8)], "Control: the same frames of squares 1 to 7")
print("pairs of frames, middle distance over the 20 files (0-4 and 2-3 are equal in SLIM's reading):", {f"{i}-{j}": round(float(np.median([L(B[k][i], B[k][j]) for k in B])), 2) for i in range(5) for j in range(i + 1, 5)})
print("   the same frames three later:", {f"{i}-{j}": round(float(np.median([L(B[k][i + 3], B[k][j + 3]) for k in B])), 2) for i in range(5) for j in range(i + 1, 5)})
print("L. joins: steps from frame to frame, last 6 frames of video k (frames 49,996 to 50,001), the join to frame 2 of the next, and on")
for k in range(19):
    z = np.concatenate([E[k][-6:], B[k + 1][2:8]]); d = [round(L(z[i], z[i + 1]), 1) for i in range(11)]; w = (50000 * (k + 1)) % 3; print(f"   {k}-{k + 1}: entries of the cut square before the join: {w} | {d[:5]} [{d[5]}] {d[6:]}")
