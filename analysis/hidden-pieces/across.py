"""across.py NAME SIDE PIECE : what happens at a dip that returns every PIECE samples? (1) the profile of loudness over the piece in 40 parts; (2) likeness of the wave one piece on, by place in the piece (a machine or loop repeats itself, pieces of a longer sound do not); (3) likeness of the loudness picture (30 bands) just before and after the dip, against the same distance elsewhere in the piece (a join of two far places breaks it)."""
import sys, numpy as np; from sounds import *; from follow import find
from foldp import curves
from scipy.signal import stft
n, side, P_ = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); f, ch, sr, _ = find(n); x = read(f, 0, 300, ch, 44100)[side].astype(float); C = curves(x, 44100, 16); v = np.mean([c/np.std(c) for k, c in C.items()], 0); t = (np.arange(len(v))+.5)*16; b = ((t/P_) % 1*40).astype(int); m = np.array([v[b == i].mean() for i in range(40)]); print(n, "profile (spreads):", " ".join("%+.1f" % q for q in m)); d = m.argmin()
K = int(len(x)/P_)-2; L = int(round(P_)); o = []
for ph in range(8):
    s = np.round((np.arange(1, K)+(d+.5)/40+ph/8)*P_).astype(int); w = L//8; q = []
    for i in s:
        a = x[i:i+w]; r = x[i+L-20:i+L+w+20]
        if len(r) < w+40 or a.std() < 1e-4: continue
        c = [np.corrcoef(a, r[j:j+w])[0, 1] for j in range(0, 41, 1)]; q.append(max(c))
    o.append(np.median(q))
print("  wave one piece on, from the dip in eighths:", " ".join("%.2f" % q for q in o))
H = 128; F, T, Z = stft(x, 44100, nperseg=512, noverlap=512-H); S = np.log(np.abs(Z)**2+1e-9); e = np.geomspace(2, 200, 31).astype(int); S = np.array([S[a:max(a+1, b)].mean(0) for a, b in zip(e[:-1], e[1:])]); S -= S.mean(1, keepdims=True); o = []
for ph in range(8):
    c = np.round(((np.arange(1, K)+(d+.5)/40+ph/8)*P_)/H).astype(int); g = int(.12*P_/H)+2; c = c[(c > g) & (c < S.shape[1]-g)]; a, b = S[:, c-g], S[:, c+g]; a = a-a.mean(0); b = b-b.mean(0); o.append(np.median((a*b).sum(0)/np.sqrt((a*a).sum(0)*(b*b).sum(0))))
print("  loudness picture before against after, from the dip in eighths:", " ".join("%.2f" % q for q in o))
