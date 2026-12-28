"""REAL CONTROL: HARVEST's bottom panel, whole and cut to BRING's size with every second pixel lost, through the same program."""
from pictures import *; from search import *
P = load(); maps = dict(light=light_map(), water=water_map()); hx, hy = merc(54.134, -73.128); lo, hi = float(sys.argv[1]), float(sys.argv[2]); s0 = 15.70 * np.cos(np.radians(54)) / np.cos(np.radians(54.134))
for n in [k for k in P if k.startswith("HARVEST bottom")]:
    q = Picture(*P[n], lo, hi); dx = 0 if n == "HARVEST bottom" else (float({"1": 20, "2": 242, "3": 464}[n[-1]]) + 73 - 315) * s0 * K
    for nm, mp in maps.items():
        r = search(q, mp, AX, AY, AH, s0 * 1.04 ** np.array([-1.5, -.5, .5, 1.5]))
        for l, t in ((0, "whole"), (1, "fitted left, scored right"), (2, "fitted right, scored left")):
            w = r[r[:, 0] == l]; w = w[w[:, 6].argsort()[::-1]]; far = np.hypot(w[:, 4] - hx - dx, w[:, 5] - hy) > 3e3 * K; b = w[0]; print("%s, %s, %s: best %.3f (other half %.3f) at %.1f m, turn %d, mirrored %d, %.0f m from the known middle; best elsewhere %.3f" % (n, nm, t, b[6], b[7], b[1], b[2], b[3], np.hypot(b[4] - hx - dx, b[5] - hy) / K, w[far][0, 6]), flush=True)
