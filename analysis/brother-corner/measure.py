"""The seven marks of BROTHER's tile, measured in the same way on any picture of 512 x 512.
From square2.py, levels.py / older_colours.py and copied_parts.py of this project. marks(picture) returns a dictionary."""
import numpy as np
N, H = 512, 256
Y, X = np.mgrid[:N, :N]
OFF = (H, H)
roll = lambda a: np.roll(a, OFF, (0, 1))
c = lambda u, v: float(np.corrcoef(u, v)[0, 1]) if np.std(u) * np.std(v) > 0 else 0.


def best_move(I):
    "copied_parts.py: every pixel less its four neighbours, laid on itself at all moves; near moves left out"
    p = I.mean(2); d = p - sum(np.roll(p, m, a) for a in (0, 1) for m in (1, -1)) / 4; d = (d - d.mean()) / d.std()
    t = np.fft.irfft2(np.abs(np.fft.rfft2(d)) ** 2, d.shape) / d.size; k = np.minimum(np.arange(N), N - np.arange(N))
    t[(k[:, None] < 32) & (k[None] < 32)] = 0; q = np.unravel_index(t.argmax(), t.shape); return tuple(int(i) for i in q), float(t[q])


def equal(I, move=OFF):
    "lit places of equal colour class, and lit places (square2.py)"
    J = np.roll(I, move, (0, 1)); l, m = I.max(2) > 60, J.max(2) > 60
    return (l & m & ((I > 128) == (J > 128)).all(2)).astype(float), (l | m).astype(float)


def square(a, b, floor):
    "centre and half diagonal (40 to 256) of the square in which equal places exceed the floor most"
    def at(cy, cx):
        d = np.abs(Y - cy) + np.abs(X - cx); s = np.cumsum(np.bincount(d.ravel(), (a - floor * b).ravel(), N * 2 + 40))[40:H + 1]; k = int(s.argmax()); return s[k], cy, cx, k + 40
    q = max(at(y, x) for y in range(246, 267, 4) for x in range(246, 267, 4))
    return max(at(y, x) for y in range(q[1] - 3, q[1] + 4) for x in range(q[2] - 3, q[2] + 4))[1:]


def border(g, cy, cx, r):
    u, w = [], []
    for sy in (1, -1):
        for sx in (1, -1):
            k = np.arange(4, r - 4); y, x = cy + sy * k, cx + sx * (r - k); u.append(g[y % N, x % N]); w.append(g[(y + sy) % N, (x + sx) % N])
    return c(np.concatenate(u), np.concatenate(w))


def levels(I, reg):
    v = I[reg].ravel(); v = v[v > 20]; h = np.bincount(v, minlength=256) / max(len(v), 1); return np.flatnonzero(h >= .015)


def on(I, L, reg):
    v = I[reg].ravel(); v = v[v > 20]; return float(np.isin(v, [i + k for i in L for k in range(-2, 3)]).mean()) if len(v) else 0.


def marks(I):
    I = np.clip(np.round(I), 0, 255).astype(int); m = {}; m["move"], m["move_like"] = best_move(I)
    a, b = equal(I); a0, b0 = equal(I, (200, 137)); q = np.abs(Y - 255) + np.abs(X - 255) <= 60; floor = (a[q].sum() / max(b[q].sum(), 1) + a0.sum() / b0.sum()) / 2    # halfway between the middle and an unrelated move
    cy, cx, r = square(a, b, floor); m["r"] = r; m["centre"] = (cy, cx); d = np.abs(Y - cy) + np.abs(X - cx); dc = roll(d)
    s = lambda q: a[q].sum() / max(b[q].sum(), 1)
    out = (d > r + 3) & (dc > r + 3); ins, outs = s(d <= r), s(out) if out.sum() > 500 else s((d > r + 3) & (d < r + 40))
    m["inside"], m["outside"] = ins, outs; m["ring_in"], m["ring_out"] = s((d > r - 10) & (d <= r)), s((d > r) & (d <= r + 10)); m["hard"] = (m["ring_in"] - m["ring_out"]) / max(ins - outs, 1e-6)
    g = np.log1p(I.sum(2)); m["edge_mid"], m["edge_cor"] = border(g, cy, cx, r), border(roll(g), cy, cx, r); m["on_top"] = m["edge_mid"] - m["edge_cor"]
    h = max(r - 4, 20); mid, cor = d <= h, dc <= h; L = levels(I, cor); m["n_levels"] = len(L); m["lev"] = tuple(on(I, L, q) for q in (cor, mid, (d > r) & (dc > r)))
    j = np.r_[0:max(r - 5, 1), min(N - r + 5, N - 1):N]; n = np.arange(r + 5, N - r - 5); m["within"], m["between"] = [], []
    for q in (g.T, g):
        for nm, ix in (("within", j), ("between", n)):
            if len(ix) < 30: m[nm].append(1); continue
            v = np.array([c(q[-1][ix], np.roll(q[0], t)[ix]) for t in range(N)]); m[nm].append(int((v >= v[0]).sum()))
    m["M"] = verdict(m); return m


def verdict(m):
    o = m["lev"]
    return [m["move"] == OFF, 147 <= m["r"] <= 153, m["hard"] >= .75, m["on_top"] >= .10, .20 <= m["inside"] <= .45, o[0] >= .70 and max(o[1:]) <= .45, max(m["within"]) <= 10 and min(m["between"]) > 20]


def line(m):
    return "move %d,%d r %d hard %.2f on top %+.2f (%.2f, %.2f) equal inside %.3f outside %.3f levels %d: %.2f %.2f %.2f edges within %s between %s | %s" % (*m["move"], m["r"], m["hard"], m["on_top"], m["edge_mid"], m["edge_cor"], m["inside"], m["outside"], m["n_levels"], *m["lev"], m["within"], m["between"], "".join("+" if k else "-" for k in m["M"]))


if __name__ == "__main__":
    from PIL import Image
    I = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB"))[::2, ::2]
    print("BROTHER:", line(marks(I))); print("   marks M1 to M7: + passes, - fails")
    print("CONTROL, the same picture with the corners set black:")
    J = I.copy(); d = np.abs(Y - 255.5) + np.abs(X - 255.5); J[roll(d) <= 151] = 0; print("        ", line(marks(J)))
