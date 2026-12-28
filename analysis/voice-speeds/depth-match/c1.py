"""Part c. python3 c1.py RESULT.jsonl NAME [from to]: passages of 63 s; the highest mark that two neighboring speeds both reach."""
import json, math, sys
f, name = sys.argv[1:3]; skip = [float(a) for a in sys.argv[3:5]]; T, P = .638, 63; N, RATE = 1 << 17, 3600
L = [json.loads(l) for l in open(f)]; e = L.pop(); n = math.ceil(e["seconds"] / P - .2)
for d in (0, 1):
    at = {}; best = {}; one = {}
    for q in L:
        if q[0] == d: at.setdefault(q[1], []).append(q)
    for k in at:
        for q in at[k]:
            t = q[5][0][1]
            if skip and skip[0] <= t <= skip[1]: continue
            near = max((z[3] for j in (k - 1, k + 1) for z in at.get(j, []) if abs(z[5][0][1] - t) < N / RATE / (.25 * math.exp(.002 * k))), default=0); p = int(t // P); best[p] = max(best.get(p, 0), min(q[3], near)); one[p] = max(one.get(p, 0), q[3])
    m = sorted(best.values(), reverse=True)
    print(name, "backward" if d else "forward", f"passages {n}; two neighboring speeds >= {T}: {sum(z >= T for z in m)}, >= 0.60: {sum(z >= .6 for z in m)}, >= 0.55: {sum(z >= .55 for z in m)}, >= 0.5: {sum(z >= .5 for z in m)}; highest {[round(z, 3) for z in m[:6]]}; one speed >= {T}: {sum(z >= T for z in one.values())}, highest {max(one.values(), default=0):.3f}")
