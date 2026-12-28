"""read.py OUTDIR NAME... : values of the slow soundtracks at their exact clock. 24 starting places, greatest kurtosis (SLIM, CULLET: least; see CHECKS). No filter applied.
NAME: LOCUS n, ROOT, SLIM 0, SLIM 1 (right side), CULLET. Writes OUTDIR/NAME.npy (float32) and prints the place."""
import sys, subprocess, pathlib, numpy as np, scipy.fft as sf
P = pathlib.Path(__file__).resolve().parents[2]; O = pathlib.Path(sys.argv[1]); A = P/"archive-org/unfavorablesemicircle_201912/youtube2"
ku = lambda v: float(((v-v.mean())**4).mean()/(v.var()**2+1e-30))
def vals(x, r, sr, D=24):
    n = int((len(x)-4000)*r/sr); o = np.zeros((D, n), "f4"); M = 1 << 20; k0 = 0
    while k0 < n:
        i0 = max(0, int(k0*sr/r)-1000); s = x[i0:i0+M]; up = sf.irfft(sf.rfft(s, M), M*8)*8; k1 = min(n, int((i0+len(s)-1000)*r/sr)-1) if i0+M < len(x) else n
        for d in range(D): q = ((np.arange(k0, k1)+d/D)*sr/r-i0)*8; j = np.minimum(q.astype(int), len(up)-2); w = q-j; o[d, k0:k1] = up[j]*(1-w)+up[j+1]*w
        k0 = k1
    return o
def find(name):
    if name == "ROOT": return next((P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube").glob("*ROOT.webm"))
    if name == "CULLET": return P/"one-offs/ot-channel/♐♐CULLET.mp4"
    return next(A.glob(f"♐{name}-*.webm"))
if __name__ == "__main__":
    for nm in sys.argv[2:]:
        r, c, sr = (285., 1, 2000) if "SLIM" in nm else (300., 0, 2000) if "CULLET" in nm else (360., 0, 2000)
        f = find(nm); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a:0", "-af", f"pan=mono|c0=c{c}", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
        V = vals(x, r, sr); K = [ku(v) for v in V]; b = int(np.argmin(K) if "SLIM" in nm or "CULLET" in nm else np.argmax(K)); np.save(O/(nm.replace(" ", "")+".npy"), V[b]); m = min(1 << 20, len(x)); F = np.abs(sf.rfft(x[len(x)-m:]))**2; q = np.fft.rfftfreq(m, 1/sr); e = lambda a, z: F[(q >= a*r) & (q < z*r)].sum()
        print(nm, "samples", len(x), "values", V.shape[1], "place", b, "/24 kurtosis", round(min(K), 2), "to", round(max(K), 2), "energy r/2-3r/2 over 0-r/2", f"{e(.52,1.5)/e(0,.5):.1e}", "peak", round(float(np.abs(x).max()), 3), flush=True)
