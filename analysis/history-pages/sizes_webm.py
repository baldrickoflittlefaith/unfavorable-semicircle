#!/usr/bin/env python3
"""The picture-size test of sizes.py for WebM files.   nice python3 -B analysis/history-pages/sizes_webm.py > analysis/history-pages/sizes_webm.txt
Reads the size in the file header (PixelWidth, PixelHeight) and every size stated in the picture data itself:
each VP8 or VP9 key frame, each VP9 intra-only frame, and each VP9 frame that states a new size instead of taking that of an earlier frame.
Frames packed together in one block (VP9 superframes) are taken apart. "--test" checks the reader on a file whose stated size was changed by hand."""
import collections, glob, mmap, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ID = lambda b, p: (n := 9 - b[p].bit_length(), int.from_bytes(b[p:p + n], "big"))
def size(b, p):
    n = 9 - b[p].bit_length(); v = int.from_bytes(b[p:p + n], "big") & ((1 << 7 * n) - 1)
    return n, None if v == (1 << 7 * n) - 1 else v
INTO = {0x18538067, 0x1654AE6B, 0xAE, 0xE0, 0x1F43B675, 0xA0}  # Segment, Tracks, TrackEntry, Video, Cluster, BlockGroup
def walk(b, p, z):
    while p < z - 1:
        if not b[p]: return
        n, k = ID(b, p); m, v = size(b, p + n); q = p + n + m; e = z if v is None else min(q + v, z)
        if k in INTO:
            yield k, q, e
            if v is None: p = q; continue   # length not given: go on inside it
            yield from walk(b, q, e)
        else: yield k, q, e
        p = e
class Bits:
    def __init__(s, d): s.v = int.from_bytes(d, "big"); s.n = len(d) * 8
    def __call__(s, k): s.n -= k; return (s.v >> s.n) & ((1 << k) - 1)
def vp9(d):
    r = Bits(d); assert r(2) == 2; prof = r(1) | r(1) << 1
    if prof == 3: r(1)
    if r(1): return "repeat", None
    inter, show, err = r(1), r(1), r(1)
    def colour():
        if prof >= 2: r(1)
        if r(3) != 7:
            r(1)
            if prof in (1, 3): r(3)
        elif prof in (1, 3): r(1)
    if not inter:
        assert r(24) == 0x498342; colour(); return "key", (r(16) + 1, r(16) + 1)
    intra = 0 if show else r(1)
    if not err: r(2)
    if intra:
        assert r(24) == 0x498342
        if prof: colour()
        r(8); return "intra", (r(16) + 1, r(16) + 1)
    r(8 + 12)
    for _ in range(3):
        if r(1): return "same", None
    return "new size", (r(16) + 1, r(16) + 1)
def vp8(d):
    if d[0] & 1: return "same", None
    assert d[3:6] == b"\x9d\x01\x2a"; return "key", ((d[6] | d[7] << 8) & 0x3FFF, (d[8] | d[9] << 8) & 0x3FFF)
def parts(b, q, e):
    c = b[e - 1]
    if c & 0xE0 == 0xC0:
        n, m = (c & 7) + 1, (c >> 3 & 3) + 1; i = e - 2 - n * m
        if i >= q and b[i] == c:
            for j in range(n):
                w = int.from_bytes(b[i + 1 + j * m:i + 1 + (j + 1) * m], "little")
                if w: yield q, q + w
                q += w
            return
    yield q, e
def read(f, change=None):
    with open(f, "rb") as h:
        b = mmap.mmap(h.fileno(), 0, access=mmap.ACCESS_READ) if change is None else change(bytearray(h.read()))
        W, H, codec, video, num, kinds, S = [], [], None, None, None, collections.Counter(), collections.Counter(); track = {}
        for k, q, e in walk(b, 0, len(b)):
            if k == 0xAE: track = {}
            elif k == 0xD7: num = int.from_bytes(b[q:e], "big")
            elif k == 0x86 and bytes(b[q:q + 2]) == b"V_": codec = bytes(b[q:e]).decode()
            elif k == 0xB0: W.append(int.from_bytes(b[q:e], "big")); video = num
            elif k == 0xBA: H.append(int.from_bytes(b[q:e], "big"))
            elif k in (0xA3, 0xA1):
                n, t = size(b, q)
                if t != video: continue
                assert not b[q + n + 2] & 6; q += n + 3     # no lacing
                for x, y in (parts(b, q, e) if codec == "V_VP9" else [(q, e)]):
                    kind, s = (vp9 if codec == "V_VP9" else vp8)(bytes(b[x:min(y, x + 32)])); kinds[kind] += 1
                    if s: S[s] += 1
        return codec, list(zip(W, H)), kinds, S
if __name__ == "__main__":
    F = sorted({os.path.realpath(f) for f in glob.glob(R + "/**/*.webm", recursive=True)})
    if "--test" in sys.argv:
        def plant8(b): i = b.rfind(b"\x9d\x01\x2a"); b[i + 3:i + 5] = b"\xc8\x00"; return b
        def plant9(b):
            i = b.rfind(b"\x49\x83\x42"); v = int.from_bytes(b[i + 3:i + 12], "big"); s = 72 - 4 - 16; b[i + 3:i + 12] = (v & ~(0xFFFF << s) | 0xC7 << s).to_bytes(9, "big"); return b
        for codec, plant in (("V_VP8", plant8), ("V_VP9", plant9)):
            f = next(f for f in sorted(F, key=os.path.getsize) if codec.encode() in open(f, "rb").read(5000)); print(codec, os.path.basename(f)); print("  as saved ", *read(f)[1:])
            print("  last key frame changed to a width of 200:", *read(f, plant)[1:])
        sys.exit()
    want = ("RETIO", "CRIMP", "CLEAN"); T = collections.Counter(); N = collections.Counter()
    for f in sorted(F, key=lambda f: not any(w in f for w in want)):
        name = os.path.relpath(f, R)
        try: codec, D, kinds, S = read(f)
        except Exception as x: T["could not be read"] += 1; print("UNREAD", name, type(x).__name__, x, flush=True); continue
        ok = len(D) == 1 and set(S) == set(D); T[codec, D[0] if D else None, "every stated size equal" if ok else "OTHER"] += 1; N.update(kinds)
        if not ok or any(w in f for w in want): print("agrees" if ok else "OTHER ", os.path.basename(name), codec, "header", D, "| frames", dict(kinds), "| sizes stated in them", dict(S), flush=True)
    print(len(F), "files"); [print("  ", *k if isinstance(k, tuple) else [k], v) for k, v in T.most_common()]; print("frames by kind", dict(N))
