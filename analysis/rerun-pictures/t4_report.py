"""Best places of the added sources against the bars of the old run, and repeats of old results.   PY -B analysis/rerun-pictures/t4_report.py OUTDIR
The bars are read from analysis/woven-sources/report-SCALE.txt: same luck sources, same script."""
import sys, glob, pickle, re, os
O = sys.argv[1]; TN = ["as it is", "turned 90", "turned 180", "turned 270", "flipped left-right", "flipped, turned 90", "flipped top-bottom", "flipped, turned 270"]
for sc in ("same", "closed", "half", "panel"):
    bar = {}; old = {}
    for f in [f"analysis/woven-sources/report-{sc}.txt"] + (["analysis/woven-sources/report-closed-fond-bands.txt"] if sc == "closed" else []):
        for l in open(f):
            m = re.match(r"(.+) \| bar J ([\d.]+) \((.+)\), Z ([\d.]+) \((.+)\), from", l)
            if m: p = m[1]; bar[p] = (float(m[2]), m[3], float(m[4]), m[5])
            m = re.match(r"  best by (J|Z): (.+)", l)
            if m: [old.setdefault((p, x.rsplit(" ", 1)[0]), {}).update({m[1]: float(x.rsplit(" ", 1)[1])}) for x in m[2].split(", ")]
    n = same = 0; tried = 0; hits = []; best = {}
    for f in sorted(glob.glob(f"{O}/{sc}-*.pkl")):
        name, shp, t, res = pickle.load(open(f, "rb")); new = name.split(" @")[0] in ("FMI", "REVI", "STRAND", "BRING"); tried += t if new else 0
        if new: print(f"{sc}: {name} {shp}: places x settings {t:.2e}; parts measured {len(res)}: {', '.join(res) or 'NONE'}")
        for p, d in res.items():
            for k in "JZ":
                if k not in d: continue
                b = bar[p][0 if k == "J" else 2]; w = bar[p][1 if k == "J" else 3]; fm = "%.3f" if k == "J" else "%.1f"; x = float(fm % d[k][0])
                if (p, name) in old and k in old[p, name]: n += 1; same += x == old[p, name][k]; print("   repeat", p, name, k, x, "old", old[p, name][k]) if x != old[p, name][k] else None
                elif w == name: n += 1; same += abs(x - b) < 1e-9; print("   repeat of bar", p, name, k, x, "old", b) if x != b else None
                if new: best.setdefault(p, []).append((d[k][0] / b, k, name))
            if new and all(k in d for k in "JZAB"):
                a, b = d["A"], d["B"]; near = a[3] == b[3] and abs(a[1] - b[1]) <= 2 and abs(a[2] - b[2]) <= 2; j, z = d["J"][0] / bar[p][0], d["Z"][0] / bar[p][2]; sharp = max(d["J"][11], d["Z"][11]) < 2 / 3
                kind = "HIT" if j >= 1.2 and z >= 1.2 and near and sharp else "possible" if j > 1 and z > 1 else "halves agree" if near else ""
                if kind: hits.append(f"   {kind}: {name} on {p}: J {d['J'][0]:.3f} = x{j:.2f} of the bar, Z x{z:.2f}, halves agree {near}, sharp {sharp}; {TN[d['J'][3]]}, corner at row {d['J'][1]}, column {d['J'][2]}, {d['J'][4:7]}; A chose {a[1:4]}, B chose {b[1:4]}")
    print(f"== {sc}: old numbers repeated {same} of {n}; places x settings for the new sources {tried:.2e}; above a bar or halves agreeing: {len(hits)}"); print("\n".join(hits))
    for p, v in best.items(): v.sort(reverse=True); print("  ", p, "nearest to a bar:", ", ".join(f"{q[2]} {q[1]} x{q[0]:.2f}" for q in v[:2]))
