"""s15match.py WORK PROJECT > s15match.txt: tests N1 and N2 of CHECKS.txt for ♐456844."""
import sys, glob; src = open(__file__.replace("s15match", "s15adpcm")).read().split("for n in (1, 2):")[0].replace('print("sound', '0 and print("sound'); exec(src)
from scipy.ndimage import gaussian_filter1d
G = lambda q: rd(glob.glob(P+"/archive-org/first-channel-clips/original/*%s*" % q)[0]); cl, ul = G("456844"), G("657683")
def act(x): k = np.flatnonzero(abs(x) > .02); return x[k[0]:k[-1]+1]
def psd(x): b = act(x); b = b[:len(b)//2048*2048].reshape(-1, 2048); return gaussian_filter1d((abs(np.fft.rfft(b*np.hanning(2048), axis=1))**2).mean(0), 3)
def like(y, target):
    g = np.sqrt(target/(psd(aac(y*.8, 1))/.64+1e-12)); g = np.minimum(g, 3*np.median(g[20:200])); F = np.fft.rfft(y); f = np.linspace(0, 1024, len(F)); z = np.fft.irfft(F*np.interp(f, np.arange(1025), g), len(y)); return aac(z*min(1, .99/np.percentile(abs(z), 99.95)), 1)
def dist(x):
    x = act(x)[500:-500]; a, b = np.percentile(x, [.2, 99.8]); return [np.histogram(np.clip(abs(np.diff(x))/(b-a), 0, .999), 40, (0, 1))[0]/len(x), np.histogram(np.clip((x-a)/(b-a), 0, .999), 40, (0, 1))[0]/len(x)]
tv = lambda a, b: abs(a-b).sum()/2; T = psd(cl); Q = dist(cl); S = {}
for k in (0, 1):
    for q in ("jpeg1", "jpeg2", "random"): S[q, k] = like(dec(B[q], k), T); r = m(S[q, k]); print("same spectrum, %s-%s: M1 %.4f, M4 %.3f, M2 %+.3f" % (q, ("VOX", "IMA")[k], r[0], r[4], r[1]), flush=True)
r = m(cl); print("456844: M1 %.4f, M4 %.3f, M2 %+.3f" % (r[0], r[4], r[1]))
for j, w in enumerate(("steps", "heights")):
    for k in (0, 1):
        A = [dist(S[q, k])[j] for q in ("jpeg1", "jpeg2", "random")]; print("N1 %s: clip to %s %.4f (each %s); largest between two controls of it %.4f" % (w, ("VOX", "IMA")[k], np.mean([tv(a, Q[j]) for a in A]), " ".join("%.4f" % tv(a, Q[j]) for a in A), max(tv(A[a], A[b]) for a, b in ((0, 1), (0, 2), (1, 2)))))
LU = D.LAW["ulaw"]; order = np.argsort(LU); srt = LU[order]
def bytes_of(x, scale): v = x*scale; i = np.clip(np.searchsorted(srt, v), 1, 255); i = np.where(abs(srt[i]-v) < abs(srt[i-1]-v), i, i-1); return order[i].astype("u1")
def predict(b, k, lo):
    c = b if not lo else (b >> 4) | (b << 4); return dec(c.astype("u1"), k)
def score(b, clip, shift):
    """b: bytes; clip: sound with point 2*(j+shift) = first point of byte j"""
    o = {}; d = np.diff(clip, prepend=0)
    for k in (0, 1):
        for lo in (0, 1):
            p = np.diff(predict(b, k, lo), prepend=0); n = min(len(p), len(d)-2*shift-900); r = lambda s: float(np.corrcoef(p[:n], d[2*shift+s:2*shift+s+n])[0, 1]); o[("VOX", "IMA")[k]+(" low half first" if lo else "")] = (r(0), max(abs(r(s)) for s in range(20, 820, 4)))
    return o
def out(n, o): print("N2", n, "; ".join("%s %.4f (luck %.4f)" % (k, *v) for k, v in o.items()), "| lead of VOX over IMA %+.4f" % (o["VOX"][0]-o["IMA"][0]), flush=True)
Tu = psd(ul)
for q in ("jpeg1", "jpeg2", "random"):
    u8 = like(LU[B[q]], Tu)
    for k in (0, 1): out("ours_%s, truly %s:" % (q, ("VOX", "IMA")[k]), score(bytes_of(u8, 1/np.percentile(abs(u8), 99.9)), S[q, k], 0))
u = ul[1600:]; c = cl[1600:]; b = bytes_of(u, 1/np.percentile(abs(u), 99.9)); e = np.flatnonzero(abs(u) > .02)[-1]+1
print("law of 657683's heights:", D.heights(act(u))); out("657683 -> 456844:", score(b[:e], c, 224))
