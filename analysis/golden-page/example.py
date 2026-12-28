"""example.py OUTFOLDER : one worked example for the page on GOLDEN, from the video's sound to one public sentence of Windows.
It starts again from the video and uses none of the saved values. The place (4:53:06) was taken from the list of analysis/golden-source/sentence.py.
Steps: 1 cut out 12 seconds; 2 find where the pieces of 1,615.8475 samples begin; 3 lay each piece back over what is laid so far, at the best place within 172 samples of 506; 4 solve for the values, 171.485 a second (final.py); 5 compare with the sentence.
Only the 78 values of the sentence are kept, in OUTFOLDER. An event log can hold the name of a computer or a user, so no other value is printed or saved.   nice PY -B analysis/golden-page/example.py OUTFOLDER"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import glob, subprocess, sys, numpy as np
sys.path.insert(0, "analysis/golden-source"); sys.argv, OUT = sys.argv[:1], sys.argv[1]
from final import at, fit, solve
from scipy.signal import firwin, fftconvolve
FS, P, ADV, R, T0, N = 44100, 1615.8475, 506.0, 171.485, 17581.0, 12; S = "This network connection does not exist."
f = glob.glob("one-offs/second-channel/*GOLDEN-*.webm")[0]
raw = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T0), "-i", f, "-t", str(N), "-map", "0:a:0", "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
x = fftconvolve(raw, firwin(1201, 1500, fs=FS), "same")*128+128      # the whine is taken off; height on the scale of a byte
F = np.abs(np.fft.rfft(raw*np.hanning(len(raw))))**2; q = np.fft.rfftfreq(len(raw), 1/FS); print("share of the sound's power under 100 Hz %.3f, 100 to 400 %.3f, 400 to 1,500 %.4f, over 1,500 %.4f" % tuple(F[(q >= a) & (q < b)].sum()/F[q > 5].sum() for a, b in ((5, 100), (100, 400), (400, 1500), (1500, 3e4))))
A, B = int(.09*P), int(.95*P)           # the joins at the ends of a piece are left out
def lay(ph, n, y0=None):
    """n pieces from phase ph laid back. Piece k may begin 0 to 344 samples after k x 506 (the search window of the program). In a second round (y0) each piece is laid on the mean of the others"""
    L = int(n*ADV+3*P); sm, ct = np.zeros((2, L)) if y0 is None else y0[:2]; pl = []; er = []; W = [np.interp(ph+k*P+np.arange(A, B), np.arange(len(x)), x) for k in range(n)]
    for k, w in enumerate(W):
        c = int(round(k*ADV))
        if y0 is not None: g = y0[2][k]; sm[g+A:g+B] -= w; ct[g+A:g+B] -= 1
        if k or y0 is not None:
            d = [(lambda m, o: np.abs(m[o > 0]/o[o > 0]-w[o > 0]).mean() if (o > 0).sum() > 300 else 99.)(sm[g+A:g+B], ct[g+A:g+B]) for g in range(c, c+345)]; j = int(np.argmin(d)); er.append(d[j]); s = c+j
        else: s = c+172
        sm[s+A:s+B] += w; ct[s+A:s+B] += 1; pl.append(s)
    return sm, ct, np.array(pl), np.array(er)
g = np.arange(0, P, 40); e = [np.median(lay(p, 12)[3]) for p in g]; ph = g[int(np.argmin(e))]; g2 = np.arange(ph-40, ph+41, 5.); e2 = [np.mean(lay(p, 20)[3]) for p in g2]; ph = g2[int(np.argmin(e2))]; print("pieces begin at sample %.0f; difference in the overlaps %.2f bytes there, %.2f at the middle one of all beginnings" % (ph, min(e), np.median(e)))
n = int((len(x)-ph)/P)-2; q = lay(ph, n)
for _ in range(4): q = lay(ph, n, q)
y, ct, pl, er = q; off = pl[0]+300; y = (y/np.maximum(ct, 1))[off:pl[-1]+int(.9*P)]; print("%d pieces laid back: %.2f s become %.2f s; mean step %.1f samples; difference in the overlaps, middle %.2f bytes" % (n, n*P/FS, len(y)/FS, np.diff(pl).mean(), np.median(er)))
z = y[::10].copy(); M = int(len(z)/4410*R)-2     # as final.py expects, 4,410 a second
c = np.arange(0, 1, .02); m = [np.mean([fit(at(z, a+p, 120), 120, 12, np.full(144, .03))[1] for a in (40, 120, 200, 300)]) for p in c]; p = c[int(np.argmin(m))]; print("values begin at %.2f of a step: error %.2f bytes, worst beginning %.2f" % (p, min(m), max(m)))
t = np.array([b for k in S for b in (ord(k), 0)], "f8"); best = (99,); V = None
for a in range(30, M-330, 40):
    v = solve(z, a+p, 300)[0][50:250]; W = np.lib.stride_tricks.sliding_window_view(v, len(t)); d = np.sqrt(((W-t)**2).mean(1)); i = int(d.argmin())
    if d[i] < best[0]: best = (d[i], a+50+i); V = v[i:i+len(t)].copy()
i = best[1]; rng = np.random.default_rng(1); letters = np.array([ord(k) for k in S]); sh = [np.sqrt((((V[::2]-rng.permutation(letters))**2).sum()+(V[1::2]**2).sum())/len(t)) for _ in range(10000)]
print("the sentence: error %.2f bytes over %d values, letters alone %.2f; its letters in 10,000 random orders %.1f at best, %.1f in the middle" % (best[0], len(t), np.sqrt(((V-t)[::2]**2).mean()), min(sh), np.median(sh)))
r = np.round(V[::2]).astype(int); print("read letters, rounded:", " ".join(map(str, r)), "\nright ones:           ", " ".join(map(str, letters)), "\nexact", (r == letters).sum(), "| off by one", (abs(r-letters) == 1).sum(), "| by more", (abs(r-letters) > 1).sum(), "of", len(r), "| highest zero %.1f" % V[1::2].max())
s0, s1 = [(q+p)/R*FS+off for q in (i, i+len(t))]; k = np.flatnonzero((pl >= s0-120) & (pl+P <= s1+120)); v0, v1 = ph+k[0]*P, ph+(k[-1]+1)*P; print("in the video from %.3f to %.3f s (%.2f s, %d pieces); without the repeats %.3f s" % (T0+v0/FS, T0+v1/FS, (v1-v0)/FS, len(k), (s1-s0)/FS))
np.savez(OUT+"/example.npz", sound=raw[int(v0):int(v1)], laid=y[int(s0-off):int(s1-off)], values=V, k0=k[0], pieces=np.array([x[int(round(ph+j*P)):int(round(ph+j*P))+int(P)] for j in k]), places=pl[k]-s0)
