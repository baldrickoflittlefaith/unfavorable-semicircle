"""loop.py BROAD.npy [low high] : does the low layer of BROAD repeat? Pieces of 10 s of one band laid on the whole sound."""
import sys; from common import *; from scipy.signal import butter, sosfiltfilt, resample_poly
lo, hi = map(float, sys.argv[2:4]) if len(sys.argv) > 3 else (180, 300)
x = np.load(sys.argv[1], mmap_mode="r")[:3198*FS].astype("f4"); y = resample_poly(x, 1, 20).astype("f8"); fs = FS/20; y = sosfiltfilt(butter(6, [lo, hi], "band", fs=fs, output="sos"), y).copy(); n = int(10*fs); N = 1 << 23; Y = torch.tensor(y, device=dev); G = torch.fft.rfft(Y, N); c = torch.cat([Y.new_zeros(1), (Y*Y).cumsum(0)]); E = (c[n:]-c[:-n]).clamp(min=1).sqrt()
for t in range(15, 3190, 60):
    i = int(t*fs); s = []
    for u in (Y[i:i+n], Y[i:i+n].flip(0)): r = torch.fft.irfft(G*torch.fft.rfft(u, N).conj(), N)[:len(E)]/E/u.norm(); r[max(i-int(2*fs), 0):i+int(2*fs)] = 0; k = int(r.abs().argmax()); s.append((float(r[k]), k/fs-t))
    print("%5d s  best %.3f at a distance of %9.3f s | reversed %.3f at %9.3f" % (t, *s[0], *s[1]))
