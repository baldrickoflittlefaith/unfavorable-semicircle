"""Shared by maxtend.py, knocks17.py and jalv_music.py: reading a sound, the 36 characters of the known voice, a speech detector, a matched filter."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import csv, collections, resource, subprocess, numpy as np
from scipy.signal import resample_poly
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../..") + "/"; D = P + "archive-org/first-channel-clips/original/"; CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def dec(f, r=16000, side=None, ss=0, t=None):
    a = ["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", str(ss)] if ss else []) + (["-t", str(t)] if t else []) + ["-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(r), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(a, capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2).astype("f8"); return x.mean(1) if side is None else x[:, side]
def seasons():
    rows = [r for r in csv.reader(l for l in open(P + "transcripts/original-unnamed-series.csv") if not l.startswith("#")) if len(r) >= 8]; md = {r["youtube_id"]: r for r in csv.DictReader(open(P + "transcripts/retranscribed.csv"))}; S = collections.defaultdict(dict)
    for r in rows:
        m = md.get(r[7].rsplit(".", 1)[0][-11:])
        if m: S[r[1]].setdefault(m["audio_md5"], (r[7], m["transcript"]))
    return S
def bank(S, r=16000):
    first = {}
    for s in ("05", "07", "11", "13", "03"):
        for f, t in S[s].values():
            if t in CH and len(t) == 1: first.setdefault(t, f)
    T = {}
    for c in CH:
        x = dec(D + first[c], r); e = np.convolve(x ** 2, np.ones(r // 20) / (r // 20), "same"); i = np.flatnonzero(e > e.max() * .003); T[c] = x[i[0]:i[-1] + 1]
    return T
class Vad:
    """silero-vad, the ONNX model; share of 32 ms pieces with a value over 0.5. 16,000 a second."""
    def __init__(s, path): import onnxruntime as o; q = o.SessionOptions(); q.intra_op_num_threads = 1; q.inter_op_num_threads = 1; s.m = o.InferenceSession(path, q, providers=["CPUExecutionProvider"]); s.names = [i.name for i in s.m.get_inputs()]
    def __call__(s, y):
        y = y - y.mean(); y = (y / (np.abs(y).max() + 1e-12) * .9).astype("f4"); st = np.zeros((2, 1, 128), "f4"); c = np.zeros(64, "f4"); p = []
        for i in range(0, len(y) - 511, 512):
            b = y[i:i + 512]; o, st = s.m.run(None, {"input": np.concatenate([c, b])[None], "state": st, "sr": np.array(16000, "i8")}); c = b[-64:]; p.append(float(o[0, 0]))
        return float(np.mean(np.array(p) > .5)), float(max(p))
def smooth_spec(x, r, n=2048, bands=128):
    """power by frequency of a sound, smoothed over bands of even width"""
    w = np.hanning(n); k = max(1, (len(x) - n) // (n // 2)); q = np.mean([np.abs(np.fft.rfft(x[i * n // 2:i * n // 2 + n] * w)) ** 2 for i in range(k)], 0) if len(x) >= n else np.ones(n // 2 + 1); b = (n // 2) // bands; return np.fft.rfftfreq(n, 1 / r), np.convolve(np.pad(q, b, "edge"), np.ones(2 * b + 1) / (2 * b + 1), "valid")
class Matched:
    """the sound whitened by its own spectrum; each character whitened in the same way; likeness at every shift, evened by the local loudness"""
    def __init__(s, x, r, lo, hi): s.r = r; s.lo, s.hi = lo, hi; s.f, s.q = smooth_spec(x, r); s.q = s.q + s.q.max() * 1e-9 + 1e-16; s.y = s.white(x); s.set(s.y)
    def white(s, x): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / s.r); return np.fft.irfft(F / np.sqrt(np.interp(f, s.f, s.q)) * ((f >= s.lo) & (f <= s.hi)), len(x))
    def set(s, y): m = s.r // 10; e = np.sqrt(np.convolve(y ** 2, np.ones(m) / m, "same")); s.y = y / (e + .1 * np.sqrt((y ** 2).mean()) + 1e-12); s.c = np.concatenate([[0], np.cumsum(s.y ** 2)])
    def score(s, t):
        t = s.white(np.pad(t, s.r // 20)); n = len(t); y = s.y
        if len(y) <= n: return 0., 0
        N = 1 << int(np.ceil(np.log2(len(y) + n))); c = np.fft.irfft(np.fft.rfft(y, N) * np.conj(np.fft.rfft(t, N)), N)[:len(y) - n + 1]; g = np.abs(c) / np.sqrt((s.c[n:] - s.c[:-n]) * (t ** 2).sum() + 1e-9); k = int(g.argmax()); return float(g[k]), k + s.r // 20
def backwards(T, rng, n=200):
    k = list(T); o = []
    for i in range(n):
        t = T[k[i % len(k)]][::-1]
        if i >= len(k): v = rng.uniform(.8, 1.25); t = np.interp(np.arange(0, len(t) - 1, v), np.arange(len(t)), t)
        o.append(t)
    return o
TEXT = "The committee met again on Tuesday to discuss the new bridge across the river and the cost of the work. Several members asked for more time, while others said that the plan had already been delayed for two years. A report about the old railway station will follow next month, and the garden behind the library will open in spring. Farmers in the valley expect a good harvest, because the summer was warm and the rain came at the right moment."
def voices(fdr, r=16000, sec=5):
    """20 pieces of speech: 4 recorded, 16 of four artificial voices"""
    x = resample_poly(np.load(fdr).astype(float).ravel(), 160, 441); L = sec * r; o = [x[(2 + 7 * i) * r:(2 + 7 * i) * r + L] for i in range(4)]
    for v in ("en-us+m3", "en-gb+m1", "en-us+f3", "en-gb+f2"):
        w = np.frombuffer(subprocess.run(["espeak-ng", "-v", v, "-s", "125", "--stdout", TEXT], capture_output=True).stdout[44:], "<i2").astype(float); w = resample_poly(w, 320, 441); o += [w[i * L:(i + 1) * L] for i in range(4)]
    return [y / y.std() for y in o]
