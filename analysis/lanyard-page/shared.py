"""LANYARD: shared recordings, shared shapes, heights of the wave. Tests 14 to 16 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/shared.py MP4 SLIM0 > analysis/lanyard-page/shared.txt      (SLIM0 = the file of SLIM 0)"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
from scipy.signal import fftconvolve, resample_poly
from scipy.ndimage import zoom
r = 1470; low = lambda x: resample_poly(x, 1, 30)
def ncc(big, t):
    t = t - t.mean(); n = len(t); c = fftconvolve(big, t[::-1], "valid"); s = np.cumsum(np.r_[0, big]); q = np.cumsum(np.r_[0, big ** 2]); m = s[n:] - s[:-n]; v = q[n:] - q[:-n] - m * m / n; ok = v > np.median(v) * .05
    return np.where(ok, np.abs(c) / np.sqrt(np.maximum(v, 1e-9) * (t @ t)), 0)
def speed(x, f): return np.interp(np.arange(0, len(x) - 1, f), np.arange(len(x)), x)
def best(big, t, F):
    o = [(float(ncc(big, speed(t, f)).max()), round(float(f), 3)) for f in F]; return max(o)
def part(f, ss, t, ch=None): return np.frombuffer(raw2(f, ss, t, ch), np.float32).astype(float)
def raw2(f, ss, t, ch): return run("ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(ss), "-t", str(t), "-i", f, "-map", "0:a:0", *(["-af", f"pan=mono|c0=c{ch}"] if ch is not None else []), "-f", "f32le", "-")
if __name__ == "__main__":
    O = "one-offs/second-channel/"; x = sound(FILE); L = low(band(x, 60, 500)); F = np.exp(np.arange(np.log(.4), np.log(3), .002))
    print(f"14. ONE RECORDING? {len(F)} speeds from 0.4 to 3")
    S = low(band(part(sys.argv[2], 60, 1.9, 0), 60, 500)); W = low(band(part(O + "WINGSET-AFsdkATR-Jk.webm", 2, 20), 60, 500)); k = r
    for n, t in [(n, q[:k]) for n, q in [("SLIM 0, left, first second of its loop", S)] + [(f"WINGSET from {2 + 5 * i} s", W[int(5 * i * r):int(5 * i * r) + k]) for i in range(4)]]: print(f"  {n}: best {best(L, t, F)}, reversed in time {best(L, t[::-1], F)}", flush=True)
    c = L[int(20 * r):int(23 * r)]; w = W[:int(len(c) / 1.3)]; c2 = speed(c, 1.3); m = min(len(c2), len(w)); mix = c2[:m] / c2[:m].std() + w[:m] / w[:m].std(); print("  control, LANYARD at 1.3 times speed under WINGSET's noise:", best(L, mix[:k], F))
    print("\n15. ONE SHAPE? Average pictures and 12 single frames, 8 positions, sizes 0.5 to 2")
    def grey(f, w): return np.frombuffer(raw(f, "-map", "0:v", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "gray"), np.uint8).reshape(-1, w, w).astype(np.float32)
    A = grey(sys.argv[1], 50)[14:].mean(0); sizes = np.exp(np.arange(np.log(.5), np.log(2.01), .08))
    def shape(q):
        q = zoom(q, 50 / len(q), order=1) if len(q) != 50 else q; top = (-1, 0, 0)
        for k in range(8):
            g = np.rot90(q, k % 4); g = g[:, ::-1] if k > 3 else g
            for z in sizes:
                h = zoom(g, z, order=1); one, on2 = np.ones_like(h), np.ones_like(A); con = lambda a, b: fftconvolve(a, b[::-1, ::-1], "full"); N = con(on2, one); sa, sb, aa, bb, ab = con(A, one), con(on2, h), con(A * A, one), con(on2, h * h), con(A, h); va, vb = aa - sa * sa / N.clip(1), bb - sb * sb / N.clip(1)
                ok = (N >= .5 * min(A.size, h.size)) & (va > 200 * N) & (vb > 200 * N); v = np.where(ok, (ab - sa * sb / N.clip(1)) / np.sqrt(np.maximum(va * vb, 1)), -1); v = np.nan_to_num(v, nan=-1); top = max(top, (round(float(v.max()), 3), k, round(float(z), 2)))
        return top
    q = zoom(np.rot90(A, 1)[5:45, 5:45], .7 * 50 / 40 * 40 / 50, order=1); print("  control, LANYARD turned, cut, 0.7 of its size:", shape(np.pad(q, 11, mode="edge")[:50, :50]))
    for n, f, w in (("HULL", "♐HULL-td2T8X1V8P4.webm", 50), ("LOVE", "LOVE-y7FTAXLzWzg.webm", 32), ("UPRIGHT", "♐UPRIGHT-9Uscgl8hMqI.webm", 50)):
        g = grey(O + f, w); i = np.linspace(20, len(g) - 20, 12).astype(int); print(f"  {n}: average {shape(g.mean(0))}, best single frame {max(shape(g[j]) for j in i)}", flush=True)
    u = []
    for f, w, m in ((O + "WINGSET-AFsdkATR-Jk.webm", 16, 6), (O + "RETIO-80pIrtSdFsU.webm", 16, 7), ("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", None, 7)):
        if w is None: w = int(run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width", "-of", "csv=p=0", f).decode().split(",")[0])
        g = grey(f, w); u += [shape(g[j])[0] for j in np.linspace(300, len(g) - 300, m).astype(int)]
    print("  unrelated single pictures (WINGSET, RETIO, DELOCK):", sorted(u))
    print("\n16. HEIGHTS: where the wave rests (three samples in a row within 0.01)")
    y = x[1:-1]; rest = (np.abs(y - x[:-2]) < .01) & (np.abs(y - x[2:]) < .01); t = np.arange(1, len(x) - 1) / R; H = {"0": np.abs(y) < .03, "0.48": np.abs(np.abs(y) - .475) < .03, "0.96": np.abs(np.abs(y) - .95) < .03}; print(f"  resting {rest.mean():.3f}; of these", {a: round(float((h & rest).sum() / rest.sum()), 3) for a, h in H.items()}, "| largest value", round(float(np.abs(x).max()), 3))
    pa = np.zeros(len(y), bool)
    for a, e in pauses(x)[0]: pa[int(a * R):int(e * R)] = 1
    b = folds(level(band(x, 0, 150), 441), [.6666])[0]; p = ((t - b[1]) / .6666 + .5) % 1 - .5; print(f"  the pauses fill {pa.mean():.3f} of the time; beat at {b[1]:.3f} s")
    for n, m in (("in the pauses", pa), ("outside, within 0.1 s of a beat", ~pa & (np.abs(p) < .15)), ("outside, farthest from the beats", ~pa & (np.abs(p) > .35))): print(f"  {n}: resting {rest[m].mean():.3f};", {a: round(float((h & rest & m).sum() / m.sum()), 4) for a, h in H.items()}, "(share of the time)")
    for s in range(0, 88, 11): m = (t >= s) & (t < s + 11); print(f"  {s} to {s + 11} s:", {a: round(float((h & rest & m).sum() / m.sum()), 4) for a, h in H.items()})
    hi = H["0.96"] & rest; one = H["0.48"] & rest; print("  runs of rest, middle length in samples:", {a: float(np.median(np.diff(np.flatnonzero(np.diff(np.r_[0, (h & rest).astype(int), 0])).reshape(-1, 2), axis=1))) for a, h in H.items()})
