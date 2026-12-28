"""Looks for PORT's marks (grey marker, eight black or white pixels) everywhere in every colour file, as saved and with other frame rates undone. A hit is 3 or more
bytes in a row, all printable letters, not all the same."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
import glob
fs = sorted(glob.glob(P + "/viewer/composites/**/*.rgb", recursive=True)); tried = hits = 0
def find(x):
    v = x.mean(1); s = x.max(1) - x.min(1); w, b, g = (v > 200) & (s < 30), (v < 45) & (s < 30), (v > 50) & (v < 195) & (s < 25); ok = np.zeros(len(x), bool); bits = w | b
    if len(x) < 30: return []
    c = np.r_[0, np.cumsum(bits)]; n = len(x) - 8; ok = g[:n] & (c[9:n + 9] - c[1:n + 1] == 8); val = sum((w[1 + k:n + 1 + k].astype(int) << (7 - k)) for k in range(8)); ok &= (val >= 32) & (val < 127); out = []
    for i in np.where(ok)[0]:
        if i >= 9 and ok[i - 9]: continue
        j = i; t = ""
        while j < n and ok[j]: t += chr(val[j]); j += 9
        if len(t) >= 3 and len(set(t)) > 1: out.append((int(i), t))
    return out
for p in fs:
    a = np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32); vs = [("as saved", a)]
    if len(a) > 200:
        k = a[:, :]; vs += [(f"at {r}", undo_rate(k[:3000000], r)[0]) for r in (4, 10, 15, 20, 23, 24, 25, 28)]; vs.append(("repeats merged", a[np.r_[True, np.abs(np.diff(a, axis=0)).max(1) > 2]]))
    for n, x in vs:
        tried += 1
        for h in find(x): hits += 1; print(os.path.relpath(p, P + "/viewer/composites"), n, "from", h[0], repr(h[1]))
print(len(fs), "files,", tried, "readings,", hits, "hits")
