"""Low byte first, high byte first or 8-bit? And the unseen characters.   PYTHON -B hidden.py VIDEO EMPTYFOLDER"""
import sys, os; sys.dont_write_bytecode = True
import numpy as np
from layouts import *
rng = np.random.default_rng(2)
tt = np.arange(-40, 41)/40; PIN = np.linalg.pinv(np.c_[tt**0, tt, tt**2])[0]


def moments(x, n): X = np.pad(x, 40, mode="edge"); return np.array([PIN@X[j*T:j*T+81] for j in range(n)])*128


def setup(s, known, v):
    n = len(v); a = np.array([ord(c) for c in s], float); see = a[3::4]; be = a[2::4]/256; af = np.r_[a[4::4], 100][:n]/256
    D = np.cos(np.pi*np.outer((np.arange(n)+.5)/n, np.arange(0, 40))); kind = {}; k = np.array([kind.setdefault((s[max(0, 4*j-9):4*j+16:4], j % 2), len(kind)) for j in range(n)])
    return see, be, af, D, k


def robust(A, y, w0, rounds=8):
    w = w0.astype(float)
    for _ in range(rounds): b = np.linalg.solve((A*w[:, None]).T@A+np.eye(A.shape[1])*1e-6, A.T@(w*y)); r = y-A@b; sd = 1.48*np.median(np.abs(r[w0 > 0])); w = w0/(1+(r/2/sd)**2)
    return b, r, sd


def pq(s, known, v):
    see, be, af, D, k = setup(s, known, v); A = np.c_[be, af, see/100, D]; y = v-see; w = known.astype(float); b, r, sd = robust(A, y, w); d = []
    for _ in range(500): m = np.bincount(rng.integers(0, k.max()+1, k.max()+1), minlength=k.max()+1)[k]; d.append(robust(A, y, w*m, 4)[0][:2])
    return b, np.std(d, 0), sd, k[known].max()+1


def by_place(s, known, v):
    """Fractions by seen character and the character before it. Gain and level cannot be separated from them, so the mean is set to that of low byte first."""
    see, be, af, D, k = setup(s, known, v); keys = {}; g = np.array([keys.setdefault((s[4*j+3], s[4*j+2]) if known[j] else None, len(keys)) for j in range(len(v))])
    names = [q_ for q_ in keys if q_ is not None and np.sum(g == keys[q_]) >= 4]; G = np.array([g == keys[q_] for q_ in names]).T*1.; use = known & (G.sum(1) > 0); A = np.c_[G, D[:, 1:]]; y = v-see
    b, r, sd = robust(A, y, use*1.); L = len(names); dr = []
    for _ in range(300): m = np.bincount(rng.integers(0, k.max()+1, k.max()+1), minlength=k.max()+1)[k]; dr.append(robust(A, y, use*m*1., 4)[0][:L])
    dr = np.array(dr); f = b[:L]; e = 1.48*np.median(np.abs(dr-np.median(dr, 0)), 0); return names, f, e, G[use > 0].sum(0)


if __name__ == "__main__":
    d = np.load(S+"/study.npz"); s = str(d["s"]).replace("?", "x"); known = d["known"]; n = len(known)
    sets = [("QUOT", moments(d["x"], n))]
    for lay in ("LE", "BE", "8"): sets.append((f"OURS {lay}", moments(q.hold_tops(q.undo_filter(played(np.nan_to_num(predict(s, lay), nan=60), "h"+lay)), .96)[0], n)))
    keep = {}
    for nm, v in sets:
        b, e, sd, nk = pq(s, known, v); print(f"{nm}: before p = {b[0]:.2f} +- {e[0]:.2f}, after q = {b[1]:.2f} +- {e[1]:.2f}, gain {1+b[2]/100:.4f}, typical miss {sd:.2f}, {nk} kinds of place")
    for nm, v in sets[:2]:
        names, f, e, cnt = by_place(s, known, v); w = np.array([ord(a[1])/256 for a in names]); f = f-np.median(f-w); print(nm, "fraction by seen character and the one before it: found, error, predicted by low byte first")
        for a, ff, ee, ww, c in sorted(zip(names, f, e, w, cnt), key=lambda z: -z[4]): print(f"   {a[1]!r}{a[0]!r} {int(c):4d} times  {ff:.2f} +- {ee:.2f}  {ww:.2f}   allowed codes {max(0, (ff-2*ee)*256):.0f} to {(ff+2*ee)*256:.0f}")
