"""Pass marks, hits and planted copies.   python3 summary.py FOUNDFOLDER CLIPSFOLDER PLANTS.json OUTFOLDER"""
import collections, json, sys
from pathlib import Path

OTHER = {"port", "run", "node"}
vids = [json.loads(p.read_text()) for d in sys.argv[1:3] for p in sorted(Path(d).glob("*.json"))]; out = Path(sys.argv[4])
name = lambda d: d["video"] if d["collection"] in ("one-offs", "series", "twitter") else d["collection"] + "-" + d["video"]
real, chance = collections.defaultdict(list), collections.defaultdict(list)
for d in vids:
    for test, groups in d["best"].items():
        for g, l in groups.items(): real[test, g] += [(h[0], name(d), h[1], h[3], h[4]) for h in l]
    for test, groups in d["chance"].items():
        for g, l in groups.items(): chance[test, g] += [(h[0], name(d), h[1]) for h in l]
own = ("crimp", "recover"); far = lambda l: [x for x in l if x[1] not in own]; top = lambda l: max(far(l), default=(0, "", 0))
groups = [g for t, g in real if t == "order" and "sham" not in g]
marks, lines = {}, []
for t, least in (("order", .60), ("picture", .50)):
    for g in groups:
        held = g.startswith("held"); sham = top(real[t, g.split(",")[0] + ", sham" if held else "sham"]); mix = top(chance[t, g]); m = max(least, sham[0], mix[0]); marks[t, g] = m
        r = sorted(far(real[t, g]), reverse=True); b = r[0] if r else (0, "", 0); good = [x for x in r if x[0] > m]
        o = max([x for x in real[t, g] if x[1] in own], default=(0, "", 0))
        lines.append([t, g, f"{m:.3f}", "blind" if m >= .95 else "", f"{sham[0]:.3f} {sham[1]}", f"{mix[0]:.3f} {mix[1]}", f"{b[0]:.3f} {b[1]} {b[2]}", str(len(good)), f"{o[0]:.3f} {o[1]} {o[2]}"])
head = ["test", "variant", "pass mark", "blind at 0.95", "best sham order", "best in shuffled frames", "best true place outside CRIMP and RECOVER", "true places above the mark", "best in CRIMP and RECOVER"]
(out / "marks.tsv").write_text("\n".join("\t".join(x) for x in [head] + lines) + "\n")
hits = [["test", "variant", "value", "video", "frame", "picture value", "order value", "maker"]]
for (t, g), m in marks.items():
    if t == "order" and m >= .95: continue
    hits += [[t, g, f"{x[0]:.3f}", x[1], str(x[2]), str(x[3]), str(x[4]), "third channel, apart" if x[1] in OTHER else ""] for x in sorted(real[t, g], reverse=True) if x[0] > m]
(out / "hits.tsv").write_text("\n".join("\t".join(x) for x in hits) + "\n")
frames = sum(d["frames"] for d in vids if d["collection"] != "twitter"); tw = sum(d["frames"] for d in vids if d["collection"] == "twitter")
print(f"{sum(d['collection'] != 'twitter' for d in vids)} videos, {frames} frames; Twitter clips {sum(d.get('clips', 0) for d in vids)}, {tw} frames; unread clips {sum(len(d.get('unread', [])) for d in vids)}")
print("places above a mark, variants that are not blind:", collections.Counter((h[3], h[0]) for h in hits[1:]))

P = json.load(open(sys.argv[3])); kinds = list(dict.fromkeys(p["kind"] for p in P)); rows = [["kind", "planted", "found by order", "found by picture", "found by either", "order values", "picture values"]]
for k in kinds:
    n = collections.Counter(); v = {"order": [], "picture": []}
    for p in P:
        if p["kind"] != k: continue
        got = {}
        for t in v:
            near = [(h[0], h[0] > marks[t, g] and not (t == "order" and marks[t, g] >= .95)) for g, l in p["best"][t].items() if "sham" not in g for h in l if abs(h[1] - p["at"]) <= (9 if k == "last 10" else 3) + (int(k[5:]) if k.startswith("held") else 0)]
            v[t].append(max([a for a, _ in near], default=0)); got[t] = any(b for _, b in near); n[t] += got[t]
        n["n"] += 1; n["either"] += any(got.values())
    rows.append([k, str(n["n"]), str(n["order"]), str(n["picture"]), str(n["either"])] + [" ".join(f"{x:.2f}" for x in v[t]) for t in v])
    print("  ".join(rows[-1][:5]))
(out / "planted.tsv").write_text("\n".join("\t".join(r) for r in rows) + "\n")
print("all:", sum(int(r[4]) for r in rows[1:]), "of", len(P))
