"""second_piece.py : test B of CHECKS.txt. Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/v2/second_piece.py   (numpy, ffmpeg). Only likenesses and places are printed, no text."""
import glob, pickle, subprocess, numpy as np
R, FS = 1829.725, 44100
f = glob.glob("one-offs/second-channel/*HULL*.webm")[0]
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c0", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def ticks(a, b):
    """values of the wave at a clock of R, its phase chosen where the wave bends least between ticks (largest spread of the values)"""
    n = int((b-a)*R); best = None
    for p in np.arange(0, 1, .05): t = (a+(np.arange(n)+p)/R)*FS; v = np.interp(t, np.arange(len(x)), x); best = max(best or (0,), (v.std(), p, a+p/R), key=lambda q: q[0])
    t = (best[2]+np.arange(n)/R)*FS; return np.interp(t, np.arange(len(x)), x), best[2]
def slide(s, t):
    n = 1 << int(np.ceil(np.log2(len(s)+len(t)))); t = t-t.mean(); L = len(t); c = np.fft.irfft(np.fft.rfft(s, n)*np.fft.rfft(t, n).conj(), n)[:len(s)-L+1]; a = np.r_[0, np.cumsum(s)]; q = np.r_[0, np.cumsum(s*s)]; return c/np.sqrt(np.maximum((q[L:]-q[:-L])-(a[L:]-a[:-L])**2/L, 1e-6)*(t@t))
D = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb"))
def noise(k): a = [v for m, v in D.items() if m.startswith(k)][0]["a"].astype(float)[1600:]; return a.reshape(-1) if k == "8f9439bb" else a[:, 0]
N = {"150399": "fa8ce465", "809259": "8f9439bb", "176309": "d66ea459", "990284": "d23dbbbe", "719594": "ff765913"}
def show(name, h, s, start):
    r = slide(s, h); i = int(r.argmax()); far = np.r_[r[:max(0, i-200)], r[i+201:]].max(); q = len(h)//4; k = [int(slide(s, h[j*q:(j+1)*q]).argmax())-j*q for j in range(4)]
    print("%-30s best %.3f at %6d, next %.3f (%.1f times) | quarters, each by itself: %s | most at one distance: %d of 4" % (name, r[i], i, far, r[i]/far, k, max(sum(abs(a-b) <= 2 for b in k) for a in k))); return i
P = {}
for piece, (a, b, g) in {"second piece": (15.95, 20.30, 2.85), "first piece, boxes": (.85, 12.10, 1.)}.items():
    v, t0 = ticks(a, b); by = (v*128)/g+128 if g == 1 else (v+1)*128/g+128*(1-1/g); h = (by > 90).astype(float); print("%s: %d values from %.4f s, high %.0f%%" % (piece, len(h), t0, 100*h.mean())); P[piece] = (h, t0)
    for c, k in N.items():
        s = noise(k)
        if c == "150399": s = np.maximum(s, -.17)
        i = show(c, h, s, t0)
        if c == "150399": P[piece] += (i,); show(c+" backwards", h[::-1], s, t0)
(_, t2, i2), (_, t1, i1) = P["second piece"], P["first piece, boxes"]
z = lambda t, t0, i: i+(t-t0)*R
print("place in the sound of 150399 (its first 448 bytes are missing) | first piece: 0:00.12 at %.0f, 0:12.14 at %.0f, 0:15.9 at %.0f | second piece: 0:12.14 at %.0f, 0:15.9 at %.0f, 0:20.33 at %.0f | length of the sound %d" % (z(.1243, t1, i1), z(12.14, t1, i1), z(15.9, t1, i1), z(12.14, t2, i2), z(15.9, t2, i2), z(20.33, t2, i2), len(noise("fa8ce465"))))
