"""page.py SCRATCH   Makes the table of the whole page (table.tsv) and repeats the alphabet page with the right start.   After read_page.py and faint.py."""
import sys, glob, numpy as np, collections
sys.path.insert(0, "analysis/poem-page"); from read_one import *
W = sys.argv[1]; Z = np.load(W + "/levels.npz"); C = ("FEND 12", "FOND", "MAX TEND"); V = np.array([Z[n] for n in C]); wt = np.array([1 / Z[n + " sd"] ** 2 for n in C]); X = np.average(V, axis=0, weights=wt); med = np.median(V, 0)
page = characters(np.where(med != 32, med, 32)); path = [l.split("\t") for l in open("analysis/poem-page/characters.tsv", encoding="utf-8").read().split("\n")[1:] if l]; on = {int(r[4]): int(r[0]) for r in path}
starts = np.zeros(len(X) + 3, int); i = p = 0; place = {}
while i < len(X): place[i] = p; i += 1 if med[i] < 150 else 2 if med[i] < 212 else 3; p += 1
F = np.load(W + "/faint.npz"); faint = {place[int(i)]: (int(i), float(v)) for i, v in zip(F["place"], F["value"]) if v > 34.3 and int(i) in place}
rows = []; tally = collections.Counter()
for c in sorted(set(page) | set(faint)):
    if c in page:
        i = page[c]; n = 1 if med[i] < 150 else 2 if med[i] < 212 else 3; v = X[i:i + n]; r = np.round(V[:, i:i + n]); near = np.round(v)
        same = min(sum(r[:, k] == near[k]) for k in range(n)); off = np.abs(v - near).max(); sure = "sure" if off <= .3 and same >= 2 else "uncertain" if off >= .4 else "likely"
        if c < 2: sure = "edge"
        ch = ("<LF>" if 8.5 < v[0] < 11.5 else "<CR>" if 11.5 < v[0] < 14.5 else chr(int(near[0])) if 32 < near[0] < 127 else "?") if n == 1 else "sym:" + ".".join("%d" % q for q in near)
    else: i, q = faint[c]; v = np.array([q]); ch = chr(round(q)); sure = "faint"; near = np.round(v); n = 1; r = None
    rows.append((c, *[q + 1 for q in divmod(c + PAD, WIDTH)], ch, n, " ".join("%.2f" % q for q in v), sure, on.get(i, "")) if c in page else (c, *[q + 1 for q in divmod(c + PAD, WIDTH)], ch, n, "%.2f" % v[0], sure, "")); tally["path" if rows[-1][-1] != "" else "scattered", "one byte" if n == 1 else "symbol", sure] += 1
with open("analysis/poem-scatter/table.tsv", "w", encoding="utf-8") as f:
    print("place\trow\tcolumn\treading\tbytes\tmeasured\tcertainty\tnumber on the poem's path", file=f); [print(*r, sep="\t", file=f) for r in rows]
print("rows of the table", len(rows)); [print("  %s, %s, %s: %d" % (*k, v)) for k, v in sorted(tally.items())]
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; MT = glob.glob("one-offs/second-channel/*MAX_TEND*")[0]; T = np.array([ord(c) for c in "bcdefghijklmnopqrstuvwxyz1234567890"]); every = []
print("\nalphabet page")
if sys.argv[2:] == ["table"]: sys.exit()
for name, f, t in [("FEND 2", A + "FEND 2-YUMaPwNLWSg.webm", 0)] + [("%s %d" % (n, k + 1), f, t) for n, f in (("FOND", A + "FOND 0-3a9LSIXuKNc.webm"), ("MAX TEND", MT)) for k, t in enumerate((0, 1312.4, 1471.2))]:
    w, _ = sound(f, t); s = instant(w); lev, _, _, _ = solve(w, s, 8700); i = np.flatnonzero(np.abs(lev - 32) > 6); have = set(i.tolist()); best = None
    for k in i:
        q = k + 236 * np.arange(35)
        if q[-1] < len(lev) and sum(int(z) in have for z in q) >= 33: a, b = np.polyfit(lev[q[:25]], T[:25], 1); e = a * lev[q] + b - T; best = min(best or (9e9,), (float(np.abs(e).max()), int(k), (a * lev[q] + b).tolist()))
    err, k, z = best; z = np.array(z); every.append(z); extra = [j for j in have if (j - k) % 236 and j > 60 and j < 8690]; print("  %-10s start %d, largest error %.2f, sd %.2f, %s, other marks inside the page: %d" % (name, k, err, (z - T).std(), "".join(chr(int(round(v))) for v in z), len(extra)), [(j, round(float(lev[j]), 1)) for j in extra][:12])
m = np.mean(every, 0); print("  mean of the seven, scale from b to z only: %s; largest error %.2f" % ("".join(chr(int(round(v))) for v in m), np.abs(m - T).max())); r = np.array([np.round(z) for z in every]); print("  the seven pages round alike at %d of 35 places" % (np.ptp(r, 0) == 0).sum())
