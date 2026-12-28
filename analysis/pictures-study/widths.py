"""List row-width candidates for each file. Usage: widths.py FILE... [--join] [--max N] [--hp N]"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pic import load, autocorr

a = argparse.ArgumentParser(); a.add_argument("files", nargs="+"); a.add_argument("--join", action="store_true")
a.add_argument("--max", type=int, default=6000); a.add_argument("--hp", type=int, default=15); a = a.parse_args()
for f in ([a.files] if a.join else [[f] for f in a.files]):
    px = load(f)
    name = "/".join(f[0].split("/")[-2:])
    for label, hp in (("raw", 0), ("hp", a.hp)):
        ac = autocorr(px, min(a.max, len(px) // 3), hp)
        lag = np.arange(len(ac)); med = np.array([np.median(ac[max(5, i - 25):i + 26]) for i in lag]) if len(ac) < 20000 else 0
        d = ac - med; d[:8] = 0
        sd = 1.48 * np.median(np.abs(d[8:])) + 1e-9
        pk = [i for i in np.argsort(-d) if 0 < i < len(d) - 1 and d[i] >= max(d[i - 1], d[i + 1])][:7]
        print(f"{name:32s} n={len(px)} {label:3s}", " ".join(f"{i}:{d[i]:.3f}({d[i]/sd:.0f}s)" for i in pk))
