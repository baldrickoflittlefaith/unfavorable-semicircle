"""The colour of every frame of DUAL 0 to 9 as stored in the video: the commonest Y, U and V.  python3 -I dual_yuv.py PROJECT OUTFILE
Same method as analysis/forgery-test/yuv.py, which was used for GOLDEN."""
import subprocess, sys, glob, numpy as np
R, out = sys.argv[1:3]; res = []; F = 2500 + 625 * 2
med = lambda a: np.partition(a, a.shape[1] // 2, axis=1)[:, a.shape[1] // 2]
for i in range(10):
    f = glob.glob(f"{R}/archive-org/unfavorablesemicircle_201912/youtube2/*DUAL {i}-*.webm")[0]; k = 0
    p = subprocess.Popen(["nice", "ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while b := p.stdout.read(F * 2000):
        a = np.frombuffer(b, np.uint8).reshape(-1, F); res.append(np.stack([med(a[:, :2500]), med(a[:, 2500:3125]), med(a[:, 3125:])], 1)); k += len(a)
    print("DUAL", i, "frames", k, flush=True)
np.save(out, np.concatenate(res))
