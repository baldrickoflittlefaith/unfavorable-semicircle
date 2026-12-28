"""Part 2 of CHECKS.txt: RECOVER's wave in other soundtracks.   python -B search.py OUTFOLDER LIST.tsv|FILE...   [TONE=2: tone 2 as the template]
Writes for each soundtrack OUTFOLDER/ID.npz (scratch, not kept): for each window length and direction the counts of W and S over all tonal windows, and the 3,000 windows with the highest W."""
import sys, os, subprocess, ctypes, hashlib, pathlib, time, numpy as np, scipy.fft as sf
D = pathlib.Path(__file__).resolve().parent; P = D.parents[1]; SR = 44100; SIZES = (4096, 32768, 262144); BLK = 262144 * 4; K = 18; TOP = 3000
def lib(work):
    so = pathlib.Path(work) / "kernel.so"
    if not so.exists() or so.stat().st_mtime < (D / "kernel.c").stat().st_mtime: subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", str(D / "kernel.c"), "-o", str(so), "-lm"], check=True)
    l = ctypes.CDLL(str(so)); l.setup(); return l
def template(which="1"):
    q = np.loadtxt(D / ("wave.tsv" if which == "1" else "wave2.tsv"), skiprows=1)[:K]; return (q[:, 1] * np.exp(1j * q[:, 2])).astype("c8")
HANN = {N: (.5 - .5 * np.cos(2 * np.pi * np.arange(N) / N)).astype("f4") for N in SIZES}; ALT = {N: np.where(np.arange(N // 2 + 1) % 2, -1, 1).astype("f4") for N in SIZES}
def look(l, x, N, T):                             # x one channel, whole windows of N -> lines of the kernel; empty windows give -1
    n = len(x) // N; w = x[:n * N].reshape(n, N); out = np.full((n, 18), -1, "f4"); ok = np.flatnonzero(np.abs(w).max(1) > 3e-5)
    for i in range(0, len(ok), 64):
        q = ok[i:i + 64]; X = np.ascontiguousarray((sf.rfft((w[q] - w[q].mean(1, keepdims=True)) * HANN[N], axis=1) * ALT[N]).astype("c8")); o = np.zeros((len(q), 18), "f4"); Tr, Ti = T.real.copy(), T.imag.copy(); f = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
        l.run(f(X.view("f4")), len(q), X.shape[1], 8 if N == 4096 else 16, ctypes.c_float(4), ctypes.c_float(2200 * N / SR), ctypes.c_float(18000 * N / SR), f(Tr), f(Ti), f(o)); out[q] = o
    return out
def sides(a):
    if a.shape[0] == 1 or np.abs(a[0] - a[1]).max() < 1e-6: return [(0, a[0])]
    return [(0, a[0]), (1, a[1]), (2, a[0] - a[1])]
def blocks(f, ch):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE); t = 0
    while True:
        b = p.stdout.read(BLK * 4 * ch); b = b[:len(b) // (4 * ch) * 4 * ch]
        if not b: break
        yield t, np.frombuffer(b, "<f4").reshape(-1, ch).T; t += BLK
    p.wait()
def channels(f): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", str(f)], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.strip().strip(",").split("\n")[0])
class Tally:
    def __init__(s): s.h = {(N, d, m): np.zeros(1001, "i8") for N in SIZES for d in (0, 1) for m in "WS"}; s.top = {(N, d): np.zeros((0, 9), "f8") for N in SIZES for d in (0, 1)}; s.n = {N: 0 for N in SIZES}
    def add(s, N, t0, c, o):
        s.n[N] += int((o[:, 0] != -1).sum() + 0); 
        for d in (0, 1):
            q = o[:, 9 * d:9 * d + 9]; g = q[:, 0] > 0
            if not g.any(): continue
            s.h[N, d, "W"] += np.bincount((q[g, 0] * 1000).astype(int).clip(0, 1000), minlength=1001); s.h[N, d, "S"] += np.bincount((q[g, 6] * 1000).astype(int).clip(0, 1000), minlength=1001)
            i = np.flatnonzero(g); r = np.c_[(t0 + i * N) / SR, np.full(len(i), c), q[g][:, [0, 1, 2, 3, 4, 5, 8]]].astype("f8"); r[:, 4] *= SR / N   # time, side, W, sign, rate in Hz, S, standing out, used, level
            a = np.r_[s.top[N, d], r]; s.top[N, d] = a[np.argsort(-a[:, 2], kind="stable")[:TOP]] if len(a) > TOP else a
    def save(s, p, **k): np.savez_compressed(p, **{"h%d_%d_%s" % a: v for a, v in s.h.items()}, **{"t%d_%d" % a: v for a, v in s.top.items()}, n=np.array([s.n[N] for N in SIZES]), **k)
def scan(l, T, it, tally):
    for t0, a in it:
        for c, x in sides(a):
            for N in SIZES:
                if len(x) >= N: tally.add(N, t0, c, look(l, x, N, T))
def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); l = lib(out); T = template(os.environ.get("TONE", "1")); F = []
    for a in sys.argv[2:]: F += [(r[0], r[4]) for r in (q.rstrip("\n").split("\t") for q in open(a, encoding="utf-8"))] if a.endswith(".tsv") else [(hashlib.sha1(a.encode()).hexdigest()[:8], a)]
    for i, (n, f) in enumerate(F):
        q = pathlib.Path(out) / (n + ".npz")
        if q.exists(): continue
        t = time.time(); y = Tally(); scan(l, T, blocks(P / f, channels(P / f)), y); y.save(q, f=np.array(f)); print(i, len(F), n, y.n, "%.0f s" % (time.time() - t), flush=True)
if __name__ == "__main__": main()
