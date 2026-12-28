"""Does the noise in 318834 hold the layer that the season 15 JPEGs hold: 6,144 bytes in 128 rows of 48? Likeness of each stretch of 3,072 values with itself, 20 to 400 values later.
425f50ca and a77b5c54 are known JPEGs. 8f9439bb is an Unreal file: rows of 48 turn up there too, so they are not proof.
Run from the project folder: nice python3 -I analysis/season-15-page/rows48.py > analysis/season-15-page/rows48.txt"""
import subprocess, pickle, glob, numpy as np
N = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")); p = glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
C = {k: next(v for m, v in N.items() if m.startswith(k))["a"][1600:].astype(float).reshape(-1) for k in ("425f50ca", "a77b5c54", "8f9439bb")}
C = {"318834": np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)[1600:], **C}; W = 3072
for k, x in C.items():
    x = x[:np.flatnonzero(np.abs(x) > .02)[-1]]; R = []
    for s in range(0, len(x) - W, 512):
        v = np.sign(x[s:s + W] - np.median(x[s:s + W])); v -= v.mean(); c = np.fft.irfft(np.abs(np.fft.rfft(v, 2 * W)) ** 2)[:401]; c = c / c[0] * W / (W - np.arange(401)); i = 20 + int(c[20:].argmax()); R.append((round(float(c[i]), 2), i, s))
    hit = [r[2] for r in R if r[1] in (48, 96, 144) and r[0] > .15]; o = sorted(r[0] for r in R if r[2] not in hit)
    print(k, "| strongest (likeness, row length, place):", sorted(R, reverse=True)[:3], "| stretches with rows of 48:", len(hit), "from", min(hit), "to", max(hit) + W, "| highest elsewhere", o[-1])
