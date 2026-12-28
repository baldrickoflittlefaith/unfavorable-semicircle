"""Checks chosen AFTER seeing runs.txt and dots.txt, to explain what they showed.
python3 -I followup.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
print("2. Is the posted picture exactly what the video shows?")
import subprocess, glob
f = glob.glob(P + "/one-offs/first-channel/*LOCK-P5*")[0]
b = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "2", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout, np.uint8).reshape(-1, 3750)
c = Q[PIX]; M = np.array([[65.481, 128.553, 24.966], [-37.797, -74.203, 112], [112, -93.786, -18.214]]) / 255; want = c @ M.T + [16, 128, 128]
have = np.c_[np.median(b[:, :2500], 1), np.median(b[:, 2500:3125], 1), np.median(b[:, 3125:], 1)]; e = abs(have - want)
for j, k in enumerate(("brightness", "blue difference", "red difference")): print(f" {k}: within rounding (0.51) {(e[:, j] <= .51).sum()} of {N}, within 1 {(e[:, j] <= 1.01).sum()}, largest {e[:, j].max():.2f}")
old = np.round(T * 38 / 30).astype(int); print(" frames where lock_missing.py points one pixel off:", (old != PIX).sum(), "in phases", sorted(set((T[old != PIX] % 15).tolist())), "| its fit", np.corrcoef(b_ := have[:, 0], (Q[old] @ M[0]))[0, 1].round(4), "| corrected", np.corrcoef(b_, Q[PIX] @ M[0])[0, 1].round(6))
shown = np.zeros(62500, bool); shown[PIX] = True; g = Q.sum(1) / 3; gone = ~shown; Y = np.where(shown, g, 0.); W = shown * 1.
def around(a):
    A = a.reshape(250, 250); s = 0
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if dy or dx: s = s + np.roll(A, (dy, dx), (0, 1))
    return s.ravel()
E = around(Y) / around(W); cor = lambda q: np.corrcoef(g[q], E[q])[0, 1]
print(f" pixels in no frame {gone.sum()}; lit share seen {(g[shown] > 40).mean():.3f}, unseen {(g[gone] > 40).mean():.3f}; fit to surroundings seen {cor(shown):.3f}, unseen {cor(gone):.3f}")

print("3. The LOCK frames of luma 40 to 59 with no clear dot, and the bright frames with a second dark pixel")
L = b[:, :2500].astype(int); m = have[:, 0]; d = m[:, None] - L; dep = d.max(1); k = np.flatnonzero((m >= 40) & (dep < .5 * (m - 16))); print(" luma of the misses", dict(zip(*[u.tolist() for u in np.unique(m[k].astype(int), return_counts=True)])))
for i in np.flatnonzero(m >= 60):
    j = d[i].argmax(); yy, xx = np.divmod(np.arange(2500), 50); far = np.maximum(abs(xx - j % 50), abs(yy - j // 50)) > 8; q = np.where(far, d[i], 0)
    if q.max() >= 4: w = q.argmax(); p_ = d[i - 1].argmax(); print(f" frame {i}: dot ({j % 50},{j // 50}) depth {d[i].max():.0f}; second ({w % 50},{w // 50}) depth {q.max():.0f}; dot of the frame before ({p_ % 50},{p_ // 50}) depth {dep[i - 1]:.0f}")

print("4. The bar along the bottom (2 rows)")
low = L[:, 2400:].mean(1) - np.median(L[:, :2400], 1); u = b[:, 2500:3125].astype(float); v = b[:, 3125:].astype(float); cu = np.median(u[:, -25:], 1) - np.median(u[:, :-25], 1); cv = np.median(v[:, -25:], 1) - np.median(v[:, :-25], 1)
for n, z in (("brightness", low), ("blue difference", cu), ("red difference", cv)): print(f" {n}: frames where the bottom differs by 1 or more {(abs(z) >= 1).sum()}, by 2 or more {(abs(z) >= 2).sum()}, largest {abs(z).max():.1f}")

print("5. The picture's hue, lit pixels: is a pixel's colour (not its brightness) like its neighbour's?")
I = Q.reshape(250, 250, 3); K = Q.max(1).reshape(250, 250) >= 60
for n, a, c_ in (("red minus green", 0, 1), ("green minus blue", 1, 2)):
    H = I[..., a] - I[..., c_]
    for t, A, B, m_ in (("right", H[:, :-1], H[:, 1:], K[:, 1:] & K[:, :-1]), ("below", H[:-1], H[1:], K[1:] & K[:-1])): r = np.corrcoef(A[m_], B[m_])[0, 1]; print(f" {n}, {t}: n {m_.sum()}, r {r:+.4f}, chance {p_z(np.arctanh(r) * (m_.sum() - 3) ** .5):.3g}")
