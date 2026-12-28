"""right_jump.py LOCKVIDEO : does the right side of LOCK jump where the voice speaks (0:26 to 0:34), as the left side does by 0.149 s?
Said beforehand. The right side repeats one short piece (about 0.246 s) with a steady beat; a new piece takes its place only at a beat. The beat is measured on 36 to 180 s and on 1.5 to 25 s apart. A jump of 0.149 s would move the beat before the voice by 0.149 s
(0.60 of a beat) against the beat after it. No jump: both agree within 0.01 s. Measure: the place of the beat, from the phase of the repeating piece itself where the same piece is heard on both sides of the voice, else from the moments at which pieces change.
Control: the same comparison across moments without a voice (cuts at 60, 90, 120, 150 s)."""
import sys, subprocess, numpy as np
sr = 8000; a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "200", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2)[:, 1].astype(float)
c = lambda x, y: float(np.corrcoef(x, y)[0, 1])
seg = a[60*sr:80*sr]; L = np.arange(1800, 2150); r = [c(seg[:-l], seg[l:]) for l in L]; P0 = int(L[np.argmax(r)]); print("one repeat:", P0, "samples =", P0/sr, "s, likeness", round(max(r), 4))
R = []
for k in (40, 200): # refine on long distances
    l0 = round((R[-1] if R else P0)*k); ls = np.arange(l0-60, l0+61); s = a[45*sr:45*sr+40*sr+0]; q = [c(a[40*sr:60*sr], a[40*sr+l:60*sr+l]) if 60*sr+l < len(a) else -1 for l in ls]; R.append(ls[int(np.argmax(q))]/k); print(f"over {k} repeats: {R[-1]:.3f} samples, likeness {max(q):.3f}")
P = R[0]
def beat(t0, t1):
    """likeness of each moment with one repeat later, averaged over 25 ms; low where pieces change"""
    i = np.arange(int(t0*sr), int(t1*sr)-P0-200, 40); return i/sr, np.array([c(a[j:j+200], a[j+round(P):j+round(P)+200]) for j in i])
for t0, t1 in ((1.5, 25.5), (26, 34.5), (35, 60), (60, 100), (100, 180)):
    t, v = beat(t0, t1); low = v < .8; print(f"{t0} to {t1} s: likeness with the next repeat, middle {np.median(v):.3f}, share under 0.8 {low.mean():.3f}, places", np.round(t[low][np.r_[True, np.diff(t[low]) > .3]], 2).tolist()[:14] if low.any() else [])
def lag(t0, t1, T):  # shift that best lays a stretch before a cut on one after it, beyond a whole number of repeats
    x = a[int(t0*sr):int((t0+T)*sr)]; n = round((t1-t0)*sr/P); base = int(t0*sr)+n*P; d = np.arange(-round(P/2), round(P/2)+1); q = [c(x, a[round(base+k):round(base+k)+len(x)]) for k in d]; i = int(np.argmax(q)); return d[i]/sr, max(q)
print("across the voice:", [(b, e, *np.round(lag(b, e, 2), 4).tolist()) for b, e in ((5, 36), (12, 36), (20, 36), (23, 36), (23, 45), (20, 40))])
print("control, no voice:", [(b, e, *np.round(lag(b, e, 2), 4).tolist()) for b, e in ((40, 60), (55, 85), (70, 100), (90, 120), (120, 150), (140, 170))])
