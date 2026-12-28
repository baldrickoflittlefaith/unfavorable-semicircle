"""header.py VDIR: file headers among the decoded half bytes of SLIM's right side. Marks in CHECKS.txt."""
import sys, numpy as np
T = {"WAV": b"RIFF????WAVEfmt \x10\0\0\0\1\0\1\0", "AIFF": b"FORM????AIFFCOMM\0\0\0\x12\0\1", "DDS": b"DDS \x7c\0\0\0", "BMP": b"BM????\0\0\0\0\x36\0\0\0\x28\0\0\0", "PNG": b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR", "PLY": b"ply\nformat binary_little_endian 1.0\n", "OBJ": b"\nv 0."}
g = np.random.default_rng(3)
for nm in ("SLIM0", "SLIM1"):
    c = np.load(f"{sys.argv[1]}/{nm}.c.npy").astype(int); off = 1 if nm == "SLIM0" else 0
    for name, t in T.items():
        b = np.frombuffer(t, "u1").astype(int); w = np.repeat(b != 63, 2); h = np.stack([b >> 4, b & 15], 1).ravel()
        def score(h): return sum((c[i:len(c)-len(h)+i+1] == h[i]).astype(int) for i in np.flatnonzero(w))[off::2]/w.sum()
        s = score(h); o = np.flatnonzero(b != 63); m = []
        for _ in range(20): q = b.copy(); q[o] = g.permutation(b[o]); m.append(score(np.stack([q >> 4, q & 15], 1).ravel()).max())
        print(nm, name, "best agreement %.2f at %.2f s" % (s.max(), (s.argmax()*2+off)/285), "| 20 mixtures: %.2f to %.2f" % (min(m), max(m)))
