"""Checks of the edge test, and of two videos read afresh from their files.   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/second_check.py > analysis/brother-layers/second_check.txt"""
import glob, subprocess, sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture, prepare
I = picture(); A = prepare(I.mean(2)); c = lambda a, b: float(np.corrcoef(a, b)[0, 1]); m = np.arange(12); y = np.arange(512)
def edge(a, sg, rows=slice(None)):
    a = a if sg > 0 else a[:, ::-1]; u = a[(y[:, None] - m) % 512, m].mean(1); v = a[(y[:, None] + m) % 512, 511 - m].mean(1); return [round(c(u[rows], np.roll(v, -s)[rows]), 3) for s in range(-1, 4)]
print("1. The edge test, likeness at row steps -1 0 1 2 3")
for sg, n, L in ((1, '"/"', 0), (-1, '"\\"', 2)):
    print(f"   {n} (a layer foretells step {L}, a tiled square picture step 1): whole {edge(A, sg)} | rows 0-255 (videos 0-15) {edge(A, sg, slice(0, 256))} | rows 256-511 {edge(A, sg, slice(256, 512))}"); print("     red, green, blue:", [edge(prepare(I[..., j]), sg) for j in range(3)])
    print("     the same at cuts inside the picture, where a line simply goes on (step 1):", {k: edge(np.roll(A, -k, 1), sg)[2] for k in range(64, 512, 64)})
print("2. Two videos read from the files themselves, repeats removed here by a separate rule (each source frame n is read at saved frame ceil((n - phase) x 30/23))")
for v in (5, 20):
    f = [x for x in glob.glob("**/*BROTHER %d-*.webm" % v, recursive=True) if "\u2650" in x or "\u264a" in x or "stabilitory" not in x][0]
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    p = subprocess.Popen(["nice", "ffmpeg", "-v", "error", "-threads", "1", "-i", f, "-an", "-fps_mode", "passthrough", "-vf", "scale=8:8:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE); a = np.frombuffer(p.communicate()[0], np.uint8).reshape(-1, 64).astype(float).mean(1)
    best = None
    for ph in np.arange(0, 1, 1 / 46):
        k = np.ceil((np.arange(9000) - ph) * 30 / 23).astype(int); k = k[(k >= 0) & (k < len(a))]; s = np.setdiff1d(np.arange(1, len(a)), k); e = np.abs(a[s] - a[s - 1]).mean()
        if best is None or e < best[0]: best = (e, ph, a[k])
    e, ph, q = best; q = np.minimum(q, np.quantile(q, .97)); q = q - np.convolve(q, np.ones(41) / 41, "same"); print(f"   BROTHER {v}: {w} x {h}, {len(a)} frames, {len(q)} colours; mean change at a supposed repeat {e:.2f}, elsewhere {np.abs(np.diff(best[2])).mean():.1f}")
    for K in (2, 4, 8, 12): print(f"     {K} rows apart, likeness at -K+2 .. -K-2 pixels:", [round(c(q[:-(512 * K - K + d)], q[512 * K - K + d:]), 3) for d in (2, 1, 0, -1, -2)])
