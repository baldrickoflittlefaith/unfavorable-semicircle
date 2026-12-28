"""The lead's own check of CULLET's and STEM's sizes. One colour per frame of the saved video (30 a second); take out one frame in six where repeats fall; then compare each brightness with the one W pixels later, W from 200 to 1,400.
nice python3 -B analysis/true-sizes-page/lead_check.py OUTFOLDER"""
import sys, glob, subprocess, numpy as np
from PIL import Image
for name, g in (("CULLET", "one-offs/ot-channel/*CULLET*"), ("STEM", "one-offs/second-channel/*STEM*")):
    f = glob.glob(g)[0]; P = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-i", f, "-map", "0:v:0", "-vf", "scale=1:1:flags=area,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 3).astype(float)
    d = np.abs(np.diff(P, axis=0)).max(1); n = len(d) // 6 * 6; print(name, len(P), "frames; share of steps with a change over 3 levels, by place in six:", ((d[:n] > 3).reshape(-1, 6).mean(0)).round(3).tolist())
    k = int((d[:n] > 3).reshape(-1, 6).mean(0).argmin()); Q = P[np.r_[True, np.arange(len(d)) % 6 != k]]; print("  pixels once the repeats are out:", len(Q))
    for lab, X in (("as saved", P), ("without repeats", Q)):
        y = X @ (.299, .587, .114); y = y - y.mean(); m = 2 ** int(np.ceil(np.log2(2 * len(y)))); r = np.fft.irfft(np.abs(np.fft.rfft(y, m)) ** 2, m)[:1401]; r = r / r[0]; e = {w: r[w] - (r[w - 4] + r[w + 4]) / 2 for w in range(200, 1397)}; b = sorted(e, key=e.get, reverse=True)[:5]; print("  %s: widths that stand out most from their neighbours 4 away" % lab, [(w, round(float(r[w]), 3), "+%.3f" % e[w]) for w in b])
    if name == "CULLET": w = 960; Image.fromarray(Q[:len(Q) // w * w].reshape(-1, w, 3).astype(np.uint8)).save(sys.argv[1] + "/cullet-960.png")
