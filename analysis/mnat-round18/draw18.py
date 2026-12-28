"""draw18.py OUT.png: test A3, the candidates drawn in rows of the distance found. python -B draw18.py OUT.png > draw18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s, subprocess
from PIL import Image, ImageDraw
C = [("♐FORM 2", 0, 456, 2048), ("♐FORM 1", 0, 2192, 256), ("♐LOCK", 1, 1100, 10855), ("♐LOCUS 6", 0, 24, 2449), ("♐LOCUS 11", 0, 15600, 491), ("RELOCK", 1, 532, 723), ("RATE", 0, 272, 10232), ("⊕BELT 0", 1, 208, 14435), ("⊕BELT 14", 1, 168, 1992), ("⊕BELT 20", 0, 84, 17322), ("⊕BELT 1", 1, 332, 386), ("♐BROAD 0", 0, 1360, 646), ("♐BROTHER 0", 0, 164, 9450), ("♐BROTHER 17", 0, 40, 7762), ("♐BROTHER 18", 0, 188, 4688), ("♐COEF", 0, 4, 268), ("♐DUAL 0", 0, 328, 1012), ("♐GOLDEN", 0, 4656, 1131), ("♐HARVEST", 0, 24432, 6653), ("♐HARVEST", 0, 12000, 285), ("JALVINSACH", 0, 1196, 819), ("♐NEO", 0, 92, 300), ("♐GEN", 1, 1392, 292), ("♐N_ BRILL", 0, 4656, 457), ("♐SLIM 0", 0, 0, 986), ("9tj_mZ8aAaE", 0, 4, 804), ("ti-dVW442Q4", 0, 0, 552)]
I = s.items(); T = []; R = s.R
def like(x, L, k):   # likeness of rows k apart, at a length with parts of a sample
    n = int(min(len(x) - k * L - 2, 3 * R)); i = np.arange(n) + k * L; j = i.astype(int); y = x[j] * (1 - (i - j)) + x[j + 1] * (i - j); return float(np.corrcoef(x[:n], y)[0, 1])
for n, ch, t, L in C:
    f = [i for i in I if i[0].startswith(n)][0][1]; b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-t", "24", "-i", str(f), "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; x = np.frombuffer(b, "<f4").reshape(-1, 2)[:, ch].astype("f8")
    k = max(1, min(6, int(6 * R / L))); G = np.linspace(L * (1 - .004), L * (1 + .004), 161); q = max(G, key=lambda v: like(x, v, k)); a = [like(x, q, m) for m in (1, 2, 4, 8, 16) if m * q < 14 * R]; h = min(240, int(len(x) / q) - 1); m = np.arange(h)[:, None] * q + np.arange(int(q)); P = x[m.astype(int)]
    lo, hi = np.percentile(P, (1, 99)); im = Image.fromarray((np.clip((P - lo) / (hi - lo + 1e-9), 0, 1) * 255).astype(np.uint8)).resize((300, 240), Image.BOX); c = Image.new("RGB", (300, 258), (12, 12, 12)); c.paste(im.convert("RGB"), (0, 18)); ImageDraw.Draw(c).text((3, 3), "%s side %d %d s, %.2f" % (n.replace("♐", "").replace("⊕", "+"), ch, t, q), fill=(225, 225, 225)); T.append(c); print("%s side %d at %d s: rows of %.2f samples (%.3f ms), %d drawn; likeness 1, 2, 4, 8, 16 rows apart: %s" % (n, ch, t, q, q / R * 1e3, h, " ".join("%.2f" % v for v in a)))
w = 6; S = Image.new("RGB", (w * 306, (len(T) + w - 1) // w * 264), (12, 12, 12))
for i, c in enumerate(T): S.paste(c, (i % w * 306, i // w * 264))
S.save(sys.argv[1])
