"""Letters not fitted to pixels, at whole-pixel widths, on HARVEST's sentence only. python -B analysis/golden-line/ways2.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from ways import *
def draw5(t, p, s, fx=0., fy=0., pad=8, w=None):
    x = 0; at = []
    for c in t: at.append(x); x += int(np.floor(s * adv(p, c, '', False) + .5))
    g = np.zeros((28, (w or x) + 2 * pad + 30))
    for c, u in zip(t, at):
        if c != ' ': k = small(c, p, s, fx, fy); g[:, u + pad - 8:u + pad + 22] = np.minimum(255, g[:, u + pad - 8:u + pad + 22] + k)
    return g, x
def harvest():
    L = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2)
    return unit((L[288:300, 378:700] > 25).astype(float)).ravel(), "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
if __name__ == '__main__':
    T, S = harvest()
    for p in (FONTS[0], FONTS[6]):
        R = []
        for s in range(4, 9):
            if not 295 <= draw5(S, p, s)[1] <= 350: continue
            for fx in np.arange(16) / 16:
                for fy in np.arange(16) / 16:
                    g, w = draw5(S, p, s, fx, fy, pad=40); top = 8 + font(p, s).getbbox('H')[1]
                    for thr in (0, 1, 3, 10, 30, 60, 110, 160):
                        a = np.pad(g > thr, ((8, 8), (0, 40))); o = outline(a).astype(float); at = [(y, x) for y in range(-3, 4) for x in range(-3, 4)]
                        q = unit(np.array([o[top + 5 + y:top + 17 + y, 40 + x:362 + x] for y, x in at])).reshape(len(at), -1) @ T; i = q.argmax(); R.append((round(float(q[i]), 3), s, w, fx, fy, thr) + at[i])
        R.sort(reverse=True); print(os.path.basename(p), 'E5', R[:6], flush=True)
