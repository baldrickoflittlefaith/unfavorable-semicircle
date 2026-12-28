"""golden_mp4.py GOLDEN.wav OLD(golden-source scratch) AGAIN(golden-again scratch) OUT [both] : the pieces of GOLDEN laid back from the MP4 copy, at the places found in the WebM. -> OUT/new_RUN.npz. Marks: CHECKS.txt, step 2"""
import sys, os, glob, numpy as np; from scipy.io import wavfile; from scipy.signal import firwin, oaconvolve; import warnings; warnings.filterwarnings("ignore")
WAV, OLD, AG, OUT = sys.argv[1:5]; both = "both" in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../golden-source"); sys.dont_write_bytecode = True; sys.argv = [sys.argv[0], OLD]
import undo2 as u
r, x = wavfile.read(WAV, mmap=True); x = x if x.ndim == 1 else x[:, 0]; web = u.X; h = 400; lo = firwin(2 * h + 1, 1500, fs=44100); N = len(web)
def low(d):      # MP4 at 4,410 a second, moved by d samples of 44,100
    o = np.zeros(N, "f4"); B = 400000
    for a in range(0, N, B):
        i0 = a * 10 + d - h; n = min(B, N - a) * 10 + 2 * h; s = np.zeros(n, "f4"); p, q = max(i0, 0), min(i0 + n, len(x)); s[p - i0:q - i0] = x[p:q]; o[a:a + min(B, N - a)] = oaconvolve(s, lo, "valid")[::10][:min(B, N - a)]
    return o * 12800 + 12800
def shift():      # distance of the copies at five places, 4,410 a second then 44,100
    out = []
    for t in np.linspace(.05, .95, 5):
        a = int(N * t) // 10 * 10; w = web[a:a + 40000].astype("f8"); s = np.asarray(x[(a - 2000) * 10 - h:(a + 42000) * 10 + h], "f8"); y = oaconvolve(s, lo, "valid"); best = None
        for d in range(-15000, 15001, 10): 
            z = y[20000 + d:20000 + d + 400000:200][:2000]; c = np.corrcoef(z, w[::20][:len(z)])[0, 1]; best = max(best, (c, d)) if best else (c, d)
        for d in range(best[1] - 12, best[1] + 13): z = y[20000 + d:20000 + d + 400000:10][:40000]; c = np.corrcoef(z, w[:len(z)])[0, 1]; best = max(best, (c, d)) if d > best[1] - 12 else (c, d)
        out.append(best)
    return out
s = shift(); print("copies: likeness and distance in samples at five places:", [(round(float(c), 5), d) for c, d in s]); d = int(np.median([q[1] for q in s])); X = low(d); X = np.clip(X, -32000, 32000)
k = (web > 600) & (web < 25000); p = np.polyfit(X[k][::97], web[k][::97].astype("f8"), 1); print("level of the WebM against the MP4: %.4f x + %.2f; they differ by %.2f bytes (rms)" % (p[0], p[1] / 100, np.std(web[k][::97] - np.polyval(p, X[k][::97])) / 100))
u.X = (X + web) / 2 if both else X; q = 2 ** (20.10 / 12); u.FF = 48000 * q / 5616; u.PP = 515.97 / q; u.ADV = 515.97 / q ** 2; A = np.r_[0, u.br]; B = np.r_[u.br, len(u.t)]; os.makedirs(OUT, exist_ok=True)
for a, b in zip(A, B):
    f = AG + "/new_%05d.npz" % u.t[a]
    if not os.path.exists(f): continue
    n = np.load(f); c = u.cuts(a, b, u.FF); y, e = u.lay(c, n["o"]); m = min(len(y), len(n["y"])); v = n["y"][:m]
    np.savez(OUT + "/new_%05d.npz" % u.t[a], y=y.astype("f4"), v=n["v"], m=n["m"], p=n["p"], e=e.astype("f4"), o=n["o"], R=n["R"])
print("runs laid:", len(glob.glob(OUT + "/new_*.npz")))
