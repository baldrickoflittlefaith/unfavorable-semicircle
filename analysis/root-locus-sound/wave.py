"""wave.py ROOT LOCUS12: the whole of ROOT against LOCUS 12, wave against wave, in blocks of 10 s. -> wave.txt, wave.tsv"""
import subprocess, sys, os, numpy as np
from scipy.fft import rfft, irfft
FS = 44100; N = FS*10; PAD = FS//10; M = 1 << 19; H = os.path.dirname(os.path.abspath(__file__))
def pipe(f): return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], stdout=subprocess.PIPE)
def get(p, n): return np.frombuffer(p.stdout.read(4*n), "<f4").astype(float)
R, L = pipe(sys.argv[1]), pipe(sys.argv[2]); buf = np.concatenate([np.zeros(PAD), get(L, N+PAD)])
f = np.fft.rfftfreq(M, 1/FS); E = [10, 20, 40, 80, 160, 320, 1000, 20000]; B = [(f >= a) & (f < b) for a, b in zip(E, E[1:])]
S = np.zeros((len(B), 3)); T = np.zeros(3); rows = []; k = 0; nr = nl = 0
while True:
    x = get(R, N); nr += len(x)
    if len(x) < N or len(buf) < N+2*PAD: break
    c = irfft(rfft(buf, M)*np.conj(rfft(x, M)), M)[:2*PAD+1]; i = int(np.abs(c).argmax()); y = buf[i:i+N]
    xx, yy, xy = x@x, y@y, x@y; r = xy/np.sqrt(xx*yy) if min(xx, yy) > 0 else 0.
    rows.append((k*10, i-PAD, r, xy/yy if yy else 0, np.sqrt(xx/N), np.sqrt(yy/N))); T += xx, yy, xy
    X, Y = rfft(x, M), rfft(y, M)
    for j, b in enumerate(B): u, v = X[b], Y[b]; S[j] += np.vdot(u, u).real, np.vdot(v, v).real, np.vdot(v, u).real
    n = get(L, N); buf = np.concatenate([buf[N:], n]); k += 1
a = np.array(rows); np.savetxt(H+"/wave.tsv", a, fmt="%d\t%d\t%.4f\t%.4f\t%.5f\t%.5f", header="start_s\tshift_samples\tcorrelation\tloudness_ratio\tROOT_rms\tLOCUS_rms")
o = open(H+"/wave.txt", "w"); p = lambda *s: print(*s, file=o, flush=True); s = a[:, 4] > 1e-4; r = a[:, 2]
p(len(a), "blocks of 10 s,", int(s.sum()), "with sound. ROOT samples read", nr)
p("correlation: 0.9 or more in %.2f%% of blocks with sound; smallest %.4f, 1%% %.4f, middle %.4f, largest %.4f" % (100*(r[s] >= .9).mean(), r[s].min(), *np.percentile(r[s], [1, 50]), r[s].max()))
p("blocks under 0.9:", [(int(t), round(q, 3)) for t, q in zip(a[s, 0], r[s]) if q < .9][:60])
p("by tenth of the length, middle correlation:", [round(float(np.median(q)), 4) for q in np.array_split(r[s], 10)])
v, n = np.unique(a[s, 1], return_counts=True); q = np.argsort(-n); p("shift in samples (LOCUS place less ROOT place), commonest:", [(int(v[i]), int(n[i])) for i in q[:15]], "range", int(v.min()), int(v.max()), "= %.4f to %.4f s" % (v.min()/FS, v.max()/FS))
j = np.nonzero(np.diff(a[:, 1]))[0]; p("the shift changes", len(j), "times; first ones at", [(int(a[i+1, 0]), int(a[i, 1]), int(a[i+1, 1])) for i in j[:40]])
p("loudness ROOT/LOCUS: middle %.4f, 1%% %.4f, 99%% %.4f" % (np.median(a[s, 3]), *np.percentile(a[s, 3], [1, 99])))
p("whole length: share of ROOT explained, one loudness: %.4f" % (T[2]**2/T[0]/T[1]), "| loudness free in each block: %.4f" % (sum(q*q*z*z for q, z in zip(r, a[:, 4]))/sum(a[:, 4]**2)))
for e, g, z in zip(E, E[1:], S): p("  %5d to %5d Hz: %.5f of ROOT's energy, explained %.4f, loudness ratio %.4f" % (e, g, z[0]/S[:, 0].sum(), z[2]**2/max(z[0]*z[1], 1e-30), z[2]/max(z[1], 1e-30)))
