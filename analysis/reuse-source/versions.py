"""versions.py TWITTER_FOLDER OUT.tsv: lists every distinct soundtrack (by MD5 of the undecoded sound) of the voice clips on Twitter, with its letter and how many files share it."""
import sys, csv, subprocess, re, os, collections, hashlib, tempfile
R, O = sys.argv[1:3]; out = open(O, "w"); n = collections.Counter(); ex = {}; J = []
def md5(b):
    "MD5 of each file's sound, 40 files to one ffmpeg"
    with tempfile.TemporaryDirectory() as d:
        c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]
        for p in b: c += ["-i", p]
        for i in range(len(b)): c += ["-map", f"{i}:a:0", "-c", "copy", "-f", "md5", f"{d}/{i}"]
        if subprocess.run(c, capture_output=True).returncode == 0: return [open(f"{d}/{i}").read().strip()[4:] for i in range(len(b))]
    if len(b) == 1: return ["none"]
    h = len(b)//2; return md5(b[:h])+md5(b[h:])
for s, f in (("EL", "el"), ("RIA", "ria"), ("LEE", "lee"), ("NIL", "nil"), ("POINT", "point")):
    for r in csv.DictReader(open(f"transcripts/twitter/{f}.csv", encoding="utf-8")):
        p = os.path.join(R, s+" series", r["file"])
        if os.path.exists(p): J.append((s, r["transcript"], p))
for i in range(0, len(J), 40):
    b = J[i:i+40]
    for (s, t, p), m in zip(b, md5([x[2] for x in b])): n[s, t, m] += 1; ex.setdefault((s, t, m), p)
for k in sorted(n): out.write("\t".join([*k, str(n[k]), os.path.relpath(ex[k], R)])+"\n")
c = collections.Counter(k[:2] for k in n)
for s in ("EL", "RIA", "LEE", "NIL", "POINT"): v = [c[k] for k in c if k[0] == s]; print(s, "letters", len(v), "versions per letter", min(v, default=0), "to", max(v, default=0), "total", sum(v))
d = collections.defaultdict(dict)
for s, c0, m in n: d[c0][s] = m
print("letters where EL, RIA, LEE and NIL are byte-identical:", sum(len({v[s] for s in ("EL", "RIA", "LEE", "NIL")}) == 1 for v in d.values()), "of", len(d))
