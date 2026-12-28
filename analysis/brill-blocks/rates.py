"""Lines in the squared slope: bytes a second.   PY rates.py WORK > rates.txt"""
from common import *
rows = [l.split() for l in open(H + "/map.tsv")][1:]; keep = np.load(W + "keep.npy"); m = np.array([float(r[1]) if r[1] != "-" else np.nan for r in rows]); part2 = np.round(m % 1, 1) == .9
n = int(B * R); w = np.hanning(n); NF = 1 << 17; f = np.fft.rfftfreq(NF, 1 / R); sel = (f > 400) & (f < 20000); fs_ = f[sel]
from scipy.ndimage import median_filter
def spec(side):
    out = []
    for k in range(NB):
        x = cut(A[:, side], P0 + k * B, n).astype(float); v = np.diff(x, append=x[-1]) ** 2; s = np.sqrt(v.mean()) + 1e-12; v = np.minimum(v / v.mean(), 20.); out.append((np.abs(np.fft.rfft((v - v.mean()) * w, NF)[sel]) ** 2).astype("f4"))
    return np.array(out)
G = {"part 1, source -1 to 139 (first Unreal file)": keep & ~part2 & (m < 139), "source 141 to 164 (second table)": keep & ~part2 & (m > 141) & (m < 165), "source 165 to 254": keep & ~part2 & (m >= 165) & (m < 255), "source 255 to 614": keep & ~part2 & (m >= 255) & (m < 615), "source 615 to 872": keep & ~part2 & (m >= 615), "part 2": keep & part2, "not placed": ~keep, "all": np.ones(NB, bool)}
for side in (0, 1):
    Q = spec(side); np.save(W + f"Q{side}.npy", Q.astype("f2"))
    for nm, g in G.items():
        i = np.flatnonzero(g); r = []
        for h in (i[::2], i[1::2]):
            z = (Q[h] / np.median(Q[h], 1, keepdims=True)).mean(0); r.append(z / median_filter(z, 301))
        z = np.minimum(*r); o = []; y = z.copy()
        while len(o) < 14 and y.max() > 2.5: j = int(y.argmax()); o.append(f"{fs_[j]:.1f} ({y[j]:.0f})"); y[max(0, j - 12):j + 13] = 0
        print("LR"[side], nm, len(i), "blocks:", ", ".join(o), flush=True)
