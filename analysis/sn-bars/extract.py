"""Save the raw 50x50 picture of every reading (Y, and U V at 25x25) so later steps need no decoding.
BROTHER holds a reading for 30 frames: average of frames 8 to 27.  BELT holds 2: average of both.  RATE: every frame.
  python3 -I extract.py OUTDIR   (makes NAME.y.npy uint16 = Y*64, NAME.uv.npy)"""
import subprocess, sys, numpy as np
STEP = {"brother": 30, "belt": 2, "rate": 1}
from pathlib import Path
import re
def files(n):
    if n == "rate": return [Path("one-offs/stabilitory-newing/RATE.webm")]
    d = Path("stabilitory-newing-" + n.upper()); return sorted(d.iterdir(), key=lambda p: int(re.search(r"(?:BROTHER|BELT) (\d+)", p.name)[1]))
if __name__ == "__main__":
    for n in sys.argv[2:] or STEP:
        Y = []; s = STEP[n]
        for f in files(n):
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
            a = np.frombuffer(r, np.uint8).reshape(-1, 3750); k = len(a); print(f.name, k, k / s, flush=True)
            Y.append(a)
        a = np.concatenate(Y); m = -(-len(a) // s)
        lo, hi = (8, 28) if s == 30 else (0, s)
        out = np.zeros((m, 3750), np.uint16); del Y
        for i in range(m):
            b = a[i * s:i * s + s]; b = b[lo:hi] if len(b) > lo else b
            out[i] = (b.mean(0) * 64 + .5).astype(np.uint16)
        np.save(f"{sys.argv[1]}/{n}.y.npy", out[:, :2500].reshape(m, 50, 50)); np.save(f"{sys.argv[1]}/{n}.uv.npy", out[:, 2500:].reshape(m, 2, 25, 25)); print(n, m)
