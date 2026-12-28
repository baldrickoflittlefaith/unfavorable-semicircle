"""One place, closely. python -B near.py FILE CHANNEL CENTRE_SECONDS [SPAN]
All 100 sounds (forwards, backwards) near a place; then the best one cut into stretches of 0.25 s and into its separate events, each finding its own place."""
import sys; from lib import *; from scipy.signal import butter, sosfiltfilt, correlate
f, c, t, sp = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else 4.
so = butter(4, [250, 1700], "band", fs=R, output="sos"); t0 = max(0, t - sp); x = sosfiltfilt(so, dec(f, t0, 2*sp)[c]); S = sosfiltfilt(so, sounds(.06, 2.30))
def slide(a, x): return correlate(x, a, "valid", "fft") / (np.linalg.norm(a) * np.sqrt(np.maximum((lambda c: c[len(a):] - c[:-len(a)])(np.r_[0, np.cumsum(x**2)]), 1e-12)))
A = S[:, int(.07*R):int(2.15*R)]; r = [(np.abs(q := slide(a, x)).max(), np.abs(q).argmax()/R + t0 - .13, i+1) for i, a in enumerate(A)]; b = [(np.abs(q := slide(a[::-1], x)).max(), np.abs(q).argmax()/R + t0, i+1) for i, a in enumerate(A)]
r.sort(reverse=True); b.sort(reverse=True)
print(f[-30:], "LR"[c], "best forwards (score, sound's start in the video, sound):", [(round(v, 3), round(p, 2), i) for v, p, i in r[:6]]); print("   best backwards:", [(round(v, 3), round(p, 2), i) for v, p, i in b[:3]])
v, p, i = r[0]; a = S[i-1]; print(f"   sound {i} in steps of 0.25 s: start in the sound, level of the sound dB, score at the common place, own best place minus common (ms), score there")
base = int(round((p - t0 + .06)*R)); 
for s in np.arange(0, 2.0, .25):
    k = int(s*R); z = a[k:k+R//4]; y = x[base+k:base+k+R//4]
    if len(y) < len(z) or base+k < 0: continue
    w = x[max(0, base+k-800):base+k+R//4+800]; q = slide(z, w); m = q.argmax()
    print("     %.2f  %5.1f  %+.2f   %+7.2f   %.2f" % (s+.06, 20*np.log10(z.std()+1e-9), z @ y / np.linalg.norm(z) / np.linalg.norm(y), (m - min(800, base+k))/R*1000, q[m]))
