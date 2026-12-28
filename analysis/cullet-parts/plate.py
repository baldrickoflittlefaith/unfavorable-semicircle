"""What the plate's list says by itself. python -B plate.py WORK/cages.json"""
import sys, json; from match import target; from collections import Counter
F = target(35); E = {}
for i, f in enumerate(F):
    for k in range(4): E.setdefault(frozenset((f[k], f[(k + 1) % 4])), []).append(i)
full = []; i = 0
while i < len(F):
    g = F[i:i + 4]
    if len(g) == 4 and len({f[0] for f in g}) == 1 and all(g[k][3] == g[(k + 1) % 4][1] for k in range(4)): full.append(i); i += 4
    else: i += 1
rest = [i for i in range(len(F)) if not any(a <= i < a + 4 for a in full)]; early = [i for i in rest if i < 63]; late = [i for i in rest if i >= 63]
print("faces", len(F), "| whole groups of four round one middle:", len(full), "at places", full, "| other faces:", len(rest), "at places", rest)
print("the other faces before place 63 by their first corner:", dict(Counter(Counter(F[i][0] for i in early).values())), "(number of faces with the same first corner: how many corners)")
rim = {}; [(rim.setdefault(a, []).append(b), rim.setdefault(b, []).append(a)) for e, x in E.items() if len(x) == 1 for a, b in (tuple(e),)]; seen = set(); loops = []
for v in rim:
    if v in seen: continue
    q = [v]; c = set()
    while q:
        u = q.pop()
        if u not in c: c.add(u); q += rim[u]
    seen |= c; loops.append(c)
early1 = {F[i][0] for i in early}
for c in loops: n = Counter(F[i][0] for i in early if F[i][0] in c); print("opening of", len(c), "sides | corners that are first corners of the early other faces:", len(c & early1), "with", dict(n), "| touches the last faces:", len({i for i in late if set(F[i]) & c}))
