"""Test 3 of CHECKS.txt: the high layer of +BELT at the joins and inside the files.   PY -B belt19.py [SECOND_COPY_FOLDER] > belt19.txt"""
import glob, os, resource, subprocess, sys, numpy as np
from scipy.signal import butter, sosfiltfilt
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); P = os.path.dirname(os.path.abspath(__file__)) + "/../../"; R = 44100
def dec(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2)
LOW, HIGH = (butter(6, b, "bandpass", fs=R, output="sos") for b in ([100, 3000], [5000, 15000]))
def slide(q, x):
    n = len(x) + len(q); c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(q, n)), n)[:len(x) - len(q) + 1]; s = np.cumsum(np.r_[0, x * x]); e = s[len(q):] - s[:-len(q)]; return c / np.sqrt((e + 1e-3 * e.max() + 1e-12) * (q @ q) + 1e-20)
def best(q, x, away=.005):
    c = slide(q, x); k = int(c.argmax()); d = c.copy(); d[max(0, k - int(away * R)):k + int(away * R)] = -1; return k, float(c[k]), float(d.max())
folder = sys.argv[1] if len(sys.argv) > 1 else P + "stabilitory-newing-BELT"; LOOP = 4.5453
if __name__ == "__main__":
    A = {}
    for i in (4, 14, 15, 9, 2):
        f = [g for g in glob.glob(folder + "/*BELT *.mp4") if g.endswith("BELT %d.mp4" % i)]
        if not f: print("no file for", i); continue
        w = dec(f[0]).astype(float); A[i] = [[sosfiltfilt(s, w[:, c]).astype("f4") for s in (LOW, HIGH)] for c in (0, 1)]; print("+BELT", i, "length %.4f s;" % (len(w) / R), "level of low and high layer, left %.1f %.1f, right %.1f %.1f dB" % tuple(10 * np.log10((A[i][c][l].astype(float) ** 2).mean() + 1e-12) for c in (0, 1) for l in (0, 1)), flush=True)
    print("\nJOINS: B's first seconds (0.3 to 3.3) in A's last 40 s. overlap = what lies between that place and A's end, in s, and less whole loops, in ms; likeness (second best over 5 ms away)")
    for a, b in ((4, 14), (14, 15), (15, 9), (15, 2)):
        if a in A and b in A:
            for c in (0, 1):
                o = []
                for l in (0, 1): q = A[b][c][l][int(.3 * R):int(3.3 * R)].astype(float); x = A[a][c][l][-40 * R:].astype(float); k, v, s = best(q, x); o.append(((40 * R - k) / R + .3, v, s))
                print("  %d to %d, %s | " % (a, b, "left " if c == 0 else "right") + " | ".join("%s %.4f s, %.1f ms, likeness %.2f (%.2f)" % (n, t, t % LOOP * 1000, v, s) for n, (t, v, s) in zip(("low", "high"), o)) + " | high less low %+.4f s" % (o[1][0] - o[0][0]))
    print("\nINSIDE THE FILES: each second against one loop earlier (within 0.7 s): offset from the loop in ms, low and high, likeness; one line for each run of equal offsets (1 ms)")
    for i in A:
        for c in (0, 1):
            for l, n in ((0, "low "), (1, "high")):
                y = A[i][c][l].astype(float); T = []; 
                for t in np.arange(LOOP + 1, len(y) / R - 1.1, .5):
                    q = y[int(t * R):int((t + 1) * R)]; a0 = int((t - LOOP - .7) * R)
                    if a0 < 0 or (q ** 2).mean() < 1e-9: continue
                    k, v, s = best(q, y[a0:int((t - LOOP + 1.7) * R)]); T.append((t, (k / R - .7) * 1000, v, s))
                T = np.array(T); g = (T[:, 2] >= .5) & (T[:, 2] - T[:, 3] >= .1); u = T[g]; runs = np.split(u, np.flatnonzero((np.abs(np.diff(u[:, 1])) > 1) | (np.diff(u[:, 0]) > 5)) + 1) if len(u) else []
                print("  +BELT %d %s %s: %d of %d moments trusted | " % (i, "left " if c == 0 else "right", n, g.sum(), len(T)) + "; ".join("%.0f-%.0f s %+.1f (%.2f)" % (r[0, 0], r[-1, 0], np.median(r[:, 1]), np.median(r[:, 2])) for r in runs if len(r) >= 3)[:900], flush=True)
