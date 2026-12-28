"""index_forms.py HEADS : the search index of public Blueprints: does every word get a new number, or do old words keep theirs? By version. Run: python3 -I index_forms.py HEADS"""
import sys, os, struct, collections, re
H = sys.argv[1]; C = collections.defaultdict(collections.Counter); tails = collections.defaultdict(collections.Counter); ex = {}
for f in sorted(os.listdir(H)):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e" or b"K2Node" not in b: continue
    v = struct.unpack_from("<i", b, 12)[0]; best = None
    for m in re.finditer(rb'(?:[\x09\x0a\x0d\x20-\x7e]\0){100,}', b):
        if best is None or len(m.group()) > len(best): best = m.group()
    if best is None: continue
    t = best.decode("utf-16le"); n = [int(a) for a in re.findall(r'"(\d+)"', t)]
    if len(n) < 20 or '":' not in t: C[v]["other text"] += 1; continue
    # last number against how many strings; and whether any number returns
    k = "every word a new number" if len(set(n)) == len(n) else "old words keep theirs"; C[v][k] += 1
    s = re.sub(r"\d+", "N", t); r = re.findall(r'\{("N":"N"(?:,"N":(?:"N"|false|true))*)\}', s)
    for a in r: tails[v][a.count('"N":"N"'), a.count("false"), a.count("true")] += 1
    ex.setdefault((v, k), t[-160:])
for v in sorted(C): print(v, dict(C[v]), "| pins as (words, false, true):", tails[v].most_common(6))
for k, t in ex.items(): print(k, t)
