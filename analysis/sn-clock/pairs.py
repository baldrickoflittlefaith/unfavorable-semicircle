"""pairs.py : first look, exploratory, no marks set. The sounds whose values resemble the one two places later (lead_check.txt): what are the two kinds of value, the even and the odd places?
Two-byte numbers of a smooth signal give one smooth kind (the upper byte) and one rough kind (the lower). Reads the values at the bends as lead_check.py does."""
import csv, subprocess, glob, numpy as np, sys
from PIL import Image
sr = 44100; W = [("0","R",262.15,.60,12720.9),("14","R",134.92,.24,12550.1),("0","L",242.53,.59,13104.5),("20","L",256.16,.60,13105.0),("20","L",281.25,.60,13000.7),("12","R",28.77,.60,13595.0),("16","L",343.19,.16,12646.5),("14","L",213.74,.49,13290.3)]
S = []
for k, s, t0, n, p in W:
    f = glob.glob(f"stabilitory-newing-BELT/*BELT {k}.mp4")[0]; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(n), "-i", f, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)[400:-400, "LR".find(s)].astype(float)
    b = np.abs(np.diff(x, 2)); ph = -np.angle((b*np.exp(-2j*np.pi*p*(np.arange(len(b))+1)/sr)).sum())/2/np.pi; t = np.arange(0, int(len(x)*p/sr)-2)+ph % 1; v = np.interp(t/p*sr, np.arange(len(x)), x)
    v = v/np.abs(x).max(); e, o = v[::2], v[1::2]; m = min(len(e), len(o)); e, o = e[:m], o[:m]; r = lambda a, d=1: np.corrcoef(a[:-d], a[d:])[0, 1]
    print(f"BELT {k}{s} {t0} s: {len(v)} values | even places: mean {e.mean():+.2f} spread {e.std():.2f}, like the next even {r(e):+.2f}, second {r(e,2):+.2f} | odd: mean {o.mean():+.2f} spread {o.std():.2f}, {r(o):+.2f}, {r(o,2):+.2f} | even with odd {np.corrcoef(e, o)[0,1]:+.2f}")
    S.append((e, o))
if len(sys.argv) > 1:
    H = []
    for e, o in S[:6]:
        for a in (e, o):
            a = a[:1200]; im = np.full((90, 1200), 12, "u1"); y = np.clip((44-a*42), 0, 89).astype(int); im[y, np.arange(len(a))] = 255; H.append(im)
        H.append(np.full((14, 1200), 60, "u1"))
    Image.fromarray(np.vstack(H)).save(sys.argv[1])
