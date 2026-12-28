"""python -B noise_score.py NOISEDIR SHAPEDIR"""
import sys, re, glob, os, numpy as np
def read(d):
    s = open(d + "/smooth.txt").read(); n = open(d + "/noise.txt").read(); sh = float(re.search(r"surface's normal: ([\d.]+)", s)[1]); nb = float(re.search(r"neighbours: correlation (-?[\d.]+)", s)[1]); sp = float(re.search(r"normal: spread ([\d.]+)", s)[1]); T = [eval(x, {"np": np, "nan": np.nan}) for x in re.findall(r"^  (?:small|hub|rings|tubes|bars|bodies) +(\[.*\])", n, re.M)]; k = float(re.search(r"bell 0\): (-?[\d.]+)", s)[1]); return sh, nb, sp, T, k
C = read(sys.argv[2]); print("%-16s share on normal %.3f | neighbours %.3f | spread %.2f | flatness %.2f" % ("CULLET", *C[:3], C[4]))
for d in sorted(glob.glob(sys.argv[1] + "/*/")):
    r = read(d.rstrip("/")); c = [(a, b) for x, y in zip(C[3], r[3]) for a, b in zip(x, y) if a is not None and b is not None]; near = sum(abs(a - b) <= .15 for a, b in c); print("%-16s share on normal %.3f | neighbours %.3f | spread %.2f | flatness %.2f | cells within 0.15: %d of %d | %s" % (os.path.basename(d.rstrip("/")), *r[:3], r[4], near, len(c), "BOTH MARKS" if abs(r[0] - .711) <= .08 and near >= .8 * len(c) else "missed"))
