"""names.py : NAMES of CHECKS.txt. Uses analysis/brill49999-signal/vocab.py unchanged except for its last line. usage: B49999=WORK W=10 names.py"""
import sys, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "../brill49999-signal")
exec("\n".join(open("../brill49999-signal/vocab.py").read().rstrip().split("\n")[:-1]))
u, t = stream(.5, 2.37); run(u, t, "first file, 0:00.5-0:02.37, forwards"); run(u[::-1].copy(), t[::-1], "first file, backwards")
F = int(np.load(S + "first.npy")) - 5.25; w, s = fit(F, 100, 2); print("filter of the second table, error %.1f" % s)
u, t = stream(108.85, 110.95); run(u, t, "second file, 1:48.85-1:50.95, forwards"); run(u[::-1].copy(), t[::-1], "second file, backwards")
