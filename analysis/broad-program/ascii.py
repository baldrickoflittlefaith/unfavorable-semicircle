"""ascii.py BROAD.npy OUT.npy : stretches of BROAD that look like plain letters: 40 values in a row between 28 and 128 with a mean of 75 to 118. Prints times and lengths only."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; FS = 44100; N = int(len(x)/FS*R)-10; out = []
for ph in (0, .5):
    s = (np.arange(5, N)+ph)/R*FS; h = np.floor(s).astype(np.int64); q = (s-h).astype("f4"); y = np.empty(len(h), "f4")
    for i in range(0, len(h), 1000000): j = slice(i, i+1000000); y[j] = (np.asarray(x[h[j]], "f4")*(1-q[j])+np.asarray(x[h[j]+1], "f4")*q[j])/128+128
    ok = np.r_[False, (y > 24) & (y < 130), False].astype(int); d = np.diff(ok); a = np.where(d == 1)[0]; b = np.where(d == -1)[0]
    for i, j in zip(a, b):
        if j-i >= 40 and 75 < y[i:j].mean() < 118 and y[i:j].std() > 8: out.append((i+5+ph, j-i, y[i:j].mean(), y[i:j].std()))
out.sort(); m = []
for r in out:
    if m and r[0] < m[-1][0]+m[-1][1]: m[-1] = max(m[-1], r, key=lambda q: q[1])
    else: m.append(r)
np.save(sys.argv[2], np.array(m)); print(len(m), "stretches,", int(sum(r[1] for r in m)), "values of", N); t = np.array([r[0]/R for r in m]); h, _ = np.histogram(t, np.arange(0, 3240, 40)); print("per 40 s:", h.tolist()); print("longest:", [(round(r[0]/R, 2), int(r[1]), round(float(r[2])), round(float(r[3]))) for r in sorted(m, key=lambda r: -r[1])[:40]])
