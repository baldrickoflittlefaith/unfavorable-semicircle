"""rate.py : does the sound beneath on the left have a clock? A file played as sound at 1,500 bytes a second leaves a line at exactly 1,500 Hz (LOCK's own left side has it). Added after look.txt showed a peak near 1,500 Hz in the pauses.
Strength of every pitch from 1,300 to 1,700 Hz against its neighbours, in the size of the steps and in the plain sound, for the four long pauses together; the same lengths of LOCK's own sound as control."""
from common import *; import json
P = json.load(open(W+"place.json")); L = dec(LOCK, 2, 0, 62); Q = [(p, q) for c, p, q in P["pauses"] if q-p > 40000]
def line(parts, lo, hi):
    f = np.arange(lo, hi, .1); z = np.zeros(len(f))
    for v in parts:
        t = np.arange(len(v)); w = v*np.hanning(len(v)); b = w*np.exp(-2j*np.pi*(lo+hi)/2*t/SR); n = 240; b = b[:len(b)//n*n].reshape(-1, n).mean(1); tt = np.arange(len(b))*n/SR; z += np.abs(np.exp(-2j*np.pi*np.outer(f-(lo+hi)/2, tt))@b)**2
    return f, z
for nm, sh in (("pauses", 0), ("own, 14 s before", -14*SR), ("own, 10 s after", 10*SR)):
    for s in (0, 1):
        for kind in ("sound", "steps"):
            parts = [L[p+sh:q+sh, s] for p, q in Q]
            if kind == "steps": parts = [np.abs(np.diff(bp(v, 100, 4000))) for v in parts]; parts = [v-v.mean() for v in parts]
            for lo, hi in ((1430, 1570), (680, 820), (330, 420)):
                f, z = line(parts, lo, hi); k = np.argsort(-z)[:1]; print(f"{nm:18}{'LR'[s]} {kind:6}{lo}-{hi} Hz: strongest {f[k[0]]:.1f} Hz, {10*np.log10(z[k[0]]/np.median(z)):.1f} dB over the middle")
