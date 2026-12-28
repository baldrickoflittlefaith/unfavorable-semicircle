"""The three rectangles, true pixels only (see CHECKS.txt), and T1: how much of the detail inside their rows is real.
   nice python3 -B analysis/flags/rects.py > analysis/flags/rects.txt     (numpy; project folder)"""
import numpy as np
O = "viewer/composites/one-offs/"
z = np.load("analysis/shared-sources/set.npz")
H = np.fromfile(O + "harvest.rgb", np.uint8).reshape(700, 750, 3)[:, np.arange(750) % 15 != 8].astype(np.float32)
G = np.fromfile(O + "golden.rgb", np.uint8).reshape(769, 769, 3).astype(np.float32)
D = z["DEPTH"].astype(np.float32); N = z["NODE"].astype(np.float32)
RH, RD, RN, RG = H[39:138, 36:110], D[39:138, 36:110], N[15:59, 9:52], G[0:104:2, 643:769:2]
def off(a): return a - a.mean(1, keepdims=True)
if __name__ == "__main__":
    for n, a in (("HARVEST", RH), ("NODE", RN), ("GOLDEN", RG)):
        m = a.mean(1); u, s, v = np.linalg.svd(m - m.mean(0), full_matrices=False)
        print(n, a.shape, "| spread between rows", m.std(0).round(1), "| inside rows", off(a).std((0, 1)).round(1), "| step row to row", np.abs(np.diff(m, axis=0)).mean(0).round(1), "| likeness of neighbouring rows", [round(float(np.corrcoef(m[:-1, k], m[1:, k])[0, 1]), 2) for k in range(3)], "| directions in colour", (s ** 2 / (s ** 2).sum()).round(3))
    ok = (RD >= 0).all(2); print("DEPTH's copy: shown", ok.mean().round(3), "| difference", np.abs(RH - RD)[ok].mean().round(2), "levels")
    w = np.where(ok[..., None], 1., np.nan); a = RH * w; b = RD * w; a = a - np.nanmean(a, 1, keepdims=True); b = b - np.nanmean(b, 1, keepdims=True)
    for k in range(3): print("  inside-row detail, HARVEST against DEPTH, channel", k, "likeness %.3f" % np.corrcoef(a[..., k][ok], b[..., k][ok])[0, 1], "| spread %.2f and %.2f" % (np.nanstd(a[..., k]), np.nanstd(b[..., k])))
    q = [np.corrcoef(a[ok & np.roll(ok, r, 0)][:, 0], np.roll(b, r, 0)[ok & np.roll(ok, r, 0)][:, 0])[0, 1] for r in range(1, 99)]; print("  the same with DEPTH's rows moved by 1 to 98: at most %.3f" % max(q))
    r = RH; print("HARVEST lowest / highest channel, middle %.3f, tenths %s" % (np.median(r.min(2) / r.max(2)), np.percentile(r.min(2) / r.max(2), [10, 90]).round(3)))
    r = RG; print("GOLDEN lowest / highest channel, middle %.3f, tenths %s" % (np.median(r.min(2) / r.max(2)), np.percentile(r.min(2) / r.max(2), [10, 90]).round(3)))
