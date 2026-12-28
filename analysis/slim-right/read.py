"""read.py OUTDIR : right side of SLIM 0 to 3 at 285 values a second. Uses vals() of analysis/locus-values/read.py. SLIM 2 and 3 are the second uploads of the sounds of 0 and 1.
Writes OUTDIR/SLIMn.npy (float32, units of 1/128 of full height, no filter), prints the starting place and the differences between uploads."""
import sys, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P/"analysis/locus-values")); from read import vals, ku, A
O = pathlib.Path(sys.argv[1]); src = {f"SLIM{n}": next(A.glob(f"♐SLIM {n}-*.webm")) for n in range(4)}; src |= {f"SLIM{n}m": P/f"viewer/mp4/series/slim-{n}.mp4" for n in range(4)}; W = {}
for nm, f in src.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", "2000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
    V = vals(x, 285., 2000)*128; K = [ku(v) for v in V]; b = int(np.argmin(K)); W[nm] = V[b]; np.save(O/(nm+".npy"), V[b].astype("f4")); print(nm, len(x), "samples", V.shape[1], "values, place", b, "/24, kurtosis %.2f to %.2f" % (min(K), max(K)), "range %.0f to %.0f" % (V[b].min(), V[b].max()), flush=True)
def cmp(a, b):
    x, y = W[a], W[b]; p = 60000; q = x[p:p+60000]; L = range(-60, 61); c = [np.corrcoef(q, y[p+l:p+l+60000])[0, 1] for l in L]; l = L[int(np.argmax(c))]; d = q-y[p+l:p+l+60000]; print(a, b, "shift", l, "likeness %.4f" % max(c), "error of one %.2f units" % (d.std()/2**.5), "mean difference %.2f" % d.mean())
for a, b in (("SLIM0", "SLIM2"), ("SLIM1", "SLIM3"), ("SLIM0", "SLIM0m"), ("SLIM1", "SLIM1m"), ("SLIM0", "SLIM1")): cmp(a, b)
