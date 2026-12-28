"""s15match2.py WORK PROJECT > s15match2.txt: test N1b of CHECKS.txt for ♐456844."""
import sys, glob; src = open(__file__.replace("s15match2", "s15adpcm")).read().split("for n in (1, 2):")[0].replace('print("sound', '0 and print("sound'); exec(src)
from scipy.ndimage import gaussian_filter1d
G = lambda q: rd(glob.glob(P+"/archive-org/first-channel-clips/original/*%s*" % q)[0]); cl, ul = G("456844"), G("657683")
def act(x): k = np.flatnonzero(abs(x) > .02); return x[k[0]:k[-1]+1]
def psd(x): b = act(x); b = b[:len(b)//2048*2048].reshape(-1, 2048); return gaussian_filter1d((abs(np.fft.rfft(b*np.hanning(2048), axis=1))**2).mean(0), 3)
def like(y, target):
    g = np.sqrt(target/(psd(aac(y*.8, 1))/.64+1e-12)); f0 = np.arange(1025)*44100/2048; g = g/np.median(g[(f0 > 400) & (f0 < 1500)]); a = np.clip((f0-250)/150, 0, 1); g = np.minimum(g, 3)*a+1-a; F = np.fft.rfft(y); z = np.fft.irfft(F*np.interp(np.linspace(0, 1024, len(F)), np.arange(1025), g), len(y)); return aac(z, 1)
def dist(x):
    x = act(x)[500:-500]; a, b = np.percentile(x, [.2, 99.8]); return [np.histogram(np.clip(abs(np.diff(x))/(b-a), 0, .999), 40, (0, 1))[0]/len(x), np.histogram(np.clip((x-a)/(b-a), 0, .999), 40, (0, 1))[0]/len(x)]
tv = lambda a, b: abs(a-b).sum()/2; T = psd(cl); Q = dist(cl); S = {}
for k in (0, 1):
    for q in ("jpeg1", "jpeg2", "random"): S[q, k] = like(dec(B[q], k), T); r = m(S[q, k]); print("same spectrum, %s-%s: M1 %.4f, M4 %.3f, M2 %+.3f" % (q, ("VOX", "IMA")[k], r[0], r[4], r[1]), flush=True)
r = m(cl); print("456844: M1 %.4f, M4 %.3f, M2 %+.3f" % (r[0], r[4], r[1]))
for j, w in enumerate(("steps", "heights")):
    for k in (0, 1):
        A = [dist(S[q, k])[j] for q in ("jpeg1", "jpeg2", "random")]; print("N1 %s: clip to %s %.4f (each %s); largest between two controls of it %.4f" % (w, ("VOX", "IMA")[k], np.mean([tv(a, Q[j]) for a in A]), " ".join("%.4f" % tv(a, Q[j]) for a in A), max(tv(A[a], A[b]) for a, b in ((0, 1), (0, 2), (1, 2)))))
f0 = np.arange(1025)*44100/2048; db = lambda s: 10*np.log10(s/s[20:200].mean()); U = {k: np.mean([db(psd(aac(dec(B[q], k), 1))) for q in ("jpeg1", "jpeg2", "random")], 0) for k in (0, 1)}
print("SPECTRUM without matching, dB:  Hz, clip, VOX, IMA"); [print("  %5d %6.1f %6.1f %6.1f" % (h, db(T)[int(h/44100*2048)], U[0][int(h/44100*2048)], U[1][int(h/44100*2048)])) for h in (400, 800, 1500, 3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000)]
w = (f0 > 400) & (f0 < 17000); print("  mean difference 400 to 17,000 Hz: VOX %.2f dB, IMA %.2f dB" % tuple(abs(db(T)-U[k])[w].mean() for k in (0, 1)))
def stops(x): x = act(x)[500:-500]; a, b = np.percentile(x, [.2, 99.8]); h = (x-a)/(b-a); return ((h < .01) | (h > .99)).mean()
print("at the end stops: clip %.3f;" % stops(cl), "; ".join("%s-%s %.3f" % (q, ("VOX", "IMA")[k], stops(S[q, k])) for q, k in S))
