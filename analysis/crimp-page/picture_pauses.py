"""Does the picture of CRIMP, too, go on after a pause where it stopped?   python3 picture_pauses.py CRIMP.webm   (ffmpeg, numpy)
In each stretch the picture repeats every 42 frames. The movement (mean change from frame to frame) is averaged over the turns of 42,
counted (a) from the start of the video, pauses included, and (b) with the pauses taken out. Two neighbouring stretches are compared at all 42
shifts. If the picture goes on where it stopped, shift 0 is the best in (b); if its clock runs on, shift 0 is the best in (a)."""
import subprocess, sys, numpy as np
v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, "u1").reshape(-1, 50, 50).astype(float)
S = [(21, 425), (697, 996), (1268, 1385), (1500, 1673), (1781, 2001), (2265, 2527)]; cut = [0, 271, 542, 656, 763, 1026]
print("brightest frame in each pause, 0 to 255:", [round(float(v[b + 3: c - 3].mean((1, 2)).max()), 2) for (a, b), (c, e) in zip(S, S[1:])], "; in each stretch:", [round(float(v[a:b].mean((1, 2)).max()), 1) for a, b in S])
def turn(a, b, off):
    d = np.log(np.abs(np.diff(v[a:b], axis=0)).mean((1, 2)) + .003); k = (np.arange(a, b - 1) - off) % 42
    m = np.array([np.median(d[k == i]) for i in range(42)]); return (m - m.mean()) / (m.std() + 1e-9)
for name, off in (("a. pauses counted", [0] * 6), ("b. pauses taken out", cut)):
    T = [turn(a, b, o) for (a, b), o in zip(S, off)]
    for i in range(5):
        c = [float(np.mean(T[i] * np.roll(T[i + 1], s))) for s in range(42)]; o = np.argsort(c)[::-1]
        print(f"{name}: stretch {i+1} and {i+2}: likeness at shift 0 {c[0]:.2f}; best {c[o[0]]:.2f} at shift {o[0]}, next {c[o[1]]:.2f} at {o[1]}")
