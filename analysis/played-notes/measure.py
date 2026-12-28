"""measure.py DECODED K N NAME ...: every sound DECODED/NAME.npz (a: samples x channels, fs), share K of N. NAME+ takes all names that begin so.
Channels less alike than 0.95 are measured apart, others as their mean. Sounds over 60 s are measured whole and in three equal parts; a part needs a chance of 0.0003. Sounds over 900 s are brought to 11,025 samples a second first."""
import sys, glob, os, numpy as np
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from notes import *
def channels(a, fs):
    if len(a) > 900 * fs and fs > 12000: a = np.stack([resample_poly(a[:, c].astype(np.float32), 11025, fs, window=('kaiser', 5.)) if fs == 48000 else resample_poly(a[:, c].astype(np.float32), 1, 4) for c in range(a.shape[1])], 1); fs = 11025
    a = a.astype(np.float32); on = np.flatnonzero(np.abs(a - np.median(a[::97], 0)).max(1) > 30); a = a[on[0]:on[-1] + 1]; st = on[0] / fs
    if a.shape[1] == 1: return [('', a[:, 0])], fs, st
    s = a.std(0); like = np.corrcoef(a[::3].T)[0, 1] if s.min() > 1 else 0
    if like >= .95: return [('', a.mean(1))], fs, st
    return [(n, a[:, c]) for c, n in enumerate((' left', ' right')) if s[c] > 1], fs, st
def run(name, a, fs):
    ch, fs, st = channels(a, fs)
    for c, x in ch:
        t = tones(x, fs)[:, :5]; d = len(x) / fs; s = judge(t); yield name + c, s, t, st
        if d > 60:
            for i in range(3):
                u = t[(t[:, 0] >= d * i / 3) & (t[:, 0] < d * (i + 1) / 3)]
                if len(u) < 10: continue
                s = judge(u); s['yes'] = bool(s['yes'] and s['p'] <= .0003); yield f'{name}{c} part {i + 1}', s, u, st
if __name__ == '__main__':
    D, K, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = []
    for n in sys.argv[4:]: L += [n] if n[-1] != '+' else sorted(os.path.basename(f)[:-4] for f in glob.glob(f'{D}/{n[:-1]}*.npz'))
    for n in L[K::N]:
        z = np.load(f'{D}/{n}.npz'); 
        for m, s, t, st in run(n, z['a'], int(z['fs'])): print(line(m, s), flush=True)
