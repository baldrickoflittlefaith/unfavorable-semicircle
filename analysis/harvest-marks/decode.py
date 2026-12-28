"""python decode.py VIDEO OUT.npy : the middle Y, U, V of every frame of a 50 x 50 video, as stored, without conversion to RGB. Keeps every single frame of the first and last 750 as OUT-ends.npz."""
import subprocess, sys, numpy as np
from collections import deque
v, out = sys.argv[1:3]
p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", v, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
M = []; first = []; last = deque(maxlen=2); n = 0
while b := p.stdout.read(3750 * 2000):
    a = np.frombuffer(b, np.uint8).reshape(-1, 3750); M.append(np.stack([np.median(a[:, :2500], 1), np.median(a[:, 2500:3125], 1), np.median(a[:, 3125:], 1)], 1).astype(np.uint8))
    if n == 0: first = a[:750].copy()
    last.append(a.copy()); n += len(a)
assert p.wait() == 0
np.save(out, np.concatenate(M)); np.savez_compressed(out[:-4] + "-ends.npz", first=first, last=np.concatenate(last)[-750:]); print(n, "frames")
