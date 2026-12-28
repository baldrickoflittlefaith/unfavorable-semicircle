"""Measures brightness under black (Y under 16) and over white (Y over 235) in the decoded planes of videos. Marks in CHECKS.txt.
  python3 under.py scan OUT.npz VIDEO     one video: counts per frame, ground per frame, maps inside the frame
Needs ffmpeg, numpy, scipy."""
import subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter

def size(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,pix_fmt,codec_name", "-of", "default=nw=1:nk=1", p], capture_output=True, text=True).stdout.split()
    assert r[3] == "yuv420p", r
    return r[0], int(r[1]), int(r[2])

def frames(p, n=512, first=None):
    """Yields (Y, U, V) for up to n frames at a time: the stored values, unchanged."""
    c, w, h = size(p); a, b = (w + 1) // 2, (h + 1) // 2; k = w * h + 2 * a * b
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough"] + (["-frames:v", str(first)] if first else []) + ["-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    while True:
        r = q.stdout.read(k * n); m = len(r) // k
        if not m: break
        x = np.frombuffer(r[:m * k], np.uint8).reshape(m, k)
        yield x[:, :w * h].reshape(m, h, w), x[:, w * h:w * h + a * b].reshape(m, b, a), x[:, w * h + a * b:].reshape(m, b, a)
    q.stdout.close(); q.wait()

def features(C):
    """C: visible brightness above black, frames x height x width. What a pixel's surroundings show."""
    C = C.astype(np.float32); t, h, w = C.shape; f = [np.ones_like(C)]
    for s in (3, 5, 9, 17):
        f.append(maximum_filter(C, size=(1, s, s), mode="nearest")); f.append(uniform_filter(C, size=(1, s, s), mode="nearest"))
    for s in (8, 16):
        P = np.pad(C, ((0, 0), (0, -h % s), (0, -w % s))); a, b = P.shape[1] // s, P.shape[2] // s
        f.append(np.repeat(np.repeat(P.reshape(t, a, s, b, s).max((2, 4)), s, 1), s, 2)[:, :h, :w])
    return np.stack(f + [np.sqrt(x) for x in f[1:]], -1)

def ground(Y):
    y = Y.reshape(len(Y), -1); m = np.median(y, 1)[:, None]; k = np.abs(y - m) <= 6
    return m[:, 0].astype(np.float32), (np.where(k, y, 0).sum(1) / np.maximum(k.sum(1), 1)).astype(np.float32), k.mean(1).astype(np.float32)

class Side:
    """One end of the scale. Y is turned over for the bright end, so that 'under black' always means under 16."""
    def __init__(s): s.n = s.d = s.f = s.G = s.B = None; s.count = []; s.depth = []; s.ss = 0.
    def add(s, Y, half, model):
        D = np.where(Y < 16, 16 - Y.astype(np.int16), 0); s.count.append((D > 0).mean((1, 2))); s.depth.append(D.mean((1, 2)))
        K = Y <= 16
        if s.n is None: h, w = Y.shape[1:]; s.n = np.zeros((2, h, w)); s.d = np.zeros((2, h, w))
        s.n[half] += K.sum(0); s.d[half] += D.sum(0)
        if model and K.any():
            F = features(np.where(K, 0, np.clip(Y, 16, 235).astype(np.int16) - 16)); q = F.shape[-1]
            if s.f is None: s.f = np.zeros((2,) + Y.shape[1:] + (q,)); s.m = np.zeros((2,) + Y.shape[1:]); s.e = np.zeros((2,) + Y.shape[1:]); s.G = np.zeros((q, q)); s.B = np.zeros(q)
            s.f[half] += np.einsum("thwq,thw->hwq", F, K.astype(np.float32)); s.m[half] += K.sum(0); s.e[half] += D.sum(0)
            A = F[K].astype(np.float64); b = D[K].astype(np.float64); s.G += A.T @ A; s.B += A.T @ b; s.ss += (b ** 2).sum()
    def end(s, k):
        o = {k + "count": np.concatenate(s.count).astype(np.float32), k + "depth": np.concatenate(s.depth).astype(np.float32), k + "n": s.n, k + "d": s.d}
        if s.f is not None:
            c = np.linalg.lstsq(s.G + 1e-6 * np.trace(s.G) / len(s.B) * np.eye(len(s.B)), s.B, rcond=None)[0]; N = s.G[0, 0]
            sse = s.ss - 2 * c @ s.B + c @ s.G @ c; sst = s.ss - s.B[0] ** 2 / N
            o |= {k + "share": 1 - sse / sst if sst > 0 else np.nan, k + "m": s.m, k + "e": s.e, k + "p": np.einsum("ahwq,q->ahw", s.f, c)}
        return o

def scan(p, first=None, most=60000):
    lo, hi = Side(), Side(); g = []; uv = []; ext = []; t = 0
    c, w, h = size(p); n = 64
    total = first or 10 ** 9
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", p], capture_output=True, text=True).stdout.strip()
    step = max(1, int(np.ceil(min(total, float(r) * 30 if r not in ("", "N/A") else 0) * w * h / 2500 / most)))  # the model reads every step-th block of 64 frames
    for Y, U, V in frames(p, n, first):
        b = t // n; half = b // step % 2 if step > 1 else b % 2; use = b % step == 0
        md, mean, k = ground(Y); g.append(np.stack([md, mean, k, np.median(U.reshape(len(U), -1), 1), np.median(V.reshape(len(V), -1), 1)], 1)); ext.append(np.stack([Y.min((1, 2)), Y.max((1, 2))], 1))
        uv.append(np.stack([((x < 16) | (x > 240)).mean((1, 2)) for x in (U, V)], 1)); lo.add(Y, half, use); hi.add(251 - Y.astype(np.int16), half, use); t += len(Y)
    return dict(frames=t, codec=c, ground=np.concatenate(g).astype(np.float32), ext=np.concatenate(ext), uv=np.concatenate(uv).astype(np.float32), **lo.end("lo_"), **hi.end("hi_"))

if __name__ == "__main__":
    np.savez_compressed(sys.argv[2], **scan(sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else None))
