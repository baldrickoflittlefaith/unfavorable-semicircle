"""dual.py : DUAL 0 at 5,000 values a second: start, pauses, heights in the pauses, spectrum of the values."""
import numpy as np; from values import *
sr0 = 5000.
def vals(a, d): x, sr = load("DUAL 0", "L", a, d); H, y, ph, B, up = fold(x, sr, sr0); return x, sr, read(y, sr, sr0, ph, B, up)
x, sr = load("DUAL 0", "L", 0, 400); b = sr//2; q = np.sqrt((x[:len(x)//b*b].reshape(-1, b)**2).mean(1)); s = np.array([x[i*b:i*b+b].std() for i in range(len(q))]); print("spread by half second, 0 to 400 s, one in eight (1/1000):", " ".join("%.0f" % (1000*v) for v in s[::8]))
quiet = np.flatnonzero(s < .2*np.median(s)); g = np.split(quiet, np.flatnonzero(np.diff(quiet) > 1)+1); print("pauses (s):", [(c[0]/2, c[-1]/2+.5) for c in g if len(c) > 2])
for a, d in ((0, 1.2), (1.5, 1.2)):
    y = x[int(a*sr):int((a+d)*sr)]; w = np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; f = np.fft.rfftfreq(len(y), 1/sr); print(f"from {a} s, dB by 250 Hz to 5 kHz:", " ".join("%.0f" % (10*np.log10(w[(f >= k) & (f < k+250)].mean()/w.max())) for k in range(0, 5000, 250)))
for c in [c for c in g if len(c) > 8][:3]:
    a, d = c[0]/2+2, min(30, len(c)/2-4); _, _, v = vals(a, d); h, e = np.histogram(v, np.arange(v.min()-.0005, v.max()+.001, .0005)); F = [abs(np.exp(2j*np.pi*v/p).mean()) for p in np.arange(.002, .03, .00002)]; k = int(np.argmax(F)); print(f"pause from {a} s, {len(v)} values from {v.min():.4f} to {v.max():.4f}; best even spacing {.002+k*.00002:.5f}, agreement {F[k]:.2f} (chance {1/np.sqrt(len(v)):.2f})"); o = np.argsort(-h)[:14]; print("   commonest heights:", sorted((round(float(e[i]+.00025), 4), int(h[i])) for i in o)); print("   40 values:", np.round(v[500:540], 4))
_, _, v = vals(40, 60); u = v-v.mean(); N = 1000; w = np.hanning(N); S = np.mean([np.abs(np.fft.rfft(u[i:i+N]*w))**2 for i in range(0, len(u)-N, 500)], 0); print("machine, dB by 100 Hz to 2,500:", " ".join("%.0f" % (10*np.log10(S[k*20:k*20+20].mean()/S.max())) for k in range(25))); print("mean %.3f, spread %.3f, lowest %.3f, highest %.3f" % (v.mean(), v.std(), v.min(), v.max()))
