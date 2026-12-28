"""Follow-up: a true clock shows at every multiple of 20 up to its rate, and much less beside it. Our Vorbis copy of QUOT against SLIM 0, left.   PYTHON -B slim.py QUOT_VIDEO EMPTYFOLDER OURS.ogg SLIM.webm"""
import sys; sys.dont_write_bytecode = True
F = sys.argv[3:]; sys.argv = sys.argv[:3]
import subprocess, numpy as np
from quot_text import q
for f, st in ((F[0], 0), (F[1], None)):
    if st is None: st = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)/2
    r = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-t", "10", "-i", f, "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); x = r[::2] if "SLIM" in f else r
    print("SLIM 0 left" if "SLIM" in f else "OURS, QUOT as Vorbis"); R = np.array([20, 40, 50, 100, 200, 400, 500, 600]); a = q.clock_search(x, R, 48); b = np.array([q.clock_search(x, k*np.array([.983, .991, 1.009, 1.017]), 48).max() for k in R])
    print("  ", "  ".join(f"{k}: {u:.2f} beside {w:.2f}" for k, u, w in zip(R, a, b)))
