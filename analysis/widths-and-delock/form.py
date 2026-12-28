"""FORM: exact width, whether the three videos continue each other, and the joined picture."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
X = [rgb(f"form-{i}") for i in range(3)]; J = np.concatenate(X)
W = np.arange(1500, 1900.001, .01); ac = autocorr(J, 120000)
def comb(ac, w, m): l = np.rint(np.arange(1, m + 1)[:, None] * w).astype(int); return ac[l].mean(0)
for n, a, m in [(f"FORM {i}", autocorr(x, 60000), 30) for i, x in enumerate(X)] + [("all three joined", ac, 60)]:
    s = comb(a, W, m); o = np.argsort(-s); far = s[np.abs(W - W[o[0]]) > 3]; print(f"{n}: best width {W[o[0]]:.2f} of {len(W)} between 1500 and 1900, likeness {s[o[0]]:.3f}; best more than 3 away {far.max():.3f}, middle {np.median(far):.3f}, spread {far.std():.4f}")
w = 1664
def col(x): k = np.arange(len(x)) % w; return np.stack([np.bincount(k, x[:, c], w) / np.bincount(k, minlength=w) for c in range(3)], 1)
C = [col(x) for x in X]
for i in (1, 2):
    s = np.array([np.corrcoef(C[0].ravel(), np.roll(C[i], k, 0).ravel())[0, 1] for k in range(w)]); print(f"FORM {i} lines up with FORM 0 when moved {s.argmax()} along (likeness {s.max():.3f}, best elsewhere {np.delete(s, np.arange(s.argmax() - 40, s.argmax() + 41) % w).max():.3f}); exact continuation needs {len(X[0]) * i % w}")
f = lambda x: x - col(J)[np.arange(len(x)) % w]      # does the row above matter beyond the column average?
print(f"{len(J)} colours = {len(J) / w:.2f} rows; one video = {len(X[0]) / w:.2f} rows; a square would need {w * w / len(X[0]):.2f} videos, 16:9 (936 rows) {w * 936 / len(X[0]):.2f}, 4:3 (1248 rows) {w * 1248 / len(X[0]):.2f}")
R = -(-len(J) // w); im = np.zeros((R * w, 3), np.uint8); im[:len(J)] = J; Image.fromarray(im.reshape(R, w, 3)).save(HERE + "/pictures/form-1664.png"); im = im.reshape(R, w, 3); Image.fromarray(im[:, 1590:]).resize((74 * 8, R * 8), 0).crop((0, 0, 592, 800)).save(HERE + "/pictures/form-right-edge.png")
