"""R6, second part.  PYTHON -B o_side.py > o_side.txt"""
from o_lib import *
z = np.load(os.environ["SIDES"]); L, Rr = [z[s].astype(float)/32768 for s in "LR"]; t = load(P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4")
print("file piece | right less best multiple of left, dB under the sound: DEPTH, 574016 | likeness of the two rests, 100-4,000 Hz | with the wrong piece")
A = {}; 
for i in range(9):
    k = SEQ[i]; s = slice(1500, LEN-1500); a = [bp(x[k][s], 100, 4000) for x in (L, Rr)]; b = [bp(x[4095+i*STEP+1500:4095+i*STEP+LEN-1500], 100, 4000) for x in t]; d, e = [q[1]-(q[0]@q[1])/(q[0]@q[0])*q[0] for q in (a, b)]; A[i] = (d, e, a[0], b[0])
for i in range(9): d, e, a, b = A[i]; print(f"{i} {SEQ[i]+1} | {db((d@d)/(a@a)):.1f} {db((e@e)/(b@b)):.1f} | {like(d, e):.3f} | {like(d, A[(i+4)%9][1]):.3f} | sound itself {like(a, b):.4f}")
B = bp(np.stack([L, Rr]), 100, 4000)[:, :, 1500:-1500]; l, r = B; g = (l*r).sum(1)/(l*l).sum(1); d = r-g[:, None]*l; q = db((d*d).sum(1)/(l*l).sum(1)); o = np.argsort(-q)[:8]; print("largest rests: file, piece, dB, factor:", [(SEQ.index(k), int(k)+1, round(float(q[k]), 1), round(float(g[k]), 3)) for k in o])
fr = lambda x: np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, 4096)[::2048]*np.hanning(4096), axis=1))**2; f = np.fft.rfftfreq(4096, 1/R)
for k in o[:4]: print("   file", SEQ.index(k), "rest by band 100-300, 300-800, 800-2,000, 2,000-4,000 Hz against the sound there, dB:", [round(float(db(fr(d[k])[:, (f > a) & (f < b)].sum()/fr(l[k])[:, (f > a) & (f < b)].sum())), 1) for a, b in ((100, 300), (300, 800), (800, 2000), (2000, 4000))])
