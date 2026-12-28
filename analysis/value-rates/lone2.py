"""lone2.py TEMPFOLDER : the deciding test on LONE (CHECKS.txt), with our own mixture and our own values beside it."""
import sys, numpy as np, torch; from rates import *; from values import load; from mirror import vorbis, T
from scipy.signal import butter, sosfilt
sr = 44100
def dB(x, a, b): N = 8192; w = np.hanning(N); S = np.mean([np.abs(np.fft.rfft(x[i:i+N]*w))**2 for i in range(0, len(x)-N, N//2)], 0); f = np.fft.rfftfreq(N, 1/sr); return 10*np.log10(np.median(S[(f >= a) & (f < b)]))
def line(x, W, R=2588.):
    n = len(x)//2*2; X = torch.tensor(x[None, :n].astype(np.float32), device=dev); G = torch.fft.rfft((X-X.mean())*torch.hann_window(n, device=dev)); q = torch.arange(G.shape[-1], device=dev)*sr/n
    if W: G = torch.where((q-R/2).abs() <= W, torch.zeros_like(G), G)
    S, k0, r = score(curves(torch.fft.irfft(G, n), sr)["d2"], sr); k = round(R/r)-k0; return float(S[0, k-1:k+2].max())
def show(nm, x): print(f"{nm}: fall at R/2 {dB(x, 1150, 1235)-dB(x, 1340, 1430):.1f} dB, notch at R {(dB(x, 2350, 2450)+dB(x, 2730, 2830))/2-dB(x, 2570, 2606):.1f} dB | line {line(x, 0):.0f}, with 20 Hz taken out {line(x, 20):.0f}, 100 Hz {line(x, 100):.0f}", flush=True)
show("LONE 17 to 33 s", load("LONE", "one", 17, 16)[0]); show("LONE 52 to 72 s", load("LONE", "one", 52, 20)[0]); show("LONE 15 to 16 s (noise pauses)", load("LONE", "one", 14.8, 1.4)[0])
g = np.random.default_rng(3); n = sr*20; t = np.arange(n)/sr; z = sosfilt(butter(4, (300, 1700), "bandpass", fs=sr, output="sos"), g.normal(size=n)); z = z/z.std()+.1*g.normal(size=n)
for loud in (.15, .3, .5, 1., 3.): show(f"OURS noise and tone, gain {loud:g}", vorbis(np.clip((z+1.4*np.sin(2*np.pi*1294*t))*loud, -1, 1)))
v = g.integers(-128, 128, 60000)/160.; u = t*2588; i = u.astype(int); show("OURS joined values", vorbis(np.clip(2*sum(v[np.clip(i+d, 0, 59999)]*np.sinc(.9545*(u-i-d))*np.cos(np.pi*np.clip((u-i-d)/34, -.5, .5))**2 for d in range(-15, 17)), -1, 1))); show("OURS held values", vorbis(v[np.minimum(i, 59999)]*.8))
