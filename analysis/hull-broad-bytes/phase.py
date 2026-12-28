"""phase.py DIR : decodes both sounds once (-> DIR/hull.npy, broad.npy, int16) and follows the phase of the clock. Run: PYTHON -B phase.py DIR"""
import sys, os, subprocess, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resting-low")); from lib import path, FS
D = sys.argv[1]
for n in ("HULL", "BROAD"):
    f = "%s/%s.npy" % (D, n.lower())
    if not os.path.exists(f):
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path(n), "-map", "0:a:0", "-af", "volume=0.5,pan=mono|c0=c0", "-f", "s16le", "-"], capture_output=True, check=True).stdout; np.save(f, np.frombuffer(b, "<i2"))
def clock(x, R, off=0):
    d = np.diff(x)**2; d = np.minimum(d, np.percentile(d, 99)); w = np.hanning(len(d)); t = (np.arange(len(d))+off+.5)/FS; d = d-d.mean(); z = [(d*w*np.exp(-2j*np.pi*((R+q)*t % 1))).sum() for q in (0, *(s*k*8/(len(d)/FS) for k in range(1, 7) for s in (1, -1)))]; return np.angle(z[0])/2/np.pi, abs(z[0])/np.median(np.abs(z[1:]))
for n, R, L in (("HULL", 1829.76, 1), ("BROAD", 4419.2, 30)):
    x = np.load("%s/%s.npy" % (D, n.lower()), mmap_mode="r"); print(n, len(x)/FS, "s; phase (strength) in pieces of %d s at %.2f" % (L, R)); o = []
    for a in range(0, len(x)-L*FS, L*FS):
        y = x[a:a+L*FS].astype("f8")/16384
        if y.std() < 1e-3: continue
        o.append((a//FS, *clock(y, R, a)))
    print(" ".join("%d:%.2f(%.0f)" % q for q in o)); o = np.array(o); g = o[:, 2] > 5; t = o[g, 0]; best = max((abs(np.exp(2j*np.pi*(o[g, 1]-d*t)).mean()), d) for d in np.linspace(-.02, .02, 8001)); print("best rate %.5f, agreement %.2f, %d pieces" % (R+best[1], best[0], g.sum()))
