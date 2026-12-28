"""Lead's check: is the recording under BRINE's hiss really cleaner in YouTube's MP4, or does the MP4 only look silent because AAC stores one side as an exact multiple of the other (steps of 2^(1/4); 2^(3/4) = 1.6818)?
Judge: the same recording is held without hiss in DEPTH and 574016. Error = what is left of the freed BRINE sound after the best fitted DEPTH piece is taken away, by band.   python lead_check.py FOLDER_OF_MP4"""
import sys, subprocess, glob, numpy as np
from scipy.signal import butter, sosfiltfilt, correlate, stft
R = 44100
def load(f, a=0, d=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(a)] + (["-t", str(d)] if d else []) + ["-i", f, "-map", "0:a:0", "-ar", str(R), "-f", "f32le", "-"]; x = np.frombuffer(subprocess.run(c, capture_output=True).stdout, "<f4").astype(float)
    n = 2 if subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().startswith("2") else 1
    return x.reshape(-1, n).T
BANDS = ((40, 300), (300, 800), (800, 1700), (1700, 4000), (4000, 10000)); bp = lambda x, u, v: sosfiltfilt(butter(4, [u, v], "band", fs=R, output="sos"), x); db = lambda p: 10 * np.log10(p + 1e-20)
def fit(y, s):  # best place and height of s in y, then the share left over, by band
    b, t = bp(y, 40, 1700), bp(s, 40, 1700); c = correlate(b, t, "valid", "fft"); p = int(np.argmax(np.abs(c))); o = []
    like = c[p] / np.sqrt((b[p:p + len(t)] ** 2).sum() * (t ** 2).sum()); z = y[p:p + len(s)]
    for u, v in BANDS: q, w = bp(z, u, v), bp(s, u, v); g = (q @ w) / (w @ w); o.append((q @ w / np.sqrt((q @ q) * (w @ w)), db(np.mean(q ** 2)), db(np.mean((q - g * w) ** 2))))
    return like, o
for n, a, d, ks in ((8, 98.5, 7.2, (54, 39)), (2, 104.5, 5.8, (82, 30)), (7, 83.8, 5.8, (13,))):
    S = {}
    for kind, f in (("WebM", glob.glob(f"brine/BRINE {n}-*.webm")[0]), ("MP4", f"{sys.argv[1]}/♐BRINE {n}.mp4")):
        q = load(f, 20, 20); g = (q[0] @ q[1]) / (q[0] @ q[0]); b = load(f, a, d); S[kind] = b[1] - g * b[0]
        x = load(f, 20, 40); eq = np.mean([np.abs(x[1, i:i + 1024] - 2 ** -.75 * x[0, i:i + 1024]).max() < 1e-4 for i in range(0, x.shape[1] - 1024, 1024)])
        h = b[1] - g * b[0]; print(f"BRINE {n} {kind}: right = left x 0.5946 to 1 part in 10,000 in {eq:.0%} of blocks of plain hiss; ratio {1 / g:.4f}; freed sound {db(np.mean(h ** 2)):.1f} dB")
    for k in ks:
        s = load(f"analysis/depth/sounds/{k:03d}.flac")[0][int(.1 * R):int(2.15 * R)]
        for kind in S:
            l, o = fit(S[kind], s); print(f"   piece {k:3d} {kind:4s} likeness {l:+.4f} | " + " | ".join(f"{u}-{v} Hz {c:+.3f}, sound {e:.0f}, not explained {m:.0f} dB" for (u, v), (c, e, m) in zip(BANDS, o)))
