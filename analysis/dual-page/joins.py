"""Neighbouring triangles of DUAL whose corners meet EXACTLY, in two copies, to set beside mnat's count of 3,959 against 22 (findings.jsonl, shared_s_quad_cut_and_dual_mixed_faces).
From the project folder: nice PYTHON -B analysis/dual-page/joins.py MP4COLOURS > analysis/dual-page/joins.txt
MP4COLOURS holds rar-0.rgb to rar-8.rgb: the mean colour of every frame of the nine MP4 files in the archive of 2023, at 30 frames a second with missing frames filled by the one before. Copy 1 is the WebM of 2019, viewer/composites/series.
A = the first triangle's corners 1 2 3, B = the next one's. Way 1 (1 2 3, 3 4 1): B1 = A3 and B3 = A1. Way 2 (1 2 3, 1 3 4): B1 = A1 and B2 = A3. Only pairs in which both triangles have three different corners."""
import sys, numpy as np
def read(names): return np.concatenate([np.fromfile(n, np.uint8).reshape(-1, 3) for n in names]).astype(int)
def count(P):
    T = P[:len(P) // 3 * 3].reshape(-1, 3, 3); eq = lambda u, v: (u == v).all(1); A, B, C = T.transpose(1, 0, 2); ok = ~(eq(A, B) | eq(B, C) | eq(A, C)); p = ok[:-1] & ok[1:]
    one = p & eq(C[:-1], A[1:]) & eq(A[:-1], C[1:]); two = p & eq(A[:-1], A[1:]) & eq(C[:-1], B[1:]); k = np.flatnonzero(one)
    return "triangles %d, with three different corners %d, pairs of those %d | way 1: %d, way 2: %d (%.0f to 1) | first triangle of way 1 even %d, odd %d; in a chain of three %d" % (len(T), ok.sum(), p.sum(), one.sum(), two.sum(), one.sum() / max(two.sum(), 1), (k % 2 == 0).sum(), (k % 2).sum(), (one[:-1] & one[1:]).sum())
web = read([f"viewer/composites/series/dual-{i}.rgb" for i in range(10)]); mp4 = read([f"{sys.argv[1]}/rar-{i}.rgb" for i in range(9)])
for name, a in (("WebM, all ten videos", web), ("WebM, DUAL 0 to 8", web[:1080000]), ("MP4 of 2023, DUAL 0 to 8", mp4)):
    d = a[::2]; print(name, "| different colours", len(np.unique(d, axis=0)))
    for off in (0, 1, 2): print("   groups begun %d points late: %s" % (off, count(d[off:])))
    rng = np.random.default_rng(1); T = d[:len(d) // 3 * 3].reshape(-1, 3, 3); print("   control, triangles in random order:", count(T[rng.permutation(len(T))].reshape(-1, 3)))
    if len(a) <= 1080000: print("   second frame of each point:", count(a[1::2]))
# The coder of a video keeps small moves mostly as brightness, so that three near points can fall on one line along grey, and the next three run back along it. That looks like way 1 without any mesh (analysis/dual-faces/CHECKS.txt, "FAULT FOUND").
# So once more, only with triangles whose corners do not lie on a line (sine of the angle at the first corner over 0.3) and with a second corner that is not the same in both.
print("\nWITHOUT TRIANGLES ON A LINE")
def strict(P):
    T = P[:len(P) // 3 * 3].reshape(-1, 3, 3); e = lambda u, v: (u == v).all(1); u, v = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; n = np.linalg.norm(u, axis=1) * np.linalg.norm(v, axis=1); ok = np.linalg.norm(np.cross(u, v), axis=1) > .3 * np.maximum(n, 1e-9); ok &= n > 0
    A, B, C = T.transpose(1, 0, 2); p = ok[:-1] & ok[1:] & ~e(B[:-1], B[1:]); side = [(0, 1), (1, 2), (2, 0)]; r = {}
    for i, (a, b) in enumerate(side):
        for k, (c, d) in enumerate(side):
            r[f"{a+1}{b+1}-{c+1}{d+1} same way"] = int((p & e(T[:-1, a], T[1:, c]) & e(T[:-1, b], T[1:, d])).sum()); r[f"{a+1}{b+1}-{d+1}{c+1} opposite way"] = int((p & e(T[:-1, a], T[1:, d]) & e(T[:-1, b], T[1:, c])).sum())
    k = np.flatnonzero(p & e(C[:-1], A[1:]) & e(A[:-1], C[1:])); return "triangles kept %d, pairs %d | all 18 ways to share a side: %s | way 1 even %d, odd %d" % (ok.sum(), p.sum(), sorted(r.items(), key=lambda x: -x[1])[:6], (k % 2 == 0).sum(), (k % 2).sum())
for name, a in (("WebM, all ten videos", web), ("MP4 of 2023, DUAL 0 to 8", mp4)):
    for off in (0, 1, 2): print(name, "| groups begun %d points late:" % off, strict(a[::2][off:]))
