"""gen_wave.py : GEN's leads read as words of four letters and a space. If the sound is only a wave that repeats, its own period (peak of the likeness of 1.5 s of sound with itself, 10 to 25 ms) is 5 letter steps at every lead and the rate follows the wave; a text keeps one rate."""
import numpy as np, subprocess, pathlib
f = pathlib.Path(__file__).resolve().parents[2]/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐GEN.mp4"
for side, t, R in (("R", 1913.0, 346.72), ("L", 1697.1, 390.26), ("S", 338.0, 351.71), ("L", 528.8, 358.65), ("R", 2159.0, 378.28), ("L", 1693.1, 310.47)):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", "0.6", "-i", str(f), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)
    x = {"L": a[:, 0], "R": a[:, 1], "S": a[:, 0]-a[:, 1]}[side]; x = x-x.mean(); n = len(x)
    c = [np.corrcoef(x[:-k], x[k:])[0, 1] for k in range(240, 1500, 2)]; lo = 240
    five = 5/R*48000; pk = [(round(c[i], 2), lo+2*i) for i in range(1, len(c)-1) if c[i] > c[i-1] and c[i] > c[i+1]]; near = min(pk, key=lambda p: abs(p[1]-five)); best = max(pk)
    print(side, t, "rate %.1f" % R, "5 letter steps %.2f ms" % (5000/R), "| nearest peak %.2f ms, likeness %.2f" % (near[1]/48, near[0]), "| highest %.2f ms, %.2f" % (best[1]/48, best[0]))
