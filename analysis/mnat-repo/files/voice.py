"""voice.py libcef.dll : does the recording under BRINE's hiss come out cleaner if the known bytes of the library are subtracted, as mnat did, than with the older way (left side subtracted from the right)?
ORDER = folder of analysis/depth-order/run.sh. BRINE 2, 1:45 to 1:50, where DEPTH's piece 82 is heard at 105.057 s. BRINE 2 plays libcef.dll without a break, byte 13,737,020 + 5,000 a second.
The filters are learnt only where there is hiss alone (60 to 103 s and 112 to 150 s). Measure: likeness with DEPTH's own piece, given as what is left over in dB; more negative is cleaner.
Set before the run. BETTER, and then worth a new clip: at least 1 dB cleaner than the joined copies of analysis/depth-brine-mp4 (-17.7 at 300 to 800 Hz, -6.1 at 800 to 1,700, -16.3 at 200 to 1,700) in all three bands.
Expected: no. The hiss itself is cancelled by either way; what stays is the error of the video's compression, which the library's bytes do not know. Control: the library 1,000 bytes off."""
from common import *
sys.path.insert(0, ROOT + "/analysis/depth-brine-mp4"); import lib
Q = 10; r = 44100 / Q; low = lambda x: lib.bp(x.astype("f8"), 20, 1750)[..., ::Q]
w = low(lib.webm(2)); m = low(lib.mp4(2)); n = min(w.shape[1], m.shape[1]); w, m = w[:, :n], m[:, :n]; raw = np.fromfile(sys.argv[1], np.uint8); pc = lib.pieces()[81]
def play(off):
    b = raw[13737020 + off:13737020 + off + 900000].astype(float) - 127.5; L = len(b); F = np.fft.rfft(b); k = int(round(180 * r)); f = np.arange(len(F)) / 180.; G = np.zeros(k // 2 + 1, complex); u = f < 1750; G[:len(F)][u[:len(G)]] = F[:len(G)][u[:len(G)]] ; y = np.fft.irfft(G, k) * k / L / 128
    return np.r_[y, np.zeros(max(0, n - k))][:n]
t = np.arange(n) / r; train = ((t > 60) & (t < 103)) | ((t > 112) & (t < 150)); test = (t > 104) & (t < 111)
def lags(x, h=24): return np.stack([np.roll(x, d) for d in range(-h, h + 1)], 1)
def clean(y, xs):
    A = np.hstack([lags(x) for x in xs]); c = np.linalg.solve(A[train].T @ A[train] + 1e-6 * np.trace(A[train].T @ A[train]) / A.shape[1] * np.eye(A.shape[1]), A[train].T @ y[train]); e = y - A @ c
    return e, 10 * np.log10((y[train] ** 2).mean() / (e[train] ** 2).mean())
P1 = low(pc[None])[0]; i0 = 105.05667
from scipy.signal import resample_poly
def score(e, bands=((40, 300), (300, 800), (800, 1700), (200, 1700))):
    up = resample_poly(e[test], Q, 1); s0 = int((i0 - t[test][0]) * 44100); out = []
    seg = up[s0 - 800:s0 + len(pc) + 800]; at, _ = lib.slide(seg, pc[2000:-2000]); at = int(round(at)); z = seg[at:at + len(pc) - 4000]
    for a, b in bands: l = lib.like(lib.bp(z, a, b)[300:-300], lib.bp(pc[2000:-2000], a, b)[300:-300]); out.append(10 * np.log10(1 - l * l))
    return " ".join(f"{v:6.1f}" for v in out)
lb = play(0); c = np.fft.irfft(np.fft.rfft(w[0]) * np.conj(np.fft.rfft(lb)), n); d = int(np.argmax(np.abs(c))); d = d - n if d > n // 2 else d
lb, wrong = np.roll(lb, d), np.roll(play(1000), d); print(f"the library's bytes lie {d / r * 1000:.1f} ms later in the WebM than byte 0 = 0 s; likeness with the left side {lib.like(w[0][train], lb[train]):.3f}")
print("left over beside DEPTH's piece, dB, at 40-300, 300-800, 800-1,700 and 200-1,700 Hz (hiss taken away in the learning stretch, dB)"); R = {}
for name, y, xs in (("WebM right, left side subtracted (older way)", w[1], [w[0]]), ("WebM right, library subtracted", w[1], [lb]), ("WebM right, both subtracted", w[1], [w[0], lb]), ("WebM right, library 1,000 bytes off", w[1], [wrong]),
                    ("MP4 right, left side subtracted (older way)", m[1], [m[0]]), ("MP4 right, library subtracted", m[1], [lb]), ("MP4 right, both subtracted", m[1], [m[0], lb])):
    e, g = clean(y, xs); R[name] = e; print(f"  {name:46s} {score(e)}   ({g:.1f})")
a, b = R["WebM right, both subtracted"], R["MP4 right, both subtracted"]; best = max(range(-3, 4), key=lambda d: lib.like(np.roll(b, d)[test], a[test])); print(f"  {'mean of WebM and MP4, both subtracted':46s} {score(a + np.roll(b, best))}")
