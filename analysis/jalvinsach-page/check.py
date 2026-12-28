"""Three small checks for the page of JALVINSACH; CHECKS.txt says what for. From the project folder:
PYTHON -B analysis/jalvinsach-page/check.py > analysis/jalvinsach-page/check.txt      (numpy, Pillow)"""
import sys, re; sys.path.insert(0, "analysis/jalvinsach-whole")
import numpy as np; from PIL import Image
from common import J, H, GRID, LINES, lit
rng = np.random.default_rng(1)
# a
grey = lit & (J.max(2) - J.min(2) <= 24); u = ~GRID; u[LINES + [870]] = False
R = np.arange(1, 251); C = np.arange(1, 1001)
def by12(v, n): return np.array([v[n % 12 == k].mean() for k in range(12)])
print("a. grey and white dots a row, by row number modulo 12 (0 to 11), grid lines left out")
for a, b in ((2, 250), (2, 84), (85, 167), (168, 250)):
    m = by12(grey[a - 1:b][:, u].sum(1), R[a - 1:b]); print("   rows %d to %d:" % (a, b), np.round(m, 1), "highest at", m.argmax(), "; over the middle of the others %.1f times" % (m.max() / np.median(np.delete(m, m.argmax()))))
m = by12(lit[1:].sum(0), C); print("   lit pixels a column, by column number modulo 12:", np.round(m, 1), "highest at", m.argmax())
# b
T = np.tile(H, 5); e = lit[0, 900:]; w = np.flatnonzero(e); p = np.split(w, np.flatnonzero(np.diff(w) > 1) + 1); L = [len(x) for x in p]
print("b. row 1, columns 901 to 1000: lit at", (w + 901).tolist(), "; colours", J[0, 900 + w].min(0), "to", J[0, 900 + w].max(0))
W = np.stack([np.roll(T, s)[1600:1700] for s in range(-25, 26)])      # the marks over columns 901 to 1000 at each shift
f = lambda x: (W[:, x].mean(1)).min()
def place():
    while 1:
        e = np.zeros(102, bool); ok = True
        for l in rng.permutation(L):
            s = rng.integers(1, 101 - l + 1)
            if e[s - 1:s + l + 1].any(): ok = False; break
            e[s:s + l] = True
        if ok: return np.flatnonzero(e[1:101])
z = np.array([f(place()) for _ in range(10000)]); print("   lowest share on white marks at a shift of -25 to 25: %.2f (shift %d); 10,000 random places as low: %.3f" % (f(w), W[:, w].mean(1).argmin() - 25, (z <= f(w) + 1e-9).mean()))
q = J[1:29, 900:]; l = q.max(2) >= 50; wh = q.min(2) > 177; print("   rows 2 to 29, same columns: %d lit, of which %d white; row 1: %d lit, %d white; rows 2 to 250: %d of %d" % (l.sum(), wh.sum(), len(w), (J[0, 900:].min(1) > 177).sum(), (J[1:, 900:].min(2) > 177).sum(), lit[1:, 900:].sum()))
# c
c = np.asarray(Image.open("sources/community-wiki/docs/JALVINSACH_composite.png").convert("RGB")).reshape(-1, 3)[:, ::-1].astype(int); v = J.reshape(-1, 3); d = 0; o = []
for i in range(0, 248800 - 200, 100):                                 # pieces of 200 pixels; each may lie up to 6 frames further on than the last
    s = [np.abs(v[i + k:i + k + 200] - c[i:i + 200]).mean() if i + k + 200 <= 250000 else 999 for k in range(d, d + 7)]; b = int(np.argmin(s)); far = np.median(s)
    if s[b] < .6 * far: d += b
    o.append((i, d, s[b] / max(far, .1)))
o = np.array(o); k = np.polyfit(o[:, 0], o[:, 1], 1); r = o[:, 1] - np.polyval(k, o[:, 0])
print("c. community picture: frames missing before its pixel 0, 50,000, 100,000, 150,000, 200,000, 248,500:", [int(o[j, 1]) for j in (0, 500, 1000, 1500, 2000, len(o) - 1)], "; difference there %.2f of that at a wrong place" % np.median(o[:, 2]))
print("   one frame in %.1f missing, evenly (furthest from the line %.1f frames); a row of 1,000 is left with %.2f pixels; last lit pixel %d of the picture is %d of the video" % (1 / k[0] + 1, abs(r).max(), 1000 / (1 + k[0]), np.flatnonzero(c.max(1) > 60)[-1], np.flatnonzero(v.max(1) > 60)[-1]))
# measured again
t = open("analysis/jalvinsach-whole/mask.txt").read(); s = eval(re.search(r"rows 2 to 44: (\[.*?\])", t)[1]); on = al = 0
for r in range(1, 29): m = np.roll(T, s[r - 1])[700:1700] == 1; on += lit[r][m].sum(); al += lit[r].sum()
print("again: rows 2 to 29, dots on white marks %d of %d, %.3f; shifts of rows 2 to 44 from %d to %d" % (on, al, on / al, min(s), max(s)))
b = np.array(eval(re.search(r"shifts of rows 2 to 250: (\[.*?\])", open("analysis/jalvinsach-whole/put_back2.txt").read())[1])); print("   shifts of rows 45 to 250 as estimated: %d to %d, %d of 206 at the limit of 25; middle distance %.0f" % (b[43:].min(), b[43:].max(), (abs(b[43:]) == 25).sum(), np.median(abs(b[43:]))))
a = lambda k: np.corrcoef(lit.reshape(-1)[1000:-k], lit.reshape(-1)[1000 + k:])[0, 1]; print("   dots on white marks, columns 1 to 700 from the first mark on: %d of %d" % tuple(np.sum([[lit[r][max(0, s[r - 1]):s[r - 1] + 700][H[max(0, -s[r - 1]):] == 1].sum(), lit[r][max(0, s[r - 1]):s[r - 1] + 700].sum()] for r in range(1, 29)], 0)))
print("   likeness of lit and dark %d, %d, %d, %d frames apart:" % (500, 995, 1000, 2000), np.round([a(k) for k in (500, 995, 1000, 2000)], 3))
