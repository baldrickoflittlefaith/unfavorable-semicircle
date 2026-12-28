"""python -B lock.py LOCK.m4v > lock.txt: is Tomas F's LOCK.m4v (Internet Archive, 2021) another copy, or made from the MKV in use? 8 pieces of 10 s, left and right."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
P = Path(__file__).resolve().parents[2]; F = str(next((P / "one-offs/first-channel").glob("*LOCK-P5*"))); db = lambda v: 10 * np.log10(v + 1e-20)
for t in range(60, 1600, 200):
    a, b = sound(F, t, 10, 2), sound(sys.argv[1], t - 1, 12, 2); r = []
    for c in (0, 1):
        y, d, l = line_up(a[:, c], b[:, c], R); v, g = agreement(a[:, c], y); r.append(f"{'LR'[c]} likeness {l:.5f} shift {d / R * 1000:.3f} ms, left over by band " + " ".join(f"{x:.1f}" for x in db(v[1] / v[0])) + f" dB, edges {edge(spectrum(a[:, c]))} and {edge(spectrum(b[:, c]))}")
    print(t, " | ".join(r))
