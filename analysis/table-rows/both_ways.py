"""both_ways.py FORWARDS.jsonl BACKWARDS.jsonl: are the rows found backwards those found forwards, at mirrored times?"""
import sys, json, judge
A = {}; B = [json.loads(l) for l in open(sys.argv[2])]
key = {"D9X9r2QYFlc": "BRILL 49999", "254167": "BRINE 14", "544105": "BRINE 4", "629096": "BRINE 3"}
for l in open(sys.argv[1]):
    h = json.loads(l)["f"]
    for b in B:
        nm = b["f"].split("/")[-1]
        if nm.split("-")[0] in h or any(k in h and v in nm for k, v in key.items()): A[nm] = json.loads(l)
for b in B:
    nm = b["f"].split("/")[-1]
    if nm not in A: print("no partner", nm[:30]); continue
    a = A[nm]; E = b["sec"]; f, r = judge.runs(a["R"]), judge.runs(b["R"])
    hit = lambda x, Y, m: any(abs(x["T"]/y["T"]-1) < .002 and (E-y["b"]-1 if m else y["a"]-1) < (x["b"]) and (E-y["a"]+1 if m else y["b"]+1) > x["a"] for y in Y)
    s = [g for g in f if g["best"]["Z"] >= 15]; t = [g for g in r if g["best"]["Z"] >= 15]
    print(f"{nm[:30]}: forwards {len(f)} runs, backwards {len(r)}. Of the stronger ones (Z 15 and more) {sum(hit(g, r, True) for g in s)} of {len(s)} are found backwards at the mirrored time, and {sum(hit(g, f, True) for g in t)} of {len(t)} the other way round")
