"""read_values.py FILE SIDE RATE OUT.npy: the values of a sound at RATE a second, whole length, at the place with the least kurtosis, then the 49-tap filter that makes them least like a bell curve. Prints kurtosis, lags and record lengths by block."""
import sys, subprocess, numpy as np; sys.argv, A = ["x", "/dev/null", "/tmp"], sys.argv
import importlib.util, pathlib; s = importlib.util.spec_from_file_location("b", str(pathlib.Path(__file__).resolve().parent/"bytes5k.py")); 
src = open(s.origin).read().split("for l in open(sys.argv[1])")[0].replace("pathlib.Path(__file__).resolve().parents[2]", "None"); exec(src)
f, c, r, out = A[1], int(A[2]), float(A[3]), A[4]; sr = 44100 if r > 3000 else 4000 if r > 700 else 2000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0=c{c}", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
V = vals(x, r, sr); e = np.flatnonzero(np.abs(V[0]) > 1e-3); K = [ku(v[e[0]:e[-1]]) for v in V]; b = int(np.argmin(K)); v = V[b][e[0]:e[-1]].astype("f8"); n = len(v); print(f.split("/")[-1], "side", c, "rate", r, "values", n, "| kurtosis over the places", round(min(K), 3), "to", round(max(K), 3), "least at", b, "| from value", e[0])
q = [mink(v[s:s+60000]) for s in range(0, max(1, n-60000), max(1, (n-60000)//6+1))]; k, h = min(q, key=lambda t: t[0]); print(" least kurtosis after the filter, in up to 7 stretches:", [round(t[0], 2) for t in q], "| taps", (h/np.abs(h).max()).round(2)[16:33].tolist())
y = np.convolve(v, h[::-1], "same"); np.save(out, y.astype("f4")); R = records(y); print(" blocks", n//10000, "with a record", len(R)); L = {}
for t in R: L.setdefault(t[1], []).append(t[0])
for p in sorted(L, key=lambda p: -len(L[p]))[:14]: print("   lag", p, "in", len(L[p]), "blocks:", L[p][:24])
