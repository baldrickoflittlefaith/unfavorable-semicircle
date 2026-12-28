"""known.py OUT.tsv [NAME ...] : the known texts of CHECKS.txt through the same test, six windows each."""
import sys; sys.dont_write_bytecode = True
import time, core
from known_list import P, K

with open(sys.argv[1], "a") as o:
    for n in sys.argv[2:] or K:
        f, ch, st, r = K[n]; sr = 48000 if st else 44100; t = time.time(); x = core.load(P/f, ch, sr); x = core.undo(x, st, sr) if st else x
        for z in core.run(x, sr): o.write(f"{n}\t{r}\t{z[0]:.2f}\t{z[1]}\t{z[2]:.2f}\t{z[3]}\t{z[4]:.3f}\t{z[5]}\t{z[6]:.3f}\t{z[8]:.0f} s\t{'right' if abs(z[4]/r-1) < 1e-3 or z[3] == 'hard' and min(abs(z[4]/r-round(z[4]/r)) if z[4] > r/2 else 1, abs(r/z[4]-round(r/z[4])) if z[4] < 2*r else 1) < 2e-3 else ''}\n"); o.flush()
        print(n, "%.0f s" % (time.time()-t), flush=True)
