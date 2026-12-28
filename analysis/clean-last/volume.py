"""volume.py : volume and constant on the main text (300 values a second), then the place of the list with that volume held (1b2)"""
from look import *
from scipy.optimize import least_squares
S = "stabilitory...hold..." * 60; V = np.array([ord(c) for c in S], float); d3 = 147.
def main_volume(n, k):
    f = (RAR + "/\u2650CLEAN %d.mp4" % n) if k == "rar" else video(n, k); a = 14.6; x = left(f, a, a + 3.5, 1) + 128
    m = (np.c_[rows(V), np.ones(len(V) - 2 * LAG)] @ P7.T)[:42 * 15]                       # 15 rounds; the first row is V[LAG]
    def h(s): t = s + d3 * (np.arange(len(m))[:, None] + np.arange(PH)[None] / PH); i = t.astype(int); w = t - i; return x[i] * (1 - w) + x[i + 1] * w
    b = min((np.sqrt(np.mean((h(s) - m) ** 2)), s) for s in np.arange(0, 21 * d3, 10.))[1]
    q = least_squares(lambda q: (q[0] * m + q[1] - h(b + q[2])).ravel(), (1, 0, 0), x_scale=(.01, 1, 5)); e = q.fun.reshape(m.shape); return q.x[0], q.x[1], float(np.sqrt((e ** 2).mean())), e
def held(x, m, t0, a, g):
    s = least_squares(lambda q: (np.maximum(g * m + q[0], 0) - np.maximum(wave(x, t0 + q[1], a, a + len(m)), 0)).ravel(), (0, 0), x_scale=(1, 5)); return float(np.sqrt((s.fun ** 2).mean())), s.x
if __name__ == "__main__":
    for c in COPIES:
        g, h, e, _ = main_volume(*c); x = sound(*c); r = []; print("CLEAN %d %-4s main text: volume %.4f constant %+.2f misfit %.2f" % (*c, g, h, e), end=" | ")
        for l in range(-5, 6):
            m = model(np.r_[np.full(LAG, 128.), LIST, np.full(LAG, 128.)], P7)[6:NL - 6]; q = held(x, m, PLACE[c[1]] + 3 * D * l, 6, g); r.append((q[0], l, q[1][0]))
        r.sort(); print("list with this volume (misfit, lines moved, constant):", *["(%.2f %+d %+.2f)" % t for t in r[:3]], "next %.2f times worse" % (r[1][0] / r[0][0]), flush=True)
