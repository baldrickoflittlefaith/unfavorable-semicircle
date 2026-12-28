"""Reads the quantizer (coarseness, 0 fine to 127 coarse) from the header of every VP8 key frame. python3 analysis/under-black/header.py VIDEO..."""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames
class Bits:
    def __init__(s, b): s.b = b; s.p = 2; s.v = b[0] << 8 | b[1]; s.r = 255; s.c = 0
    def get(s):
        S = (1 + ((s.r - 1) * 128 >> 8)) << 8
        if s.v >= S: o = 1; s.r -= S >> 8; s.v -= S
        else: o = 0; s.r = S >> 8
        while s.r < 128:
            s.v <<= 1; s.r <<= 1; s.c += 1
            if s.c == 8: s.c = 0; s.v |= s.b[s.p] if s.p < len(s.b) else 0; s.p += 1
        return o
    def lit(s, n):
        x = 0
        for _ in range(n): x = 2 * x + s.get()
        return x
    def opt(s, n): return (lambda x: -x if s.get() else x)(s.lit(n)) if s.get() else 0
def quantizer(d):
    b = Bits(d[10:]); b.lit(2)
    if b.get():
        m = b.get()
        if b.get(): b.get(); [b.opt(7) for _ in range(4)]; [b.opt(6) for _ in range(4)]
        if m: [b.lit(8) if b.get() else 0 for _ in range(3)]
    b.lit(10)
    if b.get() and b.get(): [b.opt(6) for _ in range(8)]
    b.lit(2); return b.lit(7)
for p in sys.argv[1:]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=flags,pos,size", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.split(); f = open(p, "rb"); L = []; t = 0
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-map", "0:v:0", "-c", "copy", "-f", "ivf", "-"], capture_output=True).stdout; i = 32; q = []; T = []
    while i + 12 <= len(raw):
        n = int.from_bytes(raw[i:i + 4], "little"); d = raw[i + 12:i + 12 + n]; i += 12 + n
        if n and not d[0] & 1: q.append(quantizer(d)); T.append(t)
        t += 1
    print(os.path.basename(p), len(q), "key frames, quantizer", min(q), "to", max(q), "middle", int(np.median(q)), "| first ones:", list(zip(T, q))[:24])
