"""Draws shaded faces, nearest in front. X corners, F faces of four; up = green."""
import numpy as np, numba as nb
from PIL import Image, ImageDraw
@nb.njit(cache=False)
def fill(q, H, own, zb):
    for f in range(len(q)):
        for t in ((0, 1, 2), (0, 2, 3)):
            a, b, c = q[f, t[0]], q[f, t[1]], q[f, t[2]]; d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if abs(d) < 1e-9: continue
            x0 = max(0, int(np.floor(min(a[0], b[0], c[0])))); x1 = min(H - 1, int(np.ceil(max(a[0], b[0], c[0])))); y0 = max(0, int(np.floor(min(a[1], b[1], c[1])))); y1 = min(H - 1, int(np.ceil(max(a[1], b[1], c[1]))))
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    u = ((x + .5 - a[0]) * (c[1] - a[1]) - (y + .5 - a[1]) * (c[0] - a[0])) / d; v = ((b[0] - a[0]) * (y + .5 - a[1]) - (b[1] - a[1]) * (x + .5 - a[0])) / d
                    if u >= -1e-6 and v >= -1e-6 and u + v <= 1 + 1e-6:
                        z = a[2] + u * (b[2] - a[2]) + v * (c[2] - a[2])
                        if z > zb[y, x]: zb[y, x] = z; own[y, x] = f
def view(X, F, yaw, pitch, size=700, scale=None, mid=None, col=None, ss=2, light=(-.35, .6, .72)):
    k = X[np.unique(F)]; mid = (k.max(0) + k.min(0)) / 2 if mid is None else mid; Y = X - mid; cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    Y = Y @ (np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])).T; W, h = (size, size) if np.isscalar(size) else size; H = max(W, h) * ss
    if scale is None: scale = .94 * min(W / np.ptp(Y[np.unique(F)][:, 0]), h / np.ptp(Y[np.unique(F)][:, 1]))
    q = Y[F].astype(float); n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; sh = .13 + .87 * np.abs(n @ np.array(light) / np.linalg.norm(light)); sh = sh * (.75 + .25 * np.abs(n[:, 2]))
    q = q * scale * ss; q[..., 0] += H / 2; q[..., 1] = H / 2 - q[..., 1]; own = np.full((H, H), -1); fill(q, H, own, np.full((H, H), -1e18)); img = np.full((H, H, 3), 11.); m = own >= 0; col = np.full((len(F), 3), 238.) if col is None else col
    img[m] = col[own[m]] * sh[own[m], None]; im = Image.fromarray(img.clip(0, 255).astype("u1")).resize((H // ss, H // ss), Image.LANCZOS); s = H // ss; return im.crop(((s - W) // 2, (s - h) // 2, (s - W) // 2 + W, (s - h) // 2 + h))
def sheet(ims, cols, names=None):
    w, h = ims[0].size; r = -(-len(ims) // cols); o = Image.new("RGB", (w * cols, h * r), (11, 11, 12)); d = ImageDraw.Draw(o)
    for i, im in enumerate(ims):
        o.paste(im, (i % cols * w, i // cols * h))
        if names: d.text((i % cols * w + 8, i // cols * h + 6), names[i], fill=(230, 230, 230))
    return o
