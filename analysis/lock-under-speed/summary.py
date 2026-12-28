"""summary.py : all search_*.jsonl against rule 5 of CHECKS.txt. For every hit of the second look: the best two pauses at one consistent place (within 5 ms of LOCK's time), and the best two at any places."""
import json, glob, itertools, numpy as np
def fitting(h):
    v0, s, rev, c, P = h; b = 0
    for (k, x), (l, y) in itertools.combinations(P.items(), 2):
        want = (y[2]-x[2])/48000*s*(-1 if rev else 1)
        if abs((y[1]-x[1])-want) < .005*s: b = max(b, min(x[0], y[0]))
    return b
tot = {}
for f in sorted(glob.glob("analysis/lock-under-speed/search_*.jsonl")):
    R = [json.loads(l) for l in open(f)]; print(f"\n{f.split('search_')[1][:-6]}: {len(R)} files, {sum(r['seconds'] for r in R)/3600:.1f} hours, {sum(r['sides'] == 2 for r in R)} with two sides, card and search {sum(r['took'] for r in R)/3600:.1f} h")
    for k in ("right true", "right decoy", "left true", "left decoy"):
        A = [(h[0], fitting(h), h[1], h[2], h[3], r["name"].split("/")[-1][:28], [tuple(x[:2]) for x in h[4].values()]) for r in R for h in r["second"].get(k, [])]
        if not A: print("  ", k, "- no hit reached the second look"); continue
        a = max(A, key=lambda z: z[0]); b = max(A, key=lambda z: z[1]); print(f"   {k:11} best six of each file, {len(A)} in all | best two pauses anywhere {a[0]:.2f} (speed {a[2]:.3f}{' backwards' if a[3] else ''}, {a[5]}) | at a consistent place {b[1]:.2f} (speed {b[2]:.3f}{' backwards' if b[3] else ''}, {b[5]})")
        if "true" in k and max(a[0], b[1]) >= .65: [print("        ", z) for z in sorted(A, key=lambda z: -max(z[0], z[1]))[:5]]
    for k in ("true", "decoy"):
        A = [(v[0], v[2], q.split()[2], r["name"].split("/")[-1][:28], v[1]) for r in R for q, v in r["sieve"].items() if q.startswith("pulse "+k)]
        if A: print("   one pulse alone,", k, sorted(A, reverse=True)[:3])
