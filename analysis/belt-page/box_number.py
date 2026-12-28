"""box_number.py STRANDS.pkl PUB.pkl OUT.png : a number of a box as read from BELT 0, against the public number and against the nearest wrong one.
The reading is scaled by a straight line (two values) to each number, so that the wrong one has the same chance."""
import pickle, re, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
st = pickle.load(open(sys.argv[1], "rb")); pub = pickle.load(open(sys.argv[2], "rb")); G = set()
for r in pub: G |= set(re.findall(rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", bytes(r[1])))
G = sorted(G); C = np.frombuffer(b"".join(G), "u1").reshape(-1, 32).astype("f8")
def read(n, a):
    m = np.nanmedian(st[n]["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); return m[p::2][a:a + 32]
def fit(h, c): A = np.c_[h, np.ones(32)]; k = np.linalg.lstsq(A, c, rcond=None)[0]; return A @ k
z = lambda a: (a - a.mean(-1, keepdims=True)) / a.std(-1, keepdims=True)
for n, a in ((8, 688), (8, 1507), (8, 2319), (25, 891), (25, 3116), (60, 247)):
    h = read(n, a); s = z(C) @ z(h) / 32; o = np.argsort(-s)[:4]
    print("strand", n, "place", a, *(" | %s likeness %.3f, mean miss %.1f units, exact signs %d" % (G[j].decode(), s[j], abs(fit(h, C[j]) - C[j]).mean(), sum(np.array(sorted(b"0123456789ABCDEF"))[abs(np.array(sorted(b"0123456789ABCDEF"))[None] - fit(h, C[j])[:, None]).argmin(1)] == C[j])) for j in o))
n, a = 8, 2319; h = read(n, a); s = z(C) @ z(h) / 32; o = np.argsort(-s)
f = lambda k, b="": ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans%s.ttf" % b, k); W, L, S = 1000, 20, 30
im = Image.new("RGB", (W, 960), "#0c0c0c"); d = ImageDraw.Draw(im); y0 = 0
for j, col, lab in ((o[0], "#5cc8ff", "The public number"), (o[1], "#ff9d4d", "The nearest wrong one of 60,037")):
    v = fit(h, C[j]); Y = lambda q: y0 + 340 - (q - 44) * 8.0
    d.text((L, y0 + 12), lab, fill=col, font=f(36, "-Bold")); d.text((L, y0 + 58), "likeness %.2f, miss %.1f units a sign" % (s[j], abs(v - C[j]).mean()), fill="#d0d0d0", font=f(34))
    for i in range(32):
        x = L + i * S
        d.line((x + S / 2, Y(C[j][i]), x + S / 2, Y(v[i])), fill="#777777", width=3)
        d.rectangle((x + 3, Y(C[j][i]) - 4, x + S - 3, Y(C[j][i]) + 4), fill=col)
        d.ellipse((x + S / 2 - 8, Y(v[i]) - 8, x + S / 2 + 8, Y(v[i]) + 8), fill="#ffffff")
        t = chr(int(C[j][i])); k = f(34); k = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono.ttf", 36); d.text((x + S / 2, y0 + 390), t, fill=col, font=k, anchor="mm")
    y0 += 440
d.text((L, 895), "White: read from ⊕BELT 0.   Bars: the number", fill="#d0d0d0", font=f(34)); im.save(sys.argv[3])
