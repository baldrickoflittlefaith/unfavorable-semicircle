"""Does the word in CRIMP's right channel go on where it stopped, or does its clock run through the pauses?
python3 pauses.py CRIMP.webm    Needs ffmpeg and numpy.
Each stretch of sound: a line 'edge k = start + k x 60 ms' is fitted to the rising edges. The moment at which the sound itself
begins and ends (the wave leaves, or returns to, digital silence at 0, byte 128) is then given a place in the cycle of 200 pulses.
Clock runs on: place at the next start = place at the stop + length of the pause / 60 ms. Goes on where it stopped: the same place."""
import subprocess, sys, numpy as np
R = 44100; run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], *a, "-"], capture_output=True, check=True).stdout
w = np.frombuffer(run("-af", "pan=mono|c0=c1", "-ar", str(R), "-f", "f32le"), "<f4") * 128. + 128
v = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "gray"), "u1").reshape(-1, 50, 50).astype(float); d = np.abs(np.diff(v, axis=0)).mean((1, 2))
low = np.convolve(w < 20, np.ones(441), "same") > 0; z = np.r_[False, (np.abs(w - 128) > 30), False]   # away from silence
on = np.flatnonzero(z[1:-1]); g = np.flatnonzero(np.diff(on) > R); a = np.r_[on[0], on[g + 1]]; b = np.r_[on[g], on[-1]]
up = np.flatnonzero((w[:-1] <= 45) & (w[1:] > 45)) + 1; up = up[[np.median(w[i + 100: i + 700]) < 100 and np.median(w[i + 100: i + 700]) > 60 for i in up]]
stop = None; print("place = pulses since the start of an L, 0 to 200 (L 0, I 50, S 100, T 150)")
for n, (i, j) in enumerate(zip(a, b)):
    e = up[(up > i - 5) & (up < j)]; k = np.round((e - e[0]) / 2646); s, c = np.polyfit(k, e, 1)
    h = np.array([np.median(w[q + 330: q + 550]) for q in e]); q = np.arange(200); word = np.repeat([75.8, 72.9, 82.66, 83.84], 50)
    m = [np.abs(h - word[(k.astype(int) + o) % 200]).mean() for o in q]; o = int(np.argmin(m)); p = lambda x: (x - c) / s + o
    f = np.flatnonzero(d[max(0, int(i / R * 30) - 15): int(j / R * 30) + 15] > .5) + max(0, int(i / R * 30) - 15) + 1
    print(f"stretch {n+1}: sound {i/R:.4f} to {j/R:.4f} s (frames {i/R*30:.2f} to {j/R*30:.2f}); picture changes at frames {f[:2].tolist()} ... {f[-2:].tolist()}; pulse every {s:.3f} samples; first full pulse is number {o}, misfit {min(m):.2f}, next best {np.partition(m, 1)[1]:.2f}")
    print(f"   place at start {p(i) % 200:.3f}, at stop {p(j) % 200:.3f}", end="")
    if stop: gap = (i - stop[1]) / 2646; print(f" | pause {gap*.06:.4f} s = {gap:.2f} pulses; goes on: expected {stop[0] % 200:.3f}; clock runs on: expected {(stop[0] + gap) % 200:.3f}", end="")
    print(); stop = (p(j), j)
