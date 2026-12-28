"""shape.py PSD_DIR cliffs.tsv OUT.tsv: how flat each soundtrack's spectrum is below its sharpest drop (or below 14 kHz), in the loudest half of its
windows. flat = geometric over arithmetic mean of power on an even frequency scale: 1 is white, like random-looking bytes; speech and music are under 0.1."""
import sys, pathlib, numpy as np
D = pathlib.Path(sys.argv[1]); R = [l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")][1:]
out = open(sys.argv[3], "w"); print("id\tside\tname\tdrop_dB\tat_Hz\tcut_used\tflat\ttilt_dB", file=out)
for i, side, name, drop, at, *_ in R:
    z = np.load(D / (i + ".npz")); c = "LR".index(side); P = z["psd"].astype("f8")[:, c]; S = z["stat"][:, c, 1]; sr = int(z["sr"])
    if drop == "silent": print(i, side, name, "silent", "", "", "", "", sep="\t", file=out); continue
    f = np.geomspace(5, sr / 2 * .999, 1201); f = np.sqrt(f[1:] * f[:-1]); loud = S >= np.median(S)
    p = (10 ** (P[loud] / 10)).mean(0); cut = .93 * float(at) if float(drop) >= 20 else 14000
    lin = np.linspace(max(30, cut * .02), cut, 2000); q = np.interp(lin, f, p) + 1e-30
    n = len(q) // 8; tilt = 10 * np.log10(q[-n:].mean() / q[:n].mean())
    print(i, side, name, drop, at, "%.0f" % cut, "%.3f" % (np.exp(np.log(q).mean()) / q.mean()), "%.0f" % tilt, sep="\t", file=out)
