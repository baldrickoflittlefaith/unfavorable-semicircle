"""Reads the search's table.  python3 -I summarise.py ALL.tsv [SONLY.tsv]: what was searched, the best backwards score of each test anywhere, and every forwards score above it (and the other way round)."""
import sys, collections
K = ["W wave 2.08 s", "P loudest 0.8 s", "Ft shape, tied", "Fa shape, any pitch", "L 574016's 21 s, wave", "Lt 21 s, shape tied", "La 21 s, shape any pitch"]; rows = [l.rstrip("\n").split("\t") for f in sys.argv[1:] for l in open(f)]
ids = {r[0]: float(r[1]) for r in rows}; print("soundtracks", len(ids), "| hours %.1f" % (sum(ids.values())/3600), "| rows", len(rows)); known = ("574016", "BRINE", "youtube2/")
num = lambda f: any(f.split("/")[-1].startswith(n) for n in ("113450-y", "160096", "254167", "260265", "347862", "537539", "544105", "629096", "673624", "953125"))
kn = lambda f: "574016" in f or "BRINE" in f or num(f)
for k, name in enumerate(K):
    c = [(r[3+2*k], r[4+2*k], r[2], r[-1]) for r in rows]; F = lambda s: float(s.split(":")[0])
    for way, a, b in (("forwards", 0, 1), ("backwards", 1, 0)):
        top = max(c, key=lambda q: F(q[b])); topo = max((q for q in c if not kn(q[3])), key=lambda q: F(q[b])); win = sorted((q for q in c if F(q[a]) > F(top[b])), key=lambda q: -F(q[a])); rest = max((q for q in c if not kn(q[3])), key=lambda q: F(q[a]))
        print(f"\n{name}, {way}: best control {top[b]} {top[2]} {top[3][-45:]} | outside 574016 and BRINE: control {F(topo[b]):.3f}, best {way} {rest[a]} {rest[2]} {rest[3][-50:]}")
        for q in win[:20]: print("    beats every control:", q[a], q[2], q[3][-55:])
