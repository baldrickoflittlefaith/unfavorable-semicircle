"""learn.py SOUNDS FILE OUT: finds BRINE 0's known stretch in FILE, learns there the filter from sound to bytes, tests it on a part not used."""
import sys, numpy as np; sys.path.insert(0, "."); from lay import *
D, f, out = sys.argv[1:4]; v = np.load(D+"/0.npy")[:900000]; b = np.fromfile(f, np.uint8); F = File(b, 4096); L = {}
for a in range(356000, 759000, 40000): r = F.find(flat(v[a:a+4096])); L[a] = r[1]-a; print(a, "%.3f" % r[0], r[1]-a, "%.3f" % r[2])
o = max(set(L.values()), key=list(L.values()).count); tr = slice(360000, 460000); w = learn(v[tr], b[tr.start+o:tr.stop+o].astype(float)); 
for a in range(560000, 750000, 30000): u = undo(v[a:a+30000], w); t = b[a+o:a+o+30000].astype(float); e = (u-t)[100:-100]; print("test", a, "error rms %.1f, middle %.1f, spread of bytes %.1f, likeness %.4f, exact %.3f" % (e.std(), np.median(abs(e)), t.std(), np.corrcoef(u, t)[0, 1], np.mean(abs(e) < .5)))
np.save(out, w)
