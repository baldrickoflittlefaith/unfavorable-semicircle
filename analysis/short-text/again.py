"""again.py RESULTS MP4DIR : do the readings of the second pass that pass both marks come back when the stretch starts elsewhere, and in the Vorbis copy? No reading is printed."""
import sys, json, random
from core import *; from validate import hit
R, M = sys.argv[1:3]; P = {f: {r[0]: r for r in (l.rstrip("\n").split("\t") for l in open("analysis/short-text/"+f))} for f in ("inputs_mp4.tsv", "inputs.tsv")}; J = []; C = []
for k in "01":
    for l in open("%s/mp4_%s.jsonl" % (R, k)):
        d = json.loads(l); H = [(d["id"], d["name"], x) for x in d["hits"] if hit(x)]; (C if "CLEAN" in d["name"] else J).extend(H)
J += random.Random(1).sample(C, 8)
def alike(a, b): return max(sum(1 for i, q in enumerate(b) if 0 <= i+k < len(a) and a[i+k] == q) for k in range(-len(b), len(a)))/len(a)
for i, name, h in J:
    out = []
    for f, back in (("inputs_mp4.tsv", 3), ("inputs_mp4.tsv", 7), ("inputs_mp4.tsv", 10), ("inputs.tsv", 7)):
        r = P[f][i]; ch = int(r[3]); s = max(0, h["t"]-back); x = audio(r[6].replace("NOISE", M), s, BL, ch=ch); y = x[0] if h["side"] == "L" else x[1] if h["side"] == "R" else x[0]-x[1]
        y = np.pad(y[:BL*SR], (0, max(0, BL*SR-len(y)))).astype("f4"); T = h["n"]/h["R"]
        g = [q for q in search(y[None], .35 if r[1] == "aac" else 1., [h["side"] == "D"]) if abs(q["R"]/h["R"]-1) < .02 and q["t"]+s < h["t"]+T+.1 and q["t"]+s+q["n"]/q["R"] > h["t"]-.1]
        out.append("%s %3.0f %%" % (r[1], 100*max([alike(h["text"], q["text"]) for q in g], default=0)))
    print("%-24s %11.2f s %7.1f a second %3d characters: " % (name[:24], h["t"], h["R"], h["n"]), " | ".join(out), flush=True)
