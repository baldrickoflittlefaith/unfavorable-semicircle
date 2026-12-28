"""The strong candidates of scan.py one by one: phase from line to line, and the table of distances inside a group. Marks in CHECKS.txt, 2b.
Run: nice python3 -B analysis/hidden-lists/follow.py > analysis/hidden-lists/follow.txt"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np
from lists import lists
want = {"one-offs/harvest": 0, "one-offs/jalvinsach": 0, "form": 0, "one-offs/golden": 0, "brother": 0, "one-offs/revi": 0, "one-offs/diff": 0, "one-offs/cullet": 0}
X = {n: (x.astype(np.float32), W) for n, x, W, r in lists() if n in want}
pic = lambda n: X[n][0][:len(X[n][0]) // X[n][1] * X[n][1]].reshape(-1, X[n][1], 3)
def show(name, q, m):
    "q: lines x places x 3, the list runs along each line"
    print(f"\n{name}: {q.shape[0]} lines of {q.shape[1]}, period {m}; mean colour {q.mean((0, 1)).round(0).tolist()}")
    y = q @ np.float32([.299, .587, .114]); L = q.shape[1] // m * m; t = np.arange(L); w = np.hanning(L + 1)[:L]
    for h in range(1, m // 2 + 1):
        z = ((y[:, :L] - y[:, :L].mean(1, keepdims=True)) * w * np.exp(-2j * np.pi * h * t / m)).sum(1); u = z / np.maximum(np.abs(z), 1e-9); s = (u[1:] * u[:-1].conj()).mean(); amp = 4 * np.abs(z).mean() / w.sum() / 2
        print(f"   line {h}/{m}: height {amp:.2f} levels, one phase for all {abs(u.mean()):.2f}; step to the next line {np.degrees(np.angle(s)):.0f} degrees, steadiness {abs(s):.2f}")
    prof = y[:, :L].mean(0).reshape(-1, m); print("   mean brightness of the first 24 places over all lines:", y[:, :24].mean(0).round(1).tolist())
    best = None; n = q.shape[1] // m - 2
    for a in range(m):
        g = q[:, a:a + n * m].reshape(len(q), n, m, 3); nx = q[:, a + m:a + (n + 1) * m].reshape(len(q), n, m, 3); D = np.array([[np.linalg.norm(g[:, :, i] - g[:, :, j], axis=-1).mean() for j in range(m)] for i in range(m)]); N = np.array([np.linalg.norm(g[:, :, i] - nx[:, :, i], axis=-1).mean() for i in range(m)])
        if m == 6: s = max(D[2, 3], D[0, 5]) / np.mean([D[0, 1], D[1, 2], D[3, 4], D[4, 5]])
        else: s = np.mean([D[i, i + 1] for i in range(m - 1)]) / np.mean(np.linalg.norm(g[:, :, m - 1] - nx[:, :, 0], axis=-1))
        if best is None or s < best[0]: best = (s, a, D, N)
    s, a, D, N = best; print(f"   best start {a}, score {s:.2f} (6: returning pairs over the other steps; 3 and 4: steps inside over the step between groups)"); print("   same place one group on:", N.round(1).tolist())
    for r in D.round(1).tolist(): print("     ", r)
h = pic("one-offs/harvest"); j = pic("one-offs/jalvinsach"); f = pic("form"); g = pic("one-offs/golden"); b = pic("brother")
show("control: CULLET, 200 lines of 600", X["one-offs/cullet"][0][:120000].reshape(200, 600, 3), 6)
show("control: HARVEST bands, rows 630-674", h[629:674], 6)
show("HARVEST, down columns 32-95, rows 0-119", h[:120, 32:96].transpose(1, 0, 2), 6)
show("HARVEST, along rows of the same rectangle", h[39:138, 36:150], 6)
for e in (0, 1): show(f"JALVINSACH, row 4 on, pixels {e}::2, places 120-239 of 500", j[4:, e::2][:, 120:240], 6)
show("JALVINSACH, all pixels 240-479", j[4:, 240:480], 6)
for c0 in (0, 1600 - 128): show(f"FORM, down columns {c0}-{c0 + 63}, every second row", f[::2, c0:c0 + 64].transpose(1, 0, 2), 4)
show("GOLDEN, down columns 736-767, rows 0-119", g[:120, 736:768].transpose(1, 0, 2), 6)
show("BROTHER, down columns 96-159, rows 240-359", b[240:360, 96:160].transpose(1, 0, 2), 4)
for n in ("one-offs/revi", "one-offs/diff"):
    x = X[n][0]; x = x[:len(x) // 120 * 120].reshape(-1, 120, 3); show(n, x, 6); d = np.abs(np.diff(X[n][0], axis=0)).max(1) > 2; print("   changes at each place in six frames:", np.bincount(np.flatnonzero(d) % 6, minlength=6).tolist())
