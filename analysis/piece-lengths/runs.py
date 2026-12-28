"""runs.py WORK SPEECH.npy : the installed programs and own versions of two rules run on a public speech; the distance between joins measured in the result (marks.py of analysis/stretching), beside the distance its rule predicts. WORK: an empty folder."""
import sys, os, subprocess; os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H+"/../stretching"]
import marks, laid, rules
from scipy.signal import resample_poly
W, x = sys.argv[1], np.load(sys.argv[2]).astype(float)
def sh(*c, i=None): return subprocess.run(c, input=i, capture_output=True, check=True).stdout
def wav(y, f, r): sh("ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(r), "-ac", "1", "-i", "-", f, i=np.asarray(y, "<f4").tobytes()); return f
def get(f, *a): return np.frombuffer(sh("ffmpeg", "-v", "error", "-i", f, *a, "-ar", "44100", "-ac", "1", "-f", "f32le", "-"), "<f4").astype(float)
def step(y, near):
    """the strongest steady distance, then the same finely between 0.9 and 1.1 of the prediction (4 overtones)"""
    y = y[:(40 if near < 1500 else 90)*44100]; Hh = 32 if near < 1500 else 64; lo = max(250, int(near*.35)); st, C, L, E = marks.copies(marks.whiten(y), Hh, 256 if near < 1500 else 512, lo, int(max(3000, near*1.3))); ok = E > 1e-3*np.percentile(E, 90); per, z = marks.grid(C, Hh, lo, int(max(9000, near*1.7)), ok)
    v = np.where(ok, C, np.median(C[ok])); m = int(near*2/Hh)|1; v = v-np.convolve(np.pad(v, m//2, "edge"), np.ones(m)/m, "valid"); v *= np.hanning(len(v)); T = np.arange(near*.9, near*1.1, near**2/len(y)/8); t = np.arange(len(v))*Hh; S = [sum(abs(np.exp(-2j*np.pi*h*t/q)@v)**2 for h in (1, 2, 3)) for q in T]; return per, z, T[int(np.argmax(S))]
R = {k.strip(): f for k, f in rules.RULES.items()}; s2, s1, so, at = R["SoundTouch 2.0 to 2.4.1"], rules.st, rules.sox, rules.atempo
def line(n, y, pred, note=""):
    per, z, fine = step(y, pred or 3617); print("%-58s predicted %8s | strongest %8.1f (height %6.1f) | near the prediction %8.1f  %s" % (n, "%.1f" % pred if pred else "none", per, z, fine, note), flush=True)
x48 = resample_poly(x, 160, 147)
for s in map(float, sys.argv[3].split(",")) if len(sys.argv) > 3 else (4.2303, 14.8907, 1.5):
    c = x[:int(min(len(x), 95*44100/s))]; c8 = x48[:int(len(c)*160/147)]; t = 1/s
    sh("soundstretch", wav(c, W+"/a.wav", 44100), W+"/b.wav", "-tempo=%.5f" % (100/s-100)); line("soundstretch 2.4.1, %.4g slower" % s, get(W+"/b.wav"), s2(44100, t)[0])
    if s > 14: sh("soundstretch", wav(c8, W+"/a.wav", 48000), W+"/b.wav", "-tempo=%.5f" % (100/s-100)); line("soundstretch 2.4.1 at 48,000, then converted, %.4g slower" % s, get(W+"/b.wav"), s2(48000, t)[0]*.91875)
    line("own SoundTouch 1.7 rule, %.4g slower" % s, laid.stretch(c, s, "1.7", *s1(44100, t))[0][0], s1(44100, t)[0])
    if s > 14: line("own SoundTouch 1.7 rule at 48,000, then converted", resample_poly(laid.stretch(c8, s, "1.7", *s1(48000, t))[0][0], 147, 160), s1(48000, t)[0]*.91875)
    line("own SoX rule, %.4g slower" % s, laid.stretch(c, s, "sox", *so(44100, t))[0][0], so(44100, t)[0])
    k = [.5]*int(np.log2(s))+[2**int(np.log2(s))/s]; line("ffmpeg atempo, %.4g slower" % s, get(wav(c, W+"/a.wav", 44100), "-af", ",".join("atempo=%.6f" % a for a in k)), 1024)
    if 2 < s < 5: sh("rubberband", "-q", "-2", "-t", str(s), wav(c, W+"/a.wav", 44100), W+"/b.wav"); line("rubberband -2, %.4g slower" % s, get(W+"/b.wav"), None)
p = 3.19337; semi = 12*np.log2(p); c = x[:90*44100]
sh("soundstretch", wav(c, W+"/a.wav", 44100), W+"/b.wav", "-pitch=%.4f" % semi); line("soundstretch 2.4.1, pitch raised 3.193", get(W+"/b.wav"), s2(44100, 1/p)[0]/p)
y = laid.stretch(c[:28*44100], p, "1.7", *s1(44100, 1/p))[0][0]; wav(y*.5, W+"/a.wav", 44100)
line("own SoundTouch 1.7 rule, pitch raised 3.193", get(W+"/a.wav", "-af", "asetrate=%d,aresample=44100" % round(44100*p)), s1(44100, 1/p)[0]*44100/round(44100*p))
sh("soundstretch", wav(c, W+"/a.wav", 44100), W+"/b.wav", "-pitch=%.4f" % 7); line("soundstretch 2.4.1, pitch raised 1.498 (wrong factor)", get(W+"/b.wav"), s2(44100, 1/p)[0]/p, "true rule: %.1f" % (s2(44100, 2**(-7/12))[0]/2**(7/12)))
line("not stretched", c, None)
