#!/usr/bin/env python3
"""How many times does a saved MP4 state its picture size, and do the statements agree?   nice python3 -B analysis/history-pages/sizes.py > analysis/history-pages/sizes.txt
Reads two places in each file: the track header (tkhd) and every sample description (avc1), and counts the H.264 parameter sets (avcC).
An H.264 stream can also change size partway with a type 7 unit; analysis/video-structure/summary.txt counts those."""
import collections, glob, importlib.util, os, struct
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s = importlib.util.spec_from_file_location("nal", R + "/analysis/video-structure/nal.py"); nal = importlib.util.module_from_spec(s); s.loader.exec_module(nal)
def walk(b, a, z, path=""):
    for k, p, q, e in nal.boxes(b, a, z):
        yield path + "/" + k, q, e
        if k in ("moov", "trak", "mdia", "minf", "stbl"): yield from walk(b, q, e, path + "/" + k)
def moov(f):
    with open(f, "rb") as h:
        n = os.path.getsize(f); p = 0
        while p + 8 <= n:
            h.seek(p); size, k = struct.unpack(">I4s", h.read(8)); head = 8
            if size == 1: size = struct.unpack(">Q", h.read(8))[0]; head = 16
            elif size == 0: size = n - p
            if size < head: return None
            if k == b"moov": return h.read(size - head)
            p += size
SETS = {"first channel, clips": "archive-org/first-channel-clips/*/*.mp4", "YouTube files in the archive": "archive-org/unfavorable-semicircle-archive/extracted/*/*YouTube*/**/*.mp4",
        "Stabilitory Newing": "stabilitory-newing-*/*.mp4", "Twitter": "archive-org/unfavorable-semicircle-archive/extracted/*/Twitter/**/*.mp4"}
for name, g in SETS.items():
    F = sorted(glob.glob(os.path.join(R, g), recursive=True)); C = collections.Counter(); sizes = collections.Counter(); odd = []
    for f in F:
        b = moov(f)
        if b is None: C["no header found"] += 1; continue
        W = list(walk(b, 0, len(b))); D = []; T = [struct.unpack(">II", b[e - 8:e]) for k, q, e in W if k.endswith("/tkhd")]
        T = [(w / 65536, h / 65536) for w, h in T if w and h]; sets = 0
        for k, q, e in W:
            if k.endswith("/stsd"):
                for kind, p, x, y in nal.boxes(b, q + 8, e):
                    if kind == "avc1":
                        D.append(struct.unpack(">HH", b[x + 24:x + 28]))
                        sets += sum(b[u + 5] & 31 for kk, pp, u, v in nal.boxes(b, x + 78, y) if kk == "avcC")
        if not D: C["no H.264 picture"] += 1; continue
        same = len(set(D)) == 1 and all((w, h) == D[0] for w, h in T)
        C["one description, one parameter set, both sizes equal" if same and len(D) == 1 and sets == 1 else "other"] += 1; sizes[D[0]] += 1
        if not (same and len(D) == 1 and sets == 1): odd.append((os.path.basename(f), T, D, sets))
    print(f"{name}: {len(F)} files", dict(C), "| sizes", sizes.most_common(4)); [print("   ", *o) for o in odd[:12]]
