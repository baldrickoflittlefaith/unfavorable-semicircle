"""closed.py for a list that begins with a long blank part: starting squares that lie too early in the order for their number are left out (CHECKS.txt, change). Run: python3 later.py WORK/NAME FIRST LAST"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from closed import *
W = pathlib.Path(sys.argv[1]); c = np.load(W / "list.npz")["c"]; f, r, w = start(W); k = r >= 10 * f; print("starting squares left out:", int((~k).sum()), "of", len(k), "; first kept: number", f[k][0], "place", r[k][0], flush=True)
for s in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    try: own, wd, ins = solve(c, f[k], r[k], w[k], s)
    except SystemExit as e: print(f"  start {s}: {e}; it counts as a start in which nothing is placed", flush=True); own, wd, ins = np.full(7600, -1), np.zeros(7600, int), np.zeros(M, bool)
    np.savez_compressed(W / f"run-{s}.npz", own=own, wd=wd, inside=np.packbits(ins))
