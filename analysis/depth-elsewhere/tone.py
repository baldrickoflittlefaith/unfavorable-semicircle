"""160096 (BRINE 2) and 953125 (BRINE 7): a real match or a shared tone? The strongest tone line (the loudest pitch in every 64 ms, 40 Hz each side) is taken out of the DEPTH sound and out of the video,
each by its own loudest line, and what is left is compared.  python -B tone.py CLEANDIR EDGES.npz FOLD.npz"""
import sys, pathlib, numpy as np; from scipy.signal import resample_poly, butter, sosfiltfilt, stft, istft
R = 11025; so = butter(4, [250, 1700], "band", fs=R, output="sos"); m = np.load(sys.argv[2])["med"].astype(float); s0 = np.load(sys.argv[3])["S0"]
def split(x):
    f, _, Z = stft(x, R, nperseg=704, noverlap=528); k = np.abs(Z).argmax(0); M = np.abs(f[:, None] - f[k][None]) <= 40; return (np.abs(Z)**2*M).sum()/(np.abs(Z)**2).sum(), istft(Z*~M, R, nperseg=704, noverlap=528)[1][:len(x)]
co = lambda a, b: float(a @ b/np.linalg.norm(a)/np.linalg.norm(b))
for nm, s, t, a, b in (("BRINE 2", 82, 105.0570, 0, 2.25), ("BRINE 7", 68, 88.1610, 0, 1.18)):
    c = sosfiltfilt(so, resample_poly(m[s-1], 1, 4))[s0[s-1]//4:][int(a*R):int(b*R)]; y = np.load(next(q for q in pathlib.Path(sys.argv[1]).glob(nm + "-*.npy"))).astype(float); x = sosfiltfilt(so, resample_poly(y[int((t-1)*22050):int((t+4)*22050)], 1, 2)); p = R + int(a*R)
    d = max(range(-60, 61), key=lambda d: co(x[p+d:p+d+len(c)], c)); x = x[p+d:p+d+len(c)]; (qa, ca), (qb, xb) = split(c), split(x)
    print(f"{nm}, sound {s}, {b-a:.2f} s: score {co(x, c):.3f} | share of energy in the loudest line: sound {qa:.2f}, video {qb:.2f} | score with the line taken out of both {co(ca, xb):.3f}")
