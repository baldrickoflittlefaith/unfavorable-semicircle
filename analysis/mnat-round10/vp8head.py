"""vp8head.py : bytes and coarseness (quantiser index, 0 fine to 127 coarse) of every frame of a VP8 video, read from the head of each packet (RFC 6386, 9.2 to 9.6)."""
import subprocess, tempfile, os, numpy as np
class Bool:
    def __init__(s, d): s.d = d; s.p = 2; s.v = (d[0] << 8 | d[1]) if len(d) > 1 else 0; s.r = 255; s.n = 0
    def bit(s, prob=128):
        sp = 1+(((s.r-1)*prob) >> 8); S = sp << 8
        if s.v >= S: o = 1; s.r -= sp; s.v -= S
        else: o = 0; s.r = sp
        while s.r < 128:
            s.v <<= 1; s.r <<= 1; s.n += 1
            if s.n == 8: s.n = 0; s.v |= s.d[s.p] if s.p < len(s.d) else 0; s.p += 1
        return o
    def lit(s, n):
        v = 0
        for _ in range(n): v = v << 1 | s.bit()
        return v
def head(d):
    key = not d[0] & 1; show = d[0] >> 4 & 1; b = Bool(d[10:] if key else d[3:])
    if key: b.lit(2)
    if b.bit():   # segments
        m, u = b.bit(), b.bit()
        if u:
            b.bit()
            for n in (7,)*4+(6,)*4:
                if b.bit(): b.lit(n); b.bit()
        if m:
            for _ in range(3):
                if b.bit(): b.lit(8)
    b.lit(1); lev = b.lit(6); b.lit(3)
    if b.bit() and b.bit():
        for _ in range(8):
            if b.bit(): b.lit(6); b.bit()
    b.lit(2); q = b.lit(7)
    for _ in range(5):
        if b.bit(): b.lit(4); b.bit()
    g = a = 0
    if not key: g, a = b.bit(), b.bit()
    return key, show, q, 1 if key else g, 1 if key else a
def frames(f, t=0, n=None):
    """-> array: time, bytes, key, shown, quantiser, golden renewed, alt-ref renewed"""
    with tempfile.TemporaryDirectory() as T:
        o = os.path.join(T, "x.ivf"); subprocess.run(["ffmpeg", "-nostdin", "-v", "fatal", "-copyts", "-ss", str(t), "-i", f, "-map", "0:v:0", "-c", "copy"]+(["-frames:v", str(n)] if n else [])+["-f", "ivf", o], stdin=subprocess.DEVNULL); d = open(o, "rb").read()
    num, den = int.from_bytes(d[16:20], "little"), int.from_bytes(d[20:24], "little"); p = 32; R = []
    while p+12 <= len(d): s = int.from_bytes(d[p:p+4], "little"); u = int.from_bytes(d[p+4:p+12], "little"); x = d[p+12:p+12+s]; p += 12+s; R.append((u*den/num, s, *head(x))) if s > 3 else R.append((u*den/num, s, 0, 1, -1, 0, 0))
    return np.array(R)
