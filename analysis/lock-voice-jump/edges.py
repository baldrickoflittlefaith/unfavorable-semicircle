"""edges.py LOCKVIDEO : the moments at which each side of LOCK changes at the start and the end of the voice.
Right: the last moment that repeats the sound one beat (0.24615 s) earlier, and the first that repeats itself one beat later. Left: the 20 ms step at which the loudness falls to, or rises from, the level of the pauses (halfway in dB between 25 to 25.8 s and 28 to 28.2 s)."""
import sys, subprocess, numpy as np
sr = 48000; a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "60", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2).astype(float)
p = 160/650*sr; x = np.arange(len(a)); R = a[:, 1]; n = 240; rms = lambda v: np.sqrt(np.mean(v**2))
def miss(t, s): i = np.arange(int(t*sr), int(t*sr)+n); return rms(R[i]-np.interp(i+s*p, x, R))/rms(R[40*sr:42*sr])
T = np.arange(25.3, 26.4, .005); m = np.array([miss(t, -1) for t in T]); print("right, start: miss against one beat earlier, per 5 ms:"); k = np.flatnonzero(m > .3); print("  first miss at", T[k[0]].round(3), "| share of misses after it", (m[k[0]:] > .3).mean().round(2), "| usual miss before it", np.median(m[:k[0]]).round(3))
T = np.arange(33.4, 34.4, .005); m = np.array([miss(t, 1) for t in T]); k = np.flatnonzero(m > .3); print("right, end: last miss at", T[k[-1]].round(3), "| usual miss after it", np.median(m[k[-1]+1:]).round(3))
for name, c in (("left", 0), ("right", 1)):
    print(name, "loudness per 20 ms, dB"); 
    for t0, t1 in ((25.80, 26.40), (33.50, 34.10)): print("  ", t0, [round(float(20*np.log10(rms(a[int(t*sr):int(t*sr)+960, c])+1e-9))) for t in np.arange(t0, t1, .02)])
g = a[int(28*sr):int(29*sr)]; print("in the pause 28 to 29 s: likeness of left and right", np.corrcoef(g.T)[0, 1].round(3)); f = np.fft.rfftfreq(len(g), 1/sr)
for c, w in ((0, "left"), (1, "right")):
    s = np.abs(np.fft.rfft(g[:, c]*np.hanning(len(g))))**2; h = np.abs(np.fft.rfft(a[40*sr:41*sr, c]*np.hanning(sr)))**2; B = [0, 100, 300, 700, 1500, 3000, 6000, 20000]; print(w, "share of power by band", B, "| pause", [round(float(s[(f >= u) & (f < v)].sum()/s.sum()), 3) for u, v in zip(B, B[1:])], "| at 40 s", [round(float(h[(f >= u) & (f < v)].sum()/h.sum()), 3) for u, v in zip(B, B[1:])])
