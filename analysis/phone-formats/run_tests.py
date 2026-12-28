"""run_tests.py WORK [OLD.tsv] >> tests.tsv: every test sound (those in OLD.tsv are left out) through every detector. One line a sound and point rate."""
import sys, glob, os, numpy as np; from detect import *
W = sys.argv[1]; lib(W+"/adpcm.so"); K = ["V", "V2", "err", "S", "nS", "D", "law", "H", "claw", "L", "r1", "ph"]; done = {l.split("\t")[0] for l in open(sys.argv[2])} if sys.argv[2:] else set()
if not done: print("sound\tG\tperiod\tchanges\treturn\tedge dB\tedge Hz\trate\thow\t"+"\t".join(K))
F = lambda v: v if isinstance(v, str) else "%d" % v if isinstance(v, int) else "%.3f" % v
for f in sorted(glob.glob(W+"/snd/*.npy")):
    n = os.path.basename(f)[:-4]
    if n.startswith("points_") or n in done: continue
    g, o = measure(np.load(f), 44100)
    for r, h, d in o: print(n, F(g["G"]), "%.2f" % g["P"], g["nG"], F(g["ac"]), "%.1f" % g["edge"][0], "%.0f" % g["edge"][1], "%.2f" % r, h, *[F(d[k]) for k in K], sep="\t", flush=True)
