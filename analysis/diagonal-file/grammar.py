"""Question 2, addition: windows of files with ##. groups whose low place moves by 2 and hardly ever by 1.   PY -B grammar.py WORK FILES.tsv STATS.tsv... > grammar.txt"""
from common import *
from stats import READ, values, cut
from rows import shifts
if __name__ == "__main__":
    s, c = shifts(diagonal()); print("DIAGONAL: %d strict pieces; stays, by 1, by 2: %s" % (s, c)); L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; tot = collections.defaultdict(set); hit = collections.defaultdict(set); rows = []
    for f in sys.argv[3:]:
        for r in (l.rstrip("\n").split("\t") for l in open(f)):
            if len(r) != 16 or float(r[7]) < .02: continue
            kind, tag, num, rd, a, n = r[0], r[1], int(r[2]), r[3], int(r[4]), int(r[5]); w = READ[rd][1]; M = np.memmap(L[num][3], "u1", "r"); b = cut(values(np.asarray(M[a:a + N * w + 1]), rd)); s, c = shifts(b); t = sum(c); tot[kind, rd].add(num)
            if t >= 20: rows.append((c[2] / t, c[1] / t, t, kind, tag, num, rd, a, r[7], r[8], r[9], r[10]))
            if t >= 20 and .25 <= c[2] / t <= .6 and c[1] / t < .1: hit[kind, rd].add(num)
    for k in sorted(tot): print("%-10s %-24s files with ##. groups %4d, like DIAGONAL in the shifts %3d" % (*k, len(tot[k]), len(hit[k])))
    print("most shifts by 2 (share by 2, share by 1, changes, kind, set, number, reading, place, A, B, C, D):")
    for r in sorted(rows, reverse=True)[:25]: print("  %.2f %.2f %4d %s %s %d %s %d  %s %s %s %s" % r)
