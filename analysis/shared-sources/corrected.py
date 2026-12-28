"""Both searches, with each picture's own tendency to score high taken off, as analysis/pictures-study/sharetable.py does.   nice PY -B analysis/shared-sources/corrected.py > analysis/shared-sources/corrected.txt"""
import csv, numpy as np
H = "analysis/shared-sources/"; vid = {r["name"]: r["video"] for r in csv.DictReader(open(H + "set.tsv"), delimiter="\t")}
KNOWN = [{"LOCK", "RELOCK"}, {"BRILL", "BRILL 49999", "BRINE", "NIL"}, {"HARVEST", "DEPTH"}]; kn = lambda a, b: any({vid.get(a, a), vid.get(b, b)} <= k for k in KNOWN)
for f in ("search_a.tsv", "search_b.tsv"):
    P = {}
    for r in csv.DictReader(open(H + f), delimiter="\t"):
        a = r["laid"]; b = r["upon"] + (" (shuffled)" if r["kind"] == "shuffled" else ""); k = tuple(sorted((a, b))); s = float(r["score"])
        if k not in P or s > P[k][0]: P[k] = (s, r)
    own = {}
    for (a, b), (s, _) in P.items(): own.setdefault(a, []).append(s); own.setdefault(b, []).append(s)
    own = {k: np.median(v) for k, v in own.items()}; med = np.median([s for s, _ in P.values()]); L = sorted(((s - own[k[0]] - own[k[1]] + med, s, k, r) for k, (s, r) in P.items()), key=lambda t: -t[0])
    ctl = [t for t in L if t[3]["kind"] != "real" and not kn(t[3]["laid"], t[3]["upon"])]; real = [t for t in L if t[3]["kind"] == "real" and not kn(*t[2])]; known = [t for t in L if t[3]["kind"] == "real" and kn(*t[2])]; bar = ctl[0][0]
    print(f"{f}: unknown pairs {len(real)}, known {len(known)}, control pairs {len(ctl)}; best control after correction {bar:.2f} {ctl[0][2]}, 99% of controls under {np.percentile([t[0] for t in ctl], 99):.2f}; unknown pairs above the best control: {sum(t[0] > bar for t in real)}; known above it: {sum(t[0] > bar for t in known)}")
    for n, G in (("known", known), ("unknown", real[:12]), ("control", ctl[:5])):
        for a, s, k, r in G: print("  ", n, "%.2f (raw %.2f)" % (a, s), " | ".join(k), "|", r["view"], r["turn"], r.get("window", ""), "ratio", r["ratio"], "at", r["row"], r["column"])
