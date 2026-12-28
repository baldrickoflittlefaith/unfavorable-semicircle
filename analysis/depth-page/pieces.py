"""pieces.py: three measurements for the page on DEPTH. Run from the project folder: nice PYTHON -B analysis/depth-page/pieces.py > analysis/depth-page/pieces.txt      needs numpy, scipy, ffmpeg
1. All 100 pieces (0.1 to 2.15 s of each, 40 to 1,700 Hz, hum included) slid along the 21 s of 574016: likeness, 1 = identical. Control: every piece played backwards.
2. The step: how far each of the nine pieces agrees with 574016 (difference under a quarter of the sound, in steps of 1 ms, smoothed over 11 ms, first and last run of 30 ms), so where each cut begins and ends.
3. As 1, in the stretches of BRINE 8, 2 and 7, before and after the hiss is removed (right less a constant times left; the constant is fitted on hiss alone, from 20 to 40 s)."""
import sys, numpy as np; sys.path[:0] = ["analysis/depth-bytes"]
from lib import *; from ruler import place
U, V = 40, 1700; C = {k: cut(k) for k in range(1, 101)}; t = load(T5, 0, 21.2).mean(0)
def best(y, rev=False): return sorted(((lambda p: (p[1], k, p[0]))(place(C[k][::-1] if rev else C[k], y, U, V)) for k in C), reverse=True)
r = best(t); n = sorted(r[:9], key=lambda z: z[2]); print("1. 574016:", [(k, round(l, 3)) for l, k, _ in n], f"| next best {r[9][0]:.2f} (piece {r[9][1]}) | backwards, best {best(t, True)[0][0]:.2f}")
E = []; h = 44
for l, k, p in n:
    s = load(P/f"analysis/depth/sounds/{k:03d}.flac", ch=1)[0]; o = int(round(p))-int(.1*R); a = max(0, -o); m = min(len(s), len(t)-o); x, y = s[a:m], t[o+a:o+m]; g = (x@y)/(x@x); q = len(x)//h; w = np.ones(11)/11
    f = lambda v: np.convolve((v[:q*h]**2).reshape(q, h).mean(1), w, "same"); ok = f(g*x-y) < .0625*f(y); run = np.convolve(ok, np.ones(30), 'valid') == 30; i = int(run.argmax()); j = len(run)-1-int(run[::-1].argmax())+29
    E.append((k, (o+a+i*h)/R, (o+a+(j+1)*h)/R))
print("2. piece, first and last moment in 574016 (s):", [(k, round(a, 3), round(b, 3)) for k, a, b in E]); a, b = np.array([e[1] for e in E]), np.array([e[2] for e in E])
print("   start to start:", np.round(np.diff(a), 3).tolist(), f"middle {np.median(np.diff(a)):.3f} | end to end:", np.round(np.diff(b), 3).tolist(), f"middle {np.median(np.diff(b)):.3f} | lost between:", np.round(a[1:]-b[:-1], 3).tolist())
for v, a, s in ((8, 98.5, 7.2), (2, 104.5, 5.8), (7, 83.8, 5.8)):
    b = load(video(v), a, s); q = load(video(v), 20, 20); g = (q[0]@q[1])/(q[0]@q[0]); r = best(b[1]-g*b[0]); w = best(b[1]); m = sorted([z for z in r if z[0] > .8], key=lambda z: z[2])
    print(f"3. BRINE {v}, {a} to {a+s:.1f} s, right less {g:.4f} x left:", [(k, round(l, 3)) for l, k, p in m], f"| next best {[z for z in r if z[0] <= .8][0][0]:.2f} | backwards {best(b[1]-g*b[0], True)[0][0]:.2f} | with the hiss, best {w[0][0]:.2f}")
