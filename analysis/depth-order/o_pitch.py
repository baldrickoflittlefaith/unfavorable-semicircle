"""Pitch of the events, description.  PYTHON -B o_pitch.py > o_pitch.txt     Summed overtones 1 to 12 of every fundamental from one octave upwards of ARGUMENT, less the sum half-way between them, frames of 0.06 s"""
from o_lib import *; Y = np.load(W/"best.npy").astype(float); ev = np.load(W/"o_ev.npz")["ev"]; y = resample_poly(Y, 1, 8); r = R/8; n = 330; N = 8192; F0 = float(sys.argv[1])*2**(np.arange(0, 48)/48); B = resample_poly(bp(Y, 300, 2500), 1, 8)
def track(x, b, s=1):
    X = np.lib.stride_tricks.sliding_window_view(x, n)[::55]*np.hanning(n); e = (np.lib.stride_tricks.sliding_window_view(b, n)[::55]**2).mean(1); S = np.log(np.abs(np.fft.rfft(X, N))+1e-4); f = np.arange(S.shape[1])*r/N; o = []
    for h in range(1, 13): 
        for d, g in ((0, 1), (-.5, -.5), (.5, -.5)): i = np.clip(np.round((h+d)*F0*N/r).astype(int), 0, S.shape[1]-1); u = ((h+d)*F0 < 2000) & ((h+d)*F0 > 210); o.append(np.where(u, g*S[:, i], 0))
    Q = np.sum(o, 0)/np.sqrt(np.sum([((h*F0 < 2000) & (h*F0 > 210)) for h in range(1, 13)], 0)); return F0[Q.argmax(1)], Q.max(1), e
P_ = []; sl = []; T = []
for v in ev:
    a = int((v*441)/8); p, c, e = track(y[a:a+int(.9*r)], B[a:a+int(.9*r)]); q = (e > np.quantile(e, .6)) & (c > 2.5); T.append(q.sum())
    if q.sum() >= 8: P_.append(np.median(p[q])); t = np.arange(len(p))*.01; sl.append(np.polyfit(t[q], 12*np.log2(p[q]), 1)[0])
P_ = np.array(P_); print("events with a clear pitch:", len(P_), "of", len(ev), "| pitch of an event, 10/25/50/75/90%:", np.round(np.percentile(P_, [10, 25, 50, 75, 90])).tolist(), "Hz")
for s in (.5, .67, 1.5, 2.0503, 4.2303): print(f"   if the sound was slowed {s} times, the voice would have had {np.median(P_)*s:.0f} Hz")
