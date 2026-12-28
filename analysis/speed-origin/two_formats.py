"""two_formats.py: do the WebM and the MP4 of one video hold the same source picture in every frame? MARK 2 of CHECKS.txt.
Run from the project folder: nice PYTHON -B analysis/speed-origin/two_formats.py > analysis/speed-origin/two_formats.txt   (needs numpy, ffmpeg)
Each frame is made small (25 x 25, brightness) and laid beside frame i + s of the other copy. A frame counts as told apart when its distance to one shift is clearly smaller than to the shifts beside it."""
import glob, subprocess, sys
import numpy as np
A = "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/"; D = "archive-org/unfavorablesemicircle_201912/youtube2/"
def load(p, limit=None):
    o = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", *(["-frames:v", str(limit)] if limit else []), "-vf", "scale=25:25:flags=area,format=yuv444p", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, 3, 625).astype(np.int16)
def times(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "frame=best_effort_timestamp_time", "-of", "csv=p=0", p], capture_output=True, text=True).stdout
    return np.array([float(x.strip(",")) for x in o.split()])
def compare(name, a, b):
    X, Y = load(a), load(b); tx, ty = np.rint(times(a) * 30).astype(int), np.rint(times(b) * 30).astype(int)
    print(f"{name}\tframes {len(X)} and {len(Y)}\tplaces left empty in time {tx[-1] + 1 - tx[0] - len(tx)} and {ty[-1] + 1 - ty[0] - len(ty)}\tfirst times {tx[0]} {ty[0]}\tlast {tx[-1]} {ty[-1]}", flush=True)
    n = max(tx[-1], ty[-1]) + 1; ix = np.full(n + 10, -1); ix[tx] = np.arange(len(tx)); iy = np.full(n + 10, -1); iy[ty] = np.arange(len(ty))
    S = range(-5, 6); E = np.full((len(S), n), np.nan)
    for q, s in enumerate(S):
        i = np.arange(max(0, -s), min(n, n - s)); ok = (ix[i] >= 0) & (iy[i + s] >= 0); i = i[ok]
        for c in range(0, len(i), 20000): j = i[c:c + 20000]; E[q, j] = np.abs(X[ix[j]] - Y[iy[j + s]]).mean((1, 2))
    med = np.nanmedian(E, 1); q0 = int(np.argmin(med)); print("   median distance at shift -5..5:", " ".join(f"{m:.2f}" for m in med), "| best shift", S[q0])
    side = [q for q in (q0 - 1, q0 + 1) if 0 <= q < len(S)]; full = np.isfinite(E[[q0] + side]).all(0)
    told = full & (np.nanmin(np.where(np.isfinite(E[side]), E[side], 1e9), 0) > 2 * E[q0] + 1); other = full & (np.nanmin(np.where(np.isfinite(E), E, 1e9), 0) * 2 + 1 < E[q0])
    print(f"   frames compared {int(full.sum())}, same picture and unlike its neighbours {int(told.sum())}, fits another shift better {int(other.sum())} {np.flatnonzero(other)[:20].tolist()}, same share {told.sum() / max(1, told.sum() + other.sum()):.5f}")
    for lab, T in (("a", tx), ("b", ty)):
        h = np.setdiff1d(np.arange(T[0], T[-1] + 1), T)
        if len(h): print(f"   empty places in {lab}: {len(h)}, by remainder of 2 {np.bincount(h % 2, minlength=2).tolist()}, first {h[:12].tolist()}")
if __name__ == "__main__":
    for k in range(16): compare(f"BRINE {k}", glob.glob(f"brine/BRINE {k}-*.webm")[0], f"{A}♐BRINE {k}.mp4")
    for k in (5, 9): compare(f"DUAL {k}", glob.glob(f"{D}♐DUAL {k}-*.webm")[0], glob.glob(f"{D}♐DUAL {k}-*.mp4")[0])
    B = "one-offs/second-channel/♐BRING-XmpxptOVfi4"; compare("BRING", B + ".webm", B + ".mp4")
