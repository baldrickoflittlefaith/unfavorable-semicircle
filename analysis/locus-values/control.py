"""control.py VDIR: OUR CONTROL. CULLET (read.py) and CLEAN 0's right side at 300 values a second, whose files are known, through the sentence search used for LOCUS: every place and both signs."""
import sys, subprocess, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from read import A, vals, ku; from sentence import find; from phrases import T
f = next(A.glob("♐CLEAN 0-*.webm")); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", "2000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
W = vals(x, 300., 2000); K = [ku(w) for w in W]; D = {"CULLET": np.load(sys.argv[1]+"/CULLET.npy").astype("f8"), "CLEAN 0 right": W[int(np.argmin(K))].astype("f8")}
for n, v in D.items():
    s = np.where(np.arange(len(v)) % 2, -1, 1)
    for k, t in T.items(): print(n, len(v), "values;", k, "as it is %.3f, sign turned %.3f, other sign %.3f, %.3f, backwards %.3f" % tuple(float(find(q, t).max()) for q in (v*128, v*s*128, -v*128, -v*s*128, v[::-1]*s*128)), flush=True)
