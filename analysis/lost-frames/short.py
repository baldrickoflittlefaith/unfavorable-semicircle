"""L7: is the short BRILL 49999 the last frame of the long one? And do NIL's saved clips have the colours of the lost BRILL numbers?
PYTHON -B analysis/lost-frames/short.py > analysis/lost-frames/short.txt   (after harvest.py clips)"""
from lib import *
import gzip
f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]; v = np.concatenate(list(pieces(f))); num = np.array([int(38 * k / 30 + .35) for k in range(len(v))]); P = pattern(v)
for t in (2, 4):
    s = np.concatenate(list(pieces("one-offs/second-channel/BRILL 49999-T52oX_Onz2A.webm", t, 1))); l = P @ pattern(s)[0]; o = np.argsort(-l)[:3]
    print(f"short BRILL 49999 at {t} s: likeness with the long video's last frame, number {num[-1]}, {l[-1]:.3f}; best three {[(int(num[i]), round(float(l[i]), 3)) for i in o]}; rank of the last frame {int((l > l[-1]).sum()) + 1} of {len(l)}; dots of the short {reduce(s)[1:]}, of the last frame {reduce(v[-1:])[1:]}")
z = np.load(WORK + "NIL.npz"); C = {}
for r in gzip.open("analysis/lost-frames/lost-frames.tsv.gz", "rt"):
    if r[0] in "0123456789": a = r.split("\t"); C[int(a[0])] = (a[2], np.array(a[3:6], int))
c = rgb(z["c"])
for lo, hi in ((29274, 40220),):
    for sh in (0, 20):
        for src in ("BRILL 49999", "BRINE, colour only"):
            d = [np.abs(c[i] - C[n + sh][1]).max() for i, n in enumerate(z["where"].tolist()) if lo <= n <= hi and n + sh in C and C[n + sh][0] == src]
            if d: print(f"NIL {lo} to {hi} against {src}, moved by {sh}: {len(d)} clips, within 12 levels {np.mean(np.array(d) <= 12):.3f}")
print("NIL clips held above 29273:", int((z["where"] > 29273).sum()))
