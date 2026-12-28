"""Check 2a: do corners lie on the lines of a grid, in any turn?   grid.py NAME...   3D Fourier sum of the corners in voxels of 0.6 levels"""
import sys, numpy as np; from scipy.ndimage import maximum_filter; from data import *
M = np.array([[.257, .504, .098], [-.148, -.291, .439], [.439, -.368, -.071]]); Q = np.array([(M.T @ np.array(k)) for k in np.ndindex(5, 5, 5)]) - M.T @ [2, 2, 2]; Q = Q[np.linalg.norm(Q, axis=1) > 0]
def spec(P, n=324, v=.6):
    i = np.floor((P - P.mean(0)) / v).astype(int) + n // 2; k = ((i >= 0) & (i < n)).all(1); H = np.zeros((n,) * 3, np.float32); np.add.at(H, tuple(i[k].T), 1); F = np.abs(np.fft.rfftn(H)) / k.sum(); f = np.fft.fftfreq(n, v); return F.astype(np.float32), f, np.fft.rfftfreq(n, v)
def peaks(P, top=400):
    F, f, g = spec(P); R = np.sqrt(f[:, None, None] ** 2 + f[None, :, None] ** 2 + g[None, None] ** 2); b = (R * 50).astype(int); ok = (R > 1 / 12) & (R < 1 / 1.5); med = np.array([np.median(F[(b == j) & ok][:200000]) if ((b == j) & ok).any() else 1 for j in range(b.max() + 1)]); Z = np.where(ok, F / med[b], 0); Z = np.where(Z == maximum_filter(Z, 5), Z, 0); o = np.argsort(-Z.ravel())[:top]; x, y, z = np.unravel_index(o, Z.shape); return np.stack([f[x], f[y], g[z]], 1), Z.ravel()[o], F.ravel()[o]
for name in sys.argv[1:]:
    T = np.load(f"{W}/{name}.npy") if name[:4] == "made" else load(name); f, z, a = peaks(T[:14700].reshape(-1, 3)); own = np.array([min(np.linalg.norm(q - Q, axis=1).min(), np.linalg.norm(q + Q, axis=1).min()) < .02 for q in f]) if name[:4] != "made" else np.zeros(len(f), bool)
    f, z2, a2 = f[~own], z[~own], a[~own]; l = np.linalg.norm(f, axis=1); best = (0,)
    for i in range(min(150, len(f))):
        for j in range(i + 1, min(150, len(f))):
            if abs(l[i] / l[j] - 1) < .03 and abs(f[i] @ f[j]) < .05 * l[i] * l[j]:
                n = np.cross(f[i], f[j]) / l[i]; c = np.minimum(np.linalg.norm(f - n, axis=1), np.linalg.norm(f + n, axis=1)); k = int(c.argmin())
                if c[k] < .03 * l[i] + .004 and min(z2[i], z2[j], z2[k]) > best[0]: best = (min(z2[i], z2[j], z2[k]), 1 / l[i], a2[i], a2[j], a2[k])
    print(f"{name:12s} peaks at the video's own colour steps: {own.sum()} of {len(own)}, highest {z[own].max() if own.any() else 0:.1f} times its neighbourhood | other peaks, highest five (times, box): {[(round(float(z2[i]),1), round(float(1/l[i]),2)) for i in range(5)]} | best three at right angles: weakest {best[0]:.1f} times" + (f", box {best[1]:.2f} levels, strength {best[2]:.3f} {best[3]:.3f} {best[4]:.3f}" if best[0] else ""), flush=True)
