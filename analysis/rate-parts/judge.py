"""Judges the search of scan.py.   python -B judge.py SCANFOLDER [control]"""
import sys, collections; from pathlib import Path
W = Path(sys.argv[1]); ctl = len(sys.argv) > 2; F = collections.defaultdict(list); names = {}; hours = 0; sounding = 0
for f in sorted(W.glob("*.tsv")):
    L = [l.rstrip("\n").split("\t") for l in open(f)]; names[f.stem] = L[0][-1].split("/")[-1]; s = sum(map(float, L[0][1:3])); hours += s / 3600; sounding += s > 0
    for r in L[1:]: F[r[1]].append((float(r[2]), f.stem, r[0], float(r[3]), float(r[4]), int(r[5])))
print(len(names), "soundtracks, %d with sound, %.1f hours of sides" % (sounding, hours))
fa = [x[0] for k in F if k.startswith("false") for x in F[k] if ctl or "RATE.webm" not in names[x[1]]]; bound = 1.05 * max(fa); print("highest value of a false piece %.3f; bound %.3f" % (max(fa), bound))
for k in sorted(F):
    if k.startswith("false") and not ctl: continue
    x = sorted(F[k], reverse=True); own = [y for y in x if "RATE.webm" in names[y[1]]]; oth = [y for y in x if ctl or "RATE.webm" not in names[y[1]]]
    print(k, "| in RATE itself:", " ".join("%.2f at %.1f s x%.3f%s" % (y[0], y[3], y[4], " backwards" if y[5] else "") for y in own[:3]) if own else "-", "| elsewhere above the bound: %d" % sum(y[0] > bound for y in oth)); [print("     %.3f %s %s %.2f s x%.4f%s" % (y[0], names[y[1]][:40], y[2], y[3], y[4], " backwards" if y[5] else "")) for y in oth[:6]]
