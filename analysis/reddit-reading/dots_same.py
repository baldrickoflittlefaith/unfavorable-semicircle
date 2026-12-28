"""T1b: are the dots in BRILL 49999 and N* BRILL those of the single BRILL videos? nice PYTHON -B analysis/reddit-reading/dots_same.py > analysis/reddit-reading/dots_same.txt"""
import glob, os, subprocess, numpy as np
def frames(f, n=None, ss=None, size=50):
    c = ["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", str(ss)] if ss else []) + ["-i", f] + (["-frames:v", str(n)] if n else []) + ["-f", "rawvideo", "-pix_fmt", "gray", "-"]
    return np.frombuffer(subprocess.run(c, stdin=subprocess.DEVNULL, capture_output=True).stdout, np.uint8).reshape(-1, size, size).astype(np.float32)
D = "archive-org/first-channel-clips/brill/"
F = {f[:-16].replace("♐", "").replace("BRILL", "").strip(): D + f for f in os.listdir(D) if f.endswith(".mp4")}
def dots(v): d = v - np.median(v); d = np.clip(d, -60, 60).ravel(); d = d - d.mean(); return d / (np.linalg.norm(d) + 1e-6)
C = {}
def clip(n):
    if n not in C: C[n] = dots(frames(F[str(n)], 30)[-1]) if str(n) in F else None
    return C[n]
def test(name, numbers, frame):
    R = []
    for n in numbers:
        a = frame(n); r = []
        for s in (0, 1, 2, 3, 10, 1000):
            b = clip(n + s); r.append(np.nan if b is None else float(a @ b))
        if r[0] == r[0]: R.append(r)
    R = np.array(R); print(name, len(R), "numbers; middle likeness at 0, 1, 2, 3, 10, 1000 numbers away:", np.round(np.nanmedian(R, 0), 3).tolist(), "; own number best in", int((R[:, 0] >= np.nanmax(R[:, 1:], 1)).sum()), "; own 0.3 or more in", int((R[:, 0] >= .3).sum()))
v = frames(glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0])
P = {int(38 * k / 30 + .35): k for k in range(len(v))}
num = [min(range(n, n + 3), key=lambda q: q not in P) for n in np.linspace(21002, 28200, 400).astype(int)]
test("BRILL 49999", num, lambda n: dots(v[P[n]]))
N = glob.glob("one-offs/second-channel/*N_ BRILL*.webm")[0]
test("N* BRILL", np.linspace(5, 3990, 200).astype(int).tolist(), lambda n: dots(frames(N, 1, 5 * n + 2.5)[0]))
