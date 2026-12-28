"""DEPTH's recording, run only after the gate was passed.   PYTHON -B depth.py > depth.txt"""
from lib import *
x = recording(); t = np.array([float(v.split("\t")[0]) for v in open(H.parent/"depth-order/o_events.tsv").read().splitlines()[1:]]); rows = []
for name, ev in (("141 known events", np.round(t*100).astype(int)), ("events by loudness alone", loud_events(x, 141))):
    rng = np.random.default_rng(5); S = like_late(x, ev); r = scores(S, rng, 2000); z, d, lim = found(r); a, b, w = others(x, ev, S, d, rng, 2000); p = (1+(r["top"] >= r["z"].max()).sum())/2001
    print(f"{name}: {len(ev)} | highest score {z:.2f} at distance {d}, 99% line {lim:.2f}, share of random orders as high {p:.3f} | first half {a[0]:.2f} (line {a[1]:.2f}), second {b[0]:.2f} ({b[1]:.2f}) | at twice the distance {at(r, 2*d)[0]:.2f} | without level and pitch {w[0]:.2f} ({w[1]:.2f})")
    print("   at the distances of the made lists:", ", ".join(f"{k}: {at(r, k)[0]:.2f} (line {at(r, k)[1]:.2f})" for k in (10, 26, 36))); rows.append(r["z"])
open(H/"depth.tsv", "w").write("distance\tscore_known_events\tscore_by_loudness\n"+"".join(f"{k}\t{a:.2f}\t{b:.2f}\n" for k, a, b in zip(range(DMIN, DMAX+1), *rows)))
