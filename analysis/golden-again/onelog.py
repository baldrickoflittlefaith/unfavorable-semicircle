"""onelog.py OUT : the header of a whole file (ElfFile) and its fields; does the number run on when the source changes from one record to the next? Format fields only."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; from head import find; from collections import Counter
OUT = sys.argv[1]; u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8"); M = "Microsoft-Windows-"; EF = np.frombuffer(b"ElfFile\0", "u1").astype("f8"); rng = np.random.default_rng(1); step = {}; own = []; C = []
ctl = [rng.permutation(EF[:7]) for _ in range(300)]; best = [99]*300
for f in sorted(glob.glob(OUT+"/fit_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.); W = np.lib.stride_tricks.sliding_window_view(v, 8); d = np.sqrt(((W-EF)**2).mean(1)); best = [min(b, np.sqrt(((W[:, :7]-c)**2).mean(1)).min()) for b, c in zip(best, ctl)]
    for k in np.flatnonzero(d < 5):
        if d[k] == d[max(0, k-9):k+10].min():
            q = np.round(v[k+8:k+44], 1); e = [x for x in np.flatnonzero(np.sqrt(((W[k:k+4200]-np.frombuffer(b"ElfChnk\0", "u1"))**2).mean(1)) < 5)]; print("ElfFile: run %s at %d rms %.1f | first block %s last block %s next number %s | head size %s (128) minor %s major %s (1, 3) space %s (4096 = 0 16) blocks %s | ElfChnk at + %s" % (f[-9:-4], k, d[k], q[0:2], q[8:10], q[16:18], q[24:26], q[28:30], q[30:32], q[32:34], q[34:36], e))
    L = []
    for k, _ in find(v):
        if k+420 > len(v): continue
        s = None
        for n, o in (("AppReadiness/Operational", 259), ("SettingSync/Debug", 273)):
            t = u(M+n)
            if np.sqrt(((v[k+o:k+o+len(t)]-t)**2).mean()) < 3: s = n[:3]
        L.append((k, s, v[k+8], v[k+162]))
        if s == "Set": own.append(v[k+162]-v[k+8])
    for a, b in zip(L, L[1:]):
        if b[0]-a[0] < 4000 and a[1] and b[1]: step.setdefault(a[1]+">"+b[1], []).append(b[2]-a[2])
print("300 other orders of the letters: best %.1f, median of the bests %.1f" % (min(b for b, c in zip(best, ctl) if (c != EF[:7]).any()), np.median(best)))
for k, d in step.items(): d = np.array(d); print("%s: %d neighbours, number rises by 1 within 2.5: %.2f; median step %.2f" % (k, len(d), (abs(d-1) < 2.5).mean(), np.median(d)))
own = np.array(own); print("SettingSync: own number less the head's: median %.2f, within 3: %.2f of %d" % (np.median(own), (abs(own) < 3).mean(), len(own)))
# where one source follows the other in one unbroken run; and which sources stand in which run with which numbers (count of runs with both)
both = 0
for f in sorted(glob.glob(OUT+"/fit_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.); W = np.lib.stride_tricks.sliding_window_view(v, 8); dc = np.sqrt(((W-np.frombuffer(b"ElfChnk\0", "u1"))**2).mean(1)); L = []
    for k, _ in find(v):
        if k+420 > len(v): continue
        for n, o in (("AppReadiness/Operational", 259), ("SettingSync/Debug", 273)):
            t = u(M+n)
            if np.sqrt(((v[k+o:k+o+len(t)]-t)**2).mean()) < 3: L.append((k, n[:3], round(v[k+8]), round(v[k+9]))); break
    both += len({q[1] for q in L}) == 2
    for a, b in zip(L, L[1:]):
        if a[1] != b[1]: e = np.flatnonzero(dc[a[0]:b[0]] < 5); print("run %s: %s number %d,%d at %d, then %s number %d,%d at %d; distance %d; block starts between them at + %s; share of zeros between them %.2f" % (f[-9:-4], *a[1:2], a[2], a[3], a[0], b[1], b[2], b[3], b[0], b[0]-a[0], e, (v[a[0]:b[0]] < 1.5).mean()))
print("runs with both sources:", both)
