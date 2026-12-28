"""Test 3d of CHECKS.txt: does the picture change when the layers of the sound part?   PY -B belt19d.py > belt19d.txt"""
from belt19 import *
W, H = 160, 90
def change(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-an", "-vf", f"scale={W}:{H}:flags=area,format=gray", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL); o = []; last = None
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        x = np.frombuffer(b, "u1").astype("i2"); o.append(0. if last is None else np.abs(x - last).mean()); last = x
    return np.array(o)
for i, T in ((14, (62, 126)), (15, (218, 251))):
    f = folder + "/⊕BELT %d.mp4" % i; d = change(f); a, b = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split("/")); r = a / b; n = int(r); hi = np.array([d[k:k + n].max() for k in range(1, len(d) - n)]); me = np.array([d[k:k + n].mean() for k in range(1, len(d) - n)])
    print("+BELT %d: %d frames, %.3f a second; bars change until %.1f s" % (i, len(d), r, np.flatnonzero(d > .05).max() / r))
    for t in T: k = int((t - .5) * r) - 1; print("   at %d s (1 s around): largest step %.2f, share of all moments as large %.0f%%; mean step %.2f, share as large %.0f%%" % (t, hi[k], 100 * (hi >= hi[k]).mean(), me[k], 100 * (me >= me[k]).mean()))
