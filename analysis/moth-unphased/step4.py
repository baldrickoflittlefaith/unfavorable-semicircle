"""Step 4: structure in the reversed sound, MOTH and controls. Run: python -B step4.py SPEECHLIST MUSICFILE PROGRAMFILE TEXTFILE [names]"""
from step2c import *
import scipy.fft as sf, zlib
from scipy.ndimage import uniform_filter1d
TOT = int(678.08 * SR); FB, WET, DB = .99, .5, 10; NB = 1 << 14; HANN = np.hanning(NB)
def undo(y):                                                              # whole length
    n = NB; f = np.fft.rfftfreq(n, 1 / SR); u = np.pi * f / SR; u[-1] *= .9999; z = np.zeros(len(y) + n, np.float32); tu = np.tan(u); y = np.pad(y, (0, n)); e = np.exp(-2j * u)
    for a in range(0, len(y) - n, n // 4): A = np.exp(-48j * np.arctan(tu / cgain((a + n / 2) / SR))); H = .3 * A / (1 - .99 * e * A) + .7; z[a:a + n] += np.fft.irfft(np.fft.rfft(y[a:a + n] * HANN) * np.conj(H) / (np.abs(H) ** 2 + 1e-3), n).astype(np.float32) / 2
    return z[:len(y) - n]
def even(x):                                                              # spectrum divided by its smoothed mean curve, 60 to 16,000 Hz; returned as a transform of 2^25 points
    p = welch(x, SR, nperseg=1 << 14)[1]; f = np.linspace(0, SR / 2, len(p)); p = uniform_filter1d(p, 9); N = 1 << 25; X = sf.rfft(x.astype(np.float32), N); g = np.linspace(0, SR / 2, len(X), dtype=np.float32); w = np.interp(g, f, 1 / np.sqrt(p + 1e-14)).astype(np.float32); w[(g < 60) | (g > 16000)] = 0; X *= w; return X.astype(np.complex64)
def corr(X, Y=None): N = 1 << 25; r = sf.irfft(X * np.conj(X if Y is None else Y), N); s = np.sqrt((np.abs(X) ** 2).sum() * 2 / N * (np.abs(X if Y is None else Y) ** 2).sum() * 2 / N); return r / s * np.sqrt(TOT * 2 * 16000 / SR)
def long(x, n=1 << 17): h = np.hanning(n); return np.fft.rfftfreq(n, 1 / SR), sum(np.abs(np.fft.rfft(x[a:a + n] * h)) ** 2 for a in range(0, len(x) - n + 1, n // 2))      # welch by hand, one piece at a time: less memory
def evens(p, w=301): m = len(p) // w; q = np.median(p[:m * w].reshape(m, w), 1); return p[:m * w] / np.repeat(q, w)
def tests(z, full=True):                                                  # z: samples x 2, reversed
    o = {}; X = [even(z[:, k]) for k in (0, 1)]
    r = [corr(x) for x in X]; o["R near"] = [float(np.abs(q[2000:2000000]).max()) for q in r]; o["R far"] = [float(np.abs(q[2000000:1 << 24]).max()) for q in r]; del r; o["LR"] = [float(np.abs(corr(X[0], X[1])).max())]
    o["K"] = []; o["V"] = []; o["T"] = []; o["M"] = []; o["S"] = []
    for k in (0, 1):
        w = sf.irfft(X[k], 1 << 25)[:len(z)]; w /= w.std(); o["K"].append(float(np.mean(w ** 4) - 3)); n = 30 * SR; P = 0
        for a in range(0, len(w) - n + 1, n): d = np.diff(w[a:a + n + 1] if a + n < len(w) else np.append(w[a:a + n], 0)) ** 2; d = np.minimum(d, np.quantile(d, .99)); p = np.abs(np.fft.rfft((d - d.mean()) * np.hanning(len(d)))) ** 2; P = P + np.minimum(evens(p[80 * 30:12600 * 30]) * np.log(2), 30)
        o["V"].append(float(P.max() / (len(w) // n))); f, p = long(z[:, k]); m = (f > 100) & (f < 15000); o["T"].append(float(10 * np.log10(evens(p[m], 201).max())))
        q = SR // 4; b = w[:len(w) // q * q].reshape(-1, q); B = np.abs(np.fft.rfft(b, axis=1)) ** 2; e = np.stack([10 * np.log10(B[:, int(l / 4):int(h / 4)].mean(1) + 1e-9) for l, h in ((100, 400), (400, 1500), (1500, 5000), (5000, 15000))], 1); e -= uniform_filter1d(e, 32, axis=0); o["M"].append(float(e.std(0).mean()))
        f, p = welch(z[:, k], SR, nperseg=4096); m = (f > 200) & (f < 10000); g = np.geomspace(200, 10000, 200); o["S"].append(float(np.polyfit(np.log2(g), np.interp(g, f, 10 * np.log10(p)), 1)[0]))
    return o, X
def true(X, src): 
    o = []; g = np.linspace(0, SR / 2, len(X[0]))
    for k in (0, 1):
        Y = even(src[:, k])
        for l, h in ((100, 1000), (1000, 4000), (4000, 16000)): m = (g > l) & (g < h); a = (X[k][m] * np.conj(Y[m])).astype(np.complex64); o.append(0); s = np.sqrt((np.abs(X[k][m]) ** 2).sum() * (np.abs(Y[m]) ** 2).sum()); q = np.pad(a, (0, -len(a) % 4096)).reshape(-1, 4096); o[-1] = float(max(abs(np.sum(np.sum(q * np.exp(2j * np.pi * d * np.arange(4096) / (1 << 25)).astype(np.complex64), 1) * np.exp(2j * np.pi * d * 4096 * np.arange(len(q)) / (1 << 25)))) for d in range(-40, 41)) / s)
    return np.round(np.mean(np.array(o).reshape(2, 3), 0), 3).tolist()
def read(f, a, n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4").reshape(-1, 2) if n else None
def alaw(b): b = b ^ 0x55; e = (b >> 4) & 7; m = (b & 15).astype(int); v = np.where(e == 0, m * 16 + 8, (m * 16 + 264) << np.maximum(e.astype(int) - 1, 0)); return np.where(b & 128, v, -v) / 32768.
def source(n, a):
    rng = np.random.default_rng(zlib.crc32(n.encode())); two = lambda x: np.stack([x[:TOT], x[TOT:2 * TOT]], 1)
    if n.startswith("noise"): x = np.stack([noise(TOT, 23, 6, rng).astype(np.float32) for _ in (0, 1)], 1); return x
    if n == "white": return rng.standard_normal((TOT, 2)).astype(np.float32)
    if n == "pink": return np.stack([noise(TOT, .1, 3, rng).astype(np.float32) for _ in (0, 1)], 1)
    if n == "speech": q = [np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4")[::2] for f in a[0].split(",")]; x = np.concatenate(q)
    elif n == "music": x = np.concatenate([np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4")[::2] for f in a[1].split(",")])
    else:
        b = np.fromfile(a[3] if n == "text" else a[2], "u1", count=4 * TOT + 9000000); b = b[:2 * TOT] if n == "text" else b[5000000:5000000 + 4 * TOT].copy()
        x = (b.astype(np.float32) - 128) / 128 if n in ("file 8-bit", "text") else alaw(b[:2 * TOT]) if n == "file A-law" else np.frombuffer(b[:4 * TOT].tobytes(), "<i2") / 32768.
    if len(x) < 2 * TOT: print(f"   ({n}: only {len(x) / SR:.0f} s; right channel = the same recordings, begun in the middle, so LR says nothing)"); x = np.stack([x[:TOT], np.roll(x, len(x) // 2)[:TOT]], 1)
    else: x = two(x)
    return x
def loud(x): return x / max(1e-9, np.sqrt(np.mean(sf.irfft(sf.rfft(x) * (np.fft.rfftfreq(len(x), 1 / SR) > 100), len(x)) ** 2)))
if __name__ == "__main__":
    a = sys.argv[1:5]; R = np.load(f"{W}/meas_c.npy"); ref = summary(R); rows = []
    def show(n, c, y, src=None):
        import gc; gc.collect()
        z = np.stack([undo(y[:, k]) for k in (0, 1)], 1)
        if c in ('as held', 'vorbis') and n not in ('noise3', 'noise4'): q = z / z.std() * .15; subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', '44100', '-ac', '2', '-i', '-', f'{W}/rev_{n.replace(chr(32), chr(95))}.flac'], input=q.astype('<f4').tobytes(), check=True); del q
        o, X = tests(z); del z; h = true(X, src) if src is not None and c == "vorbis" else None; M = summary(moments(y, T[::2])); print(f"{n} | {c} | " + " ".join(f"{k} {'/'.join(f'{v:.2f}' for v in vs)}" for k, vs in o.items()) + f" | H {h} | wave against MOTH: {tell(M, ref)}", flush=True)
    names = sys.argv[5:] or ["MOTH", "noise1", "noise2", "noise3", "noise4", "white", "pink", "speech", "music", "file 8-bit", "file A-law", "file 16-bit", "text"]
    for n in names:
        if n == "MOTH": show("MOTH", "as held", moth()[:TOT]); continue
        s = source(n, a).astype(np.float32); s = np.stack([loud(s[:, k]) for k in (0, 1)], 1).astype(np.float32); y = np.stack([np.clip(10 ** (DB / 20) * fwd(s[:, k], FB, WET), -1, 1).astype(np.float32) for k in (0, 1)], 1)
        for c in (("vorbis",) if n in ("noise2", "noise3", "noise4") else ("vorbis", "aac", "opus")): show(n, c, codec(y, c), s)
