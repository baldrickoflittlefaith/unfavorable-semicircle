"""PER: is the 16 x 16 picture filled one 4 x 4 square at a time, in reading order, one every three frames (mnat)?
Settled in advance: for each square, the frame of its largest change after the jump to white; in reading order these frames should rise by 3 from square to square.  Rival: a soft front that moves down; then the four squares of a row change together.
The first run took all 46 frames of a loop and found only the jump back to white (frame 45) in every square; the last three steps are left out since then.
  python3 -I per_squares.py FILE"""
import sys, subprocess, numpy as np
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", "scale=16:16:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 16, 16, 3).astype(float); print(a.shape)
q = a.reshape(-1, 4, 4, 4, 4, 3).mean((2, 4)).reshape(-1, 16, 3); loops = [q[s:s + 46] for s in range(48, 416, 46)]; m = np.mean(loops, 0); d = np.abs(np.diff(m, axis=0)).max(2)[:43]; t = d.argmax(0) + 1
print("frame of the largest change, square by square:\n", t.reshape(4, 4), "\nsize of it\n", d.max(0).round(0).reshape(4, 4)); x = np.arange(16); ok = d.max(0) > 20
p = np.polyfit(x[ok], t[ok], 1); print("frames a square %.2f, spread %.1f frames; squares used %d" % (p[0], np.std(t[ok] - np.polyval(p, x[ok])), ok.sum())); r = np.random.default_rng(0); e = [np.std((lambda v: t[ok] - np.polyval(np.polyfit(v, t[ok], 1), v))(r.permutation(16)[ok])) for _ in range(10000)]; print("random orders as good:", sum(z <= np.std(t[ok] - np.polyval(p, x[ok])) for z in e), "of 10,000")
