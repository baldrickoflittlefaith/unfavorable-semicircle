"""The colour of every frame exactly as stored in the video: the commonest Y, U and V of the frame.  python3 -I yuv.py OUTDIR"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import subprocess, sys, glob, numpy as np
R = PROJECT + "/"; out = sys.argv[1]
J = {"lock": "one-offs/first-channel/*LOCK-P5*", "relock": "one-offs/second-channel/RELOCK*", "b49999": "one-offs/second-channel/*BRILL 49999-D9*", "golden": "one-offs/second-channel/*GOLDEN*", "clean": "series/**/*CLEAN [0-7]*"}
def med(a):   # median of each row, by partition
    return np.partition(a, a.shape[1] // 2, axis=1)[:, a.shape[1] // 2]
for n, g in J.items():
    if len(sys.argv) > 2 and n not in sys.argv[2:]: continue
    fs = sorted(glob.glob(R + g, recursive=True)) or sorted(glob.glob(R + "**/" + g.split("/")[-1], recursive=True)); fs = [f for f in fs if f.endswith(("webm", "mkv", "mp4"))]; res = []
    for f in fs:
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
        c = ((w + 1) // 2) * ((h + 1) // 2); F = w * h + 2 * c; p = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); k = 0
        while b := p.stdout.read(F * 2000):
            a = np.frombuffer(b, np.uint8).reshape(-1, F); res.append(np.stack([med(a[:, :w * h]), med(a[:, w * h:w * h + c]), med(a[:, w * h + c:])], 1)); k += len(a)
        print(n, f.split("/")[-1], w, h, k, flush=True)
    np.save(f"{out}/{n}.npy", np.concatenate(res))
