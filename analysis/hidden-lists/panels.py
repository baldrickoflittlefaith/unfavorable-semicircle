"""Panels of a picture: is there a line at 1/6, 1/4 or 1/3 whose phase moves by a constant step from row to row? Marks in CHECKS.txt, 6.
Run: nice python3 -B analysis/hidden-lists/panels.py > analysis/hidden-lists/panels.txt"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np, warnings
from lists import lists
from coherent import base
warnings.filterwarnings("ignore")
M = (6, 4, 3); TF = np.array([1 / 6, 1 / 4, 1 / 3]); CF = np.array([f for f in np.arange(.06, .47, .0133) if np.abs(f - TF).min() > .02]); FF = np.r_[TF, CF]
def look(p, names=("rgb", "direction", "light")):
    "p: rows x places x 3. For each target the best panel; the highest control"
    h, W = p.shape[:2]; out = {}
    b = base(p.reshape(-1, 3))
    for s in names:
        v = b[s].reshape(h, W, -1); d = np.linalg.norm(np.diff(v, axis=1), axis=2); med = np.nanmedian(d[d > 0]) if np.nansum(d > 0) else 1.; d = np.log(d + .05 * med + 1e-6); ok = np.isfinite(d); d = np.where(ok, d, 0)
        best = [(-1,)] * 3; zero = [(-1,)] * 3; cb = (-1,); cz = -1
        for w in sorted({60, 120, W - 1}):
            if w > W - 1: continue
            t = np.arange(w); E = np.exp(-2j * np.pi * np.outer(t, FF)) * np.hanning(w + 2)[1:-1, None]
            for c in sorted(set(range(0, W - 1 - w + 1, max(1, w // 2))) | {W - 1 - w}):
                q = d[:, c:c + w]; o = ok[:, c:c + w]; g = o.mean(1) >= .3; m = q.sum(1, keepdims=True) / np.maximum(o.sum(1, keepdims=True), 1); z = np.where(o, q - m, 0) @ E; u = np.where(g[:, None], z / np.maximum(np.abs(z), 1e-9), 0)
                n = 16
                while True:
                    n = min(n, h); B = np.stack([u[a:a + n] for a in sorted(set(range(0, h - n + 1, max(1, n // 2))) | {h - n})]); k = 2 * n
                    e = np.maximum((np.abs(B[:, :, 0]) > 0).sum(1), 8)[:, None, None]; Q = np.abs(np.fft.fft(B, k, axis=1)) ** 2 / e; a0 = Q[:, [0, 1, 2, k - 1, k - 2]].max(1); Q[:, [0, 1, 2, k - 1, k - 2]] = 0; mx = Q.max(1); top = mx.max(0)
                    for j in range(3):
                        if top[j] > best[j][0]:
                            i = mx[:, j].argmax(); f = Q[i, :, j].argmax() / k * 360; best[j] = (top[j], f, n, c, w, sorted(set(range(0, h - n + 1, max(1, n // 2))) | {h - n})[i])
                        if a0[:, j].max() > zero[j][0]: zero[j] = (a0[:, j].max(), n, c, w)
                    if top[3:].max() > cb[0]: cb = (top[3:].max(), FF[3 + top[3:].argmax()])
                    cz = max(cz, a0[:, 3:].max())
                    if n == h: break
                    n *= 2
        out[s] = (best, cb, zero, cz)
    return out
def passed(b, m, cb):
    r = 360 / m; off = abs((b[1] + r / 2) % r - r / 2); return b[0] >= 25 and b[0] >= 1.3 * cb[0] and off <= 360 / (4 * b[2]) + 2
if __name__ == "__main__":
    print("list | reading | signal | period | score | step, degrees | rows, first place, width, first row | highest control | PASS;   Z: step 0, with its own control")
    for name, x, W, r in lists():
        if not W or W != int(W) or len(x) < 16 * W: continue
        W = int(W); p = x[:len(x) // W * W].reshape(-1, W, 3)
        for rd, q, h in (("rows", p, 1), ("columns", p.transpose(1, 0, 2), 1), ("rows, every 2nd place a", p[:, ::2], 2), ("rows, every 2nd place b", p[:, 1::2], 2), ("rows 0::2", p[::2], 1), ("rows 1::2", p[1::2], 1), ("columns 0::2", p[:, ::2].transpose(1, 0, 2), 1), ("columns 1::2", p[:, 1::2].transpose(1, 0, 2), 1)):
            if q.shape[1] < 61: continue
            for s, (best, cb, zero, cz) in look(q).items():
                for j, m in enumerate(M):
                    P = passed(best[j], m, cb); near = best[j][0] >= 25 and best[j][0] >= 1.3 * cb[0]; zz = zero[j][0] >= 25 and zero[j][0] >= 1.3 * cz
                    if near or zz: print(f"{name}|{rd}|{s}|1/{m}|{best[j][0]:.1f}|{best[j][1]:.1f}|{best[j][2:]}|{cb[0]:.1f} at {cb[1]:.3f}|{'PASS' if P else 'step not of a list' if near else ''}{'  Z %.1f %s against %.1f' % (zero[j][0], zero[j][1:], cz) if zz else ''}", flush=True)
        print(f"{name} done", flush=True)
