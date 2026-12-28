"""Second check, written apart from the other scripts, of three claims: (1) a clip of POINT holds 44 colours, one for every three frames; (2) six colours in a row are the corners 1 2 3 3 4 1 of one face; (3) sixteen faces make one larger face.
   python lead_faces.py CLIP"""
import sys, subprocess, re, numpy as np
from PIL import Image
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].astype(float); ok = T[:, 3] > 0; C = T[:, :3]
n = len(C); eq = lambda a, b: (np.abs(C[a] - C[b]).max(1) == 0)
print("places", n, "known", ok.sum())
for s in range(6):
    g = np.arange(s, n - 6, 6); g = g[ok[g[:, None] + np.arange(6)].all(1)]; print("groups of six from place", s, ": 3rd = 4th and 1st = 6th in %.1f%%" % (100 * (eq(g + 2, g + 3) & eq(g, g + 5)).mean()))
m = n // 6; F = C[:m * 6].reshape(m, 6, 3); K = ok[:m * 6].reshape(m, 6).all(1); M = F[:, [0, 1, 2, 4]].mean(1); d = np.linalg.norm(np.diff(M, axis=0), axis=1); k = K[1:] & K[:-1]
print("faces", m, "  middle step from face j to j+1 by j mod 16:", [round(float(np.median(d[i::16][k[i::16]])), 1) for i in range(16)])
print("the same with groups of 15 and 17: last value", [[round(float(np.median(d[i::p][k[i::p]])), 1) for i in range(p)][-1] for p in (15, 17)])
for f in sys.argv[1:]:
    w = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    V = np.frombuffer(w, np.uint8).reshape(-1, 3).astype(float); st = np.abs(np.diff(V, axis=0)).max(1)
    v = V[1::3][:44]; R = C[:5819 * 44].reshape(5819, 44, 3); e = np.abs(R[:, :len(v)] - v).mean((1, 2)); o = np.argsort(e)[:2]      # which number of the picture is this clip? (names are dates)
    print("clip of", len(V), "frames; mean change from frame i to i+1 by i mod 3:", [round(float(st[i::3].mean()), 2) for i in range(3)], " nearest number in the picture", o[0] + 1, "miss %.1f, next %d %.1f" % (e[o[0]], o[1] + 1, e[o[1]]))
    print("   clip   ", v[:7].astype(int).tolist()); print("   picture", R[o[0], :7].astype(int).tolist())
