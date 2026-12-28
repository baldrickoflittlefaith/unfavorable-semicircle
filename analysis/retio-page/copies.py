"""copies.py COPIES_RECORD.npz COPIES_OTHER.npz > copies.tsv : the last two panels of analysis/retio-rest/figure.py as numbers, for draw.py. The .npz files are made by analysis/retio-rest/copies.py (see its run.sh).
pitch: pitch of the copy (record = 1), likeness to the record, to another band's record, in spreads. delay: middle of the stretch in s, ms behind the record of the copy at 0.80, and of the record itself."""
import sys, numpy as np
sys.path.insert(0, "analysis/retio-rest"); from copies import lines
c, o = np.load(sys.argv[1]), np.load(sys.argv[2])
for x, y in zip(lines(c["t"], c["o"], c["r"]), lines(o["t"], o["o"], o["r"])): print("pitch\t%.4f\t%.2f\t%.2f" % (2 ** (-x[0] / 12), x[1], y[1]))
T, O = c["t"], c["o"]
for g in range(0, len(T) - 1, 2):
    v = [np.convolve(O[i - 1:i + 2, g:g + 2].sum((0, 1)), np.ones(3) / 3, "same")[90:145] for i in (int(round((s + 24) * 8)) for s in (3.875, 0.))]; print("delay\t%g\t%d\t%d" % (round(float(T[g:g + 2].mean()), 1), *[(x.argmax() - 10) * 10 for x in v]))
