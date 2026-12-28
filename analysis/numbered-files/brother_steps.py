"""What happens every 5.578 s in BROTHER 3 and 9? PY brother_steps.py > brother_steps.txt: loudness in steps of 25 ms, folded at 5.5784 s and, for comparison, at 40 other lengths; and the size of the step in every single block."""
import os, subprocess, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; J = {r[0]: r[5] for r in (l.rstrip("\n").split("\t") for l in open(P + "analysis/hidden-pieces/sounds.tsv"))}
def levels(x, h=1102): n = len(x) // h; return 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6)
def fold(v, L): b = np.minimum((np.arange(len(v)) * 1102 / 44100 % L / L * 100).astype(int), 99); return np.array([v[b == i].mean() for i in range(100)])
for n in (0, 1, 2, 3, 5, 6, 9, 10, 13):
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", P + J[f"series/brother-{n}"], "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout; x = np.frombuffer(p, "<f4").reshape(-1, 2)
    for c in (0, 1):
        v = levels(x[:, c]); v = v - np.convolve(np.pad(v, 200, mode="edge"), np.ones(401) / 401, "valid"); f = fold(v, 5.5784); s = f.std(); o = np.array([fold(v, L).std() for L in np.linspace(4.5, 6.7, 41) if abs(L - 5.5784) > .02])
        d = np.roll(f, -1) - np.roll(f, 1); k = int(np.abs(d).argmax()); t = np.arange((k + .5) / 100 * 5.5784, len(v) * .02499 - .3, 5.5784); w = np.array([v[int(q / .02499) + 2:int(q / .02499) + 7].mean() - v[int(q / .02499) - 6:int(q / .02499) - 1].mean() for q in t if q > .3])
        print(f"BROTHER {n} {'LR'[c]}: spread of the folded loudness {s:.2f} dB; at {len(o)} other lengths highest {o.max():.2f}, middle {np.median(o):.2f}; lowest {f.min():.1f} dB at {f.argmin() / 100 * 5.5784:.2f} s, highest {f.max():.1f} dB at {f.argmax() / 100 * 5.5784:.2f} s; step at {(k + .5) / 100 * 5.5784:.2f} s: {np.median(w):.1f} dB, same direction in {max((w > 0).sum(), (w < 0).sum())} of {len(w)}", flush=True)
