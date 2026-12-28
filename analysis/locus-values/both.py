"""both.py M4ADIR VDIR NAME...: values from YouTube's AAC copy, on the same clock as the Vorbis copy's (VDIR/NAME.npy from read.py). The place is the greatest kurtosis in 48 (SLIM: least). Writes VDIR/NAME.aac.npy, lined up with the Vorbis values."""
import sys, subprocess, pathlib, numpy as np, scipy.fft as sf
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from read import vals, ku
M, O = map(pathlib.Path, sys.argv[1:3])
for nm in sys.argv[3:]:
    r, c = (285., 1) if "SLIM" in nm else (360., 0); sr = 2000; f = next(M.glob(f"*{nm}.m4a"))
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a:0", "-af", f"pan=mono|c0=c{c}", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
    V = vals(x, r, sr); K = [ku(v[:2000000]) for v in V]; b = int(np.argmin(K) if "SLIM" in nm else np.argmax(K)); a = V[b]; w = np.load(O/(nm.replace(" ", "")+".npy")); p = min(len(w)//2, 1000000); q = w[p:p+60000]; L = range(-40, 41)
    cc = [np.corrcoef(q, a[p+l:p+l+60000])[0, 1] for l in L]; l = L[int(np.argmax(cc))]; n = min(len(w), len(a)-l); y = np.zeros(len(w), "f4"); s = max(0, -l); y[s:n] = a[s+l:n+l]; np.save(O/(nm.replace(" ", "")+".aac.npy"), y)
    print(nm, "place", b, "shift", l, "likeness", round(max(cc), 4), "difference, units of 1/128", round(float((y-w)[p:p+60000].std()*128), 2), "kurtosis", round(min(K), 2), round(max(K), 2), flush=True)
