"""clock.py WORK > clock.txt : steady rate of values under overload, from the moments at which the wave crosses zero (step 4 of CHECKS.txt).
For each stretch of 10 s: S(f) = |sum exp(2 pi i f t)|^2 / count over all crossing times t; summed over the stretches of each half. The five best rates of one half are read in the other (within 0.1 Hz)."""
import sys, subprocess, numpy as np; from feat import *
W = sys.argv[1]; FS = 48000; LO, HI = 80., 12000.; T = 10.
def crossings(x, sr, hold=.02):
    """times (s) of the crossings, between samples; the wave must leave a small band about zero"""
    h = hold*np.abs(x).max(); s = np.where(x > h, 1, np.where(x < -h, -1, 0)); i = np.flatnonzero(s); j = np.flatnonzero(s[i[1:]] != s[i[:-1]]); a = i[j]; b = i[j+1]; return (a+(x[a]/(x[a]-x[b]))*(b-a))/sr
def spec(t, a):
    """power at 0.05 Hz steps from LO to HI for the crossings in one stretch"""
    q = t[(t >= a) & (t < a+T)]-a
    if len(q) < 40: return None
    G = 65536; n = int(20*G); h = np.bincount((q*G).astype(int), minlength=int(T*G)).astype("f4"); w = np.hanning(len(h)).astype("f4"); F = np.abs(np.fft.rfft((h-h.mean())*w, n))**2; f = np.arange(len(F))*G/n; k = (f >= LO) & (f <= HI)
    g = np.sinc(f[k]/G)**2; return F[k]/g/(w[(q*G).astype(int)]**2).sum(), f[k]
def clock(x, sr):
    t = crossings(x-np.median(x), sr); S = [spec(t, a) for a in np.arange(0, len(x)/sr-T+.01, T)]; S = [s for s in S if s is not None]
    if len(S) < 2: return None
    f = S[0][1]; M = np.stack([np.minimum(s[0], 60) for s in S]); m = np.stack([np.convolve(r, np.ones(401)/401, "same") for r in M]); M = M/np.maximum(m, .3); h = len(M)//2; A, B = M[:h].mean(0), M[h:].mean(0); out = []
    for P1, P2 in ((A, B), (B, A)):
        U = P1.copy()
        for _ in range(5):
            j = int(U.argmax()); k = P2[max(0, j-1):j+2].max(); wr = np.random.default_rng(0).choice(P2, 200); out.append((round(float(f[j]), 2), round(float(P1[j]), 1), round(float(k), 1), round(float(k/np.median(wr)), 1))); U[max(0, j-20):j+20] = 0
    return out, len(t)/(len(x)/sr)
def coder(r, sr): return any(abs(r/(sr/b)-round(r/(sr/b)))*(sr/b) < .15 for b in (128, 1024))
def show(n, r, sr, truth=None):
    if r is None: print(n, "too few crossings"); return
    o, d = r; good = [q for q in o if q[3] > 5 and not coder(q[0], sr)]; hit = "" if truth is None else ("FOUND" if any(min(abs(q[0]-truth*c) for c in (.5, 1, 2)) < .1 for q in good) else "missed")
    print("%-40s %6.0f crossings a second | %s %s | passing: %s | best: %s" % (n, d, "PASS" if good else "none", hit, sorted(set((q[0], q[3]) for q in good), key=lambda q: -q[1])[:4], o[:2]), flush=True)
def aac(x, sr, g, ab="96k"):
    y = np.clip(x*g, -1, 1)*.9; f = W+"/k.f32"; y.astype("<f4").tofile(f); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-i", f, "-c:a", "aac", "-b:a", ab, "-ac", "2", W+"/k.m4a"], stdin=subprocess.DEVNULL); return load(W+"/k.m4a", 44100)[:, 0]
if __name__ == "__main__":
    import glob, os; print("CONTROLS, 60 s, through AAC"); files = [("public program (numpy library)", sorted(glob.glob(sys.prefix+"/lib/python3*/site-packages/numpy/_core/_multiarray_umath*.so"))[0], 400000), ("public text (a licence)", sorted(glob.glob("/usr/share/licenses/*/LICENSE*")+glob.glob("/usr/share/licenses/spdx/*.txt"), key=lambda p: -os.path.getsize(p) if os.path.isfile(p) else 0)[0], 0)]
    for nm, p, at in files:
        b = np.frombuffer(open(p, "rb").read()[at:at+320000], np.uint8); b = np.tile(b, 320000//len(b)+1).astype(float); v = (b-128)/128
        for R in (1830.17, 4419.2, 5000.):
            for g in (1, 10, 30):
                for how in ("held", "smooth"):
                    if how == "smooth" and g == 10: continue
                    t = np.arange(60*44100)/44100*R; x = v[t.astype(int)] if how == "held" else v[t.astype(int)]*(1-t % 1)+v[t.astype(int)+1]*(t % 1)
                    show("%s %s, %.0f a second, x%d" % (nm.split()[1], how, R, g), clock(aac(x-x.mean(), 44100, g), 44100), 44100, R)
    IT = [l.rstrip("\n").split("\t") for l in open(P+"/analysis/sound-files/items.tsv")]; print("ORDINARY SOUNDS, 30 times too loud (a pass is a false alarm)")
    for s in ("LOYAL", "LONE", "SQEN", "RETIO", "TW April 10 Twitter ♐101009", "WINGSET", "BRING", "CREM"):
        r = next(r for r in IT if s in r[5]); x = load(P+"/"+r[6], 44100, t=60)[:, 0]; x = np.tile(x, int(np.ceil(60*44100/len(x))))[:60*44100] if len(x) < 40*44100 else x; show(s[:20], clock(aac(x/np.abs(x).max(), 44100, 30), 44100), 44100)
    print("THE SEVEN")
    for k, v in SEV.items():
        sr = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", Y+v+".mp4"], capture_output=True, text=True).stdout.strip().strip(",")); x = seven(k, sr)
        if k == "STRAND 0": x = x[:int(39*sr)]
        for c in (0, 1): show(k+" "+"LR"[c], clock(x[:, c], sr), sr)
