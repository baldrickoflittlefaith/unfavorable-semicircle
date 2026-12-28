"""Draw a point cloud whose colours are x, y, z as a shaded solid, from several sides, by z-buffer.
Usage: solid.py OUT.png HOLD SIZE VIEWS FILE...   HOLD = frames per colour (averaged). VIEWS = "az,el;az,el;..." degrees."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *


def held(files, hold, phase=0):
    x = load(files) if isinstance(files, list) else files
    if hold > 1: x = x[phase:]; x = x[:len(x) // hold * hold].reshape(-1, hold, 3).mean(1)
    return x


def view(P, az, el, size=512, r=1, span=None, centre=None):
    """Points -> camera; keep the nearest depth per pixel (discs of radius r), fill pinholes, shade by the depth slope."""
    a, e = np.radians([az, el]); Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, np.sin(e), np.cos(e)], [0, -np.cos(e), np.sin(e)]])  # el=90 looks straight down on x,y
    c = np.array(centre) if centre is not None else (np.percentile(P, .1, 0) + np.percentile(P, 99.9, 0)) / 2
    Q = (P - c) @ Rz.T @ Rx.T; s = size / (span or 1.08 * np.percentile(np.linalg.norm(P - c, axis=1), 99.9) * 2)
    X = Q[:, 0] * s + size / 2; Y = size / 2 - Q[:, 1] * s; Z = Q[:, 2] * s
    D = np.full((size, size), -1e9)
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            if dx * dx + dy * dy > r * r + 1: continue
            i, j = (Y + dy).round().astype(int), (X + dx).round().astype(int); ok = (i >= 0) & (i < size) & (j >= 0) & (j < size)
            np.maximum.at(D, (i[ok], j[ok]), Z[ok])
    M = D > -1e8; N = np.pad(D, 2, constant_values=-1e9); st = np.stack([N[2 + i:size + 2 + i, 2 + j:size + 2 + j] for i in range(-1, 2) for j in range(-1, 2)])
    md = np.median(st, 0); D = np.where(md > -1e8, md, D); M = D > -1e8
    f = np.where(M, D, D[M].min()); 
    w = M.astype(float); k = 1.2; f = blur(f * w, k) / np.maximum(blur(w, k), 1e-6)
    gy, gx = np.gradient(f); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    L = np.array([-.45, .55, .7]); L /= np.linalg.norm(L); sh = (n @ L).clip(0, 1); dn = (f - f[M].min()) / np.ptp(f[M])
    return np.where(M, .12 + .75 * sh * (.55 + .45 * dn), 0)


if __name__ == "__main__":
    out, hold, size = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = held(sys.argv[5:], hold); print(len(P))
    V = [tuple(map(float, v.split(","))) for v in sys.argv[4].split(";")]; ims = [view(P, *v, size=size) for v in V]
    nc = (len(V) + 1) // 2 if len(V) > 3 else len(V); ims += [np.zeros((size, size))] * (-len(ims) % nc)
    save(np.concatenate([np.concatenate(ims[i:i + nc], 1) for i in range(0, len(ims), nc)]), out)
