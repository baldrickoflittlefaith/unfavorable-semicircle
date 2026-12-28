"""table.py RESULTS PART OUT.tsv : the survey as a table WITHOUT the readings (PART survey or mp4). Prints sums and every reading that passes both marks as place and numbers only."""
import sys, json, collections
from validate import hit
R, part, out = sys.argv[1:4]; D = [json.loads(l) for k in "01" for l in open("%s/%s_%s.jsonl" % (R, part, k))]
o = open(out, "w"); o.write("id\tname\tcopy\tseconds\tstretches\trows searched\tsides alike or one side\treadings over 12 bits\tmost bits L\thighest spacing C with L over 30\tpass both marks\n"); c = collections.Counter(); r = collections.Counter()
for d in sorted(D, key=lambda d: d["name"]):
    h = d["hits"]; cp = "aac, held decoded" if d["copy"] == "raw" else d["copy"]
    if "423804" in d["name"]: cp = "unknown, held decoded"
    k = (cp, "none searched" if not d["rows"] else "alike" if d["one_side"] else "differ"); c[k] += 1; r[k] += d["rows"]
    o.write("\t".join(map(str, [d["id"], d["name"], cp, d["seconds"], d["stretches"], d["rows"], "yes" if d["one_side"] else "no", d["n_read"], h[0]["L"] if h else "", max([x["C"] for x in h if x["L"] > 30], default=""), sum(map(hit, h))]))+"\n")
    for x in h:
        if hit(x): print("PASS", d["name"], {a: x[a] for a in x if a != "text"})
print(len(D), "soundtracks,", len({d["id"] for d in D}), "different ids,", sum(d["stretches"] for d in D), "stretches,", sum(d["rows"] for d in D), "rows,", sum(d["n_read"] for d in D), "readings")
for k in sorted(c): print("  %-22s %-14s %4d soundtracks %6d rows" % (*k, c[k], r[k]))
