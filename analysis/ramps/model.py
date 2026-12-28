"""MOTH as one formula. A 99 x 99 colour chart is read forwards and backwards at speeds 1, 1/3, 1/9, 1/27, 1/81.
G  = chart rows 55-98 slow, then the whole chart backwards fast, forwards at 1/3, rows 54-0 backwards slow, forwards at 1/3
all = G forwards x1, G backwards x3, G forwards x9, G backwards x3, and round again (7,527,168 held colours).
Averages every colour seen at each chart place, reports the misfit, saves chart.npy (99,99,3) and the count."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
G = [(9, 55, 99), (1, 99, 0), (3, 0, 99), (9, 55, 0), (3, 0, 99)]      # hold/3, first row edge, last row edge
SEG = []
for f, d in ((1, 1), (3, -1), (9, 1), (3, -1)):
    SEG += [(3 * f * h, a, b) if d > 0 else (3 * f * h, b, a) for h, a, b in G[::d]]
END = np.cumsum([h * abs(b - a) * 99 for h, a, b in SEG]); PERIOD = int(END[-1])


def place(t):
    """Chart place (0..9800, row*99+column, row 0 = yellow to cyan) for held-colour number t."""
    t = np.asarray(t) % PERIOD; s = np.searchsorted(END, t, "right"); h, a, b = np.array(SEG).T
    k = (t - np.r_[0, END[:-1]][s]) // h[s]
    return np.where(b[s] > a[s], a[s] * 99 + k, a[s] * 99 - 1 - k), h[s]


def start(k):
    """First held colour of video k. A slot exists for the never-uploaded MOTH 46; MOTH 47 is 834 short."""
    return k * 500000 - (834 if k > 47 else 0)


if __name__ == "__main__":
    print("period", PERIOD, PERIOD / 9801)
    S = np.zeros((9801, 3)); Q = np.zeros((9801, 3)); N = np.zeros(9801)
    have = MOTHS
    for ps in (0, 1):
        C = S / N[:, None] if ps else None
        for k in have:
            x = moth(k)[:500000].astype(np.float64); p, h = place(start(k) + np.arange(len(x))); lit = x.max(1) > 8; dark = np.flatnonzero(~lit); x, p = x[lit], p[lit]      # the chart has no black: black frames are dropouts
            if ps == 0:
                N += np.bincount(p, minlength=9801)
                for c in range(3): S[:, c] += np.bincount(p, x[:, c], 9801)
            else:
                d = np.abs(x - C[p]).max(1); print(k, len(x), "mean misfit %.3f" % d.mean(), "over 8: %d" % (d > 8).sum(), "over 20: %d" % (d > 20).sum(), "black: %d" % len(dark), f"({dark[0]} to {dark[-1]})" if len(dark) else "")
    np.save(TMP + "/chart.npy", C.reshape(99, 99, 3)); np.save(TMP + "/n.npy", N.reshape(99, 99)); print("samples per place", N.min(), N.max())
