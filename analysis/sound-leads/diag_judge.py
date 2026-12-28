"""Question 2: reads the table of diag_search.py.   python3 diag_judge.py TABLE > diag_judge.txt"""
import sys, csv, collections
D = [float(a) for a in (0, 45227, 90454, 135681)]; rows = []; files = {}; per = collections.defaultdict(lambda: [0, 0, ""])
for n, sec, r, v, t, _ in (q for q in csv.reader(open(sys.argv[1]), delimiter="\t") if len(q) == 6):
    v = list(map(float, v.split())); t = list(map(float, t.split())); r = float(r); files[n] = float(sec); fwd, bwd, mix = v[0::3], v[1::3], v[2::3]; m = max(mix)
    for way, w, T in (("forward", fwd, t[0::3]), ("backward", bwd, t[1::3])):
        above = sum(a > m for a in w); s = 1 if way == "forward" else -1; near = max(sum(abs((T[i] - T[j]) - s * (D[i] - D[j]) / r) < .05 for i in range(4)) for j in range(4)); rows.append((near, above, max(w) / max(m, .02), max(w), m, way, r, n))
        if max(w) > per[r][0]: per[r][0] = max(w); per[r][2] = n
    per[r][1] = max(per[r][1], m)
print("soundtracks %d, %.1f hours, of which searched (900 s at most where longer than 4,000 s) %.1f hours; rows %d" % (len(files), sum(files.values()) / 3600, sum(900 if v > 4000 else v for v in files.values()) / 3600, len(rows))); print("rate: highest piece of DIAGONAL (either way), highest mixed piece"); [print("  %9.2f  %.3f  %.3f  %s" % (r, a, b, n)) for r, (a, b, n) in sorted(per.items())]
print("rows with 3 or 4 pieces at places as far apart as in DIAGONAL: %d" % sum(q[0] >= 3 for q in rows)); print("rows with 3 or 4 pieces above the highest mixed one: %d of %d" % (sum(q[1] >= 3 for q in rows), len(rows))); print("best by places, then likeness:"); [print("  places %d, above mixed %d, ratio %.2f, likeness %.3f, mixed %.3f, %s, %.2f a second, %s" % q) for q in sorted(rows, key=lambda q: (q[0], q[3]), reverse=True)[:12]]
print("best by ratio, soundtracks over 10 s:"); [print("  places %d, above mixed %d, ratio %.2f, likeness %.3f, mixed %.3f, %s, %.2f a second, %s" % q) for q in sorted((q for q in rows if files[q[7]] > 10), key=lambda q: q[2], reverse=True)[:8]]
