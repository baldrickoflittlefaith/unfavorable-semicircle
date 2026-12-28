"""state.py SERIES NFILES GAP : the generator's 55 numbers from the letters alone, by linear programming. No starting number is assumed.
Letter n in file n places the draw in [s/N, (s+1)/N). Each draw is draw n-55 minus draw n-34, plus 1 if that is negative; the letters say which in all but the unsure cases, and those are left out."""
import sys, numpy as np, scipy.optimize as so
k, N, g = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); M = 2147483647; A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
s = [-1 if c == "-" else A.index(c) + (A.index(c) >= g) for c in open(f"analysis/nil-seed/{k}.txt").read()]; print(k, "letters", sum(x >= 0 for x in s), "of", len(s))
