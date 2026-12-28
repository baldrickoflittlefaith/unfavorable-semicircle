"""confirm.py : M2, written apart from ov.py. scipy, the raw waves, one band-pass of 80 to 950 Hz (below the wavering tone), no equaliser, ordinary correlation. For every soundtrack the FILE matches with the highest likeness, each reference once, at most 12; then the same for NON-FILE. The reference is laid over ALL 180 s at 41 speeds +-1%, forwards and backwards."""
import os, sys, random, csv, collections, numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve, resample_poly
H = os.path.dirname(os.path.abspath(__file__)); AU = os.environ["AU"]; FS = 4410; bp = butter(4, (80, 950), "band", fs=FS, output="sos"); rows = sorted(csv.DictReader(open(f"{H}/matches.tsv"), delimiter="\t"), key=lambda r: -float(r["likeness"])); snd = {}; N = 12
if sys.argv[1:] == ["random"]:
    q = {}; [q.setdefault((r["soundtrack"], round(float(r["time"])/.1)), r) for r in rows if r["kind"] == "FILE"]; rows = sorted(q.values(), key=lambda r: (r["soundtrack"], float(r["time"]))); random.seed(5); random.shuffle(rows); N = 24   # one match for each place, drawn blindly
def raw(k): return np.load(f"{AU}/{k}.npy", mmap_mode="r")
def sound(n):
    if n not in snd: snd[n] = sosfiltfilt(bp, resample_poly(np.asarray(raw(n[:-1])[:, "LR".index(n[-1])], float), 1, 10))
    return snd[n]
def lay(y, z):
    z = z-z.mean(); n = len(z); c = fftconvolve(y, z[::-1], "valid"); q = np.cumsum(np.r_[0, y*y]); s = np.cumsum(np.r_[0, y]); e = q[n:]-q[:-n]-(s[n:]-s[:-n])**2/n; return np.where(e > .02*np.median(e), c/np.sqrt(np.maximum(e, 1e-12)*(z@z)), 0)
seen = set(); num = collections.Counter(); tot = collections.Counter(); print("soundtrack kind reference speed | at the place: best speed, likeness | whole soundtrack: forwards, backwards | verdict")
for r in rows:
    n, kind = r["soundtrack"], r["kind"]; b = n[:-1]; k = (b, r["reference"])
    if (k in seen and N == 12) or num[b, kind] >= N: continue
    seen.add(k); num[b, kind] += 1; tr, t0 = r["reference"].split(" "); s0 = float(r["speed"]); L = float(r["length"]); a = float(t0)+.004+float(r["ref_start"]); pad = .04*s0; i0 = int(max(0, a-pad)*44100); x = np.asarray(raw(tr[:-1])[i0:int((a+L*s0+pad)*44100), "LR".index(tr[-1])], float); off = a-i0/44100
    X = np.fft.rfft(x, 4*len(x)); f = np.fft.rfftfreq(4*len(x), 1/44100); X[f*s0 > 2000] = 0; up = np.fft.irfft(X, 16*len(x))*4; best = (0, 0); fw = bw = 0; y = sound(n); at = float(r["time"])
    for sp in s0*np.exp(np.linspace(-.01, .01, 41)):
        m = int((L+.06)*FS); w = np.interp((off+(np.arange(m)/FS-.03)*sp)*44100*4, np.arange(len(up)), up); w = sosfiltfilt(bp, w)[int(.03*FS):int((L+.03)*FS)]; c = lay(y, w); j = int(at*FS); q = c[max(0, j-60):j+60].max(initial=0); best = max(best, (q, sp)); fw = max(fw, c.max()); bw = max(bw, lay(y, w[::-1]).max())
    ok = abs(np.log(best[1]/s0)) < .003 and best[0] >= 1.4*bw; tot[b, kind, ok] += 1; print(f"{n:6} {kind:8} {r['reference']:14} {s0:.4f} at {at:.2f} s | {best[1]:.4f} {best[0]:.2f} | {fw:.2f} {bw:.2f} | {'CONFIRMED' if ok else 'no'}", flush=True)
print("confirmed of tried:"); [print(f"  {b} {k}: {tot[b, k, True]} of {tot[b, k, True]+tot[b, k, False]}") for b, k in sorted({x[:2] for x in tot})]
