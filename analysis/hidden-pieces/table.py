"""table.py : one line for each long soundtrack and side: what was found, else "none", with the reach measured on that same sound (reach_real.tsv: our own changed copies). Writes table.tsv."""
import pathlib, collections; from sounds import *
S = pathlib.Path("SCRATCH/hidden-pieces/scan"); reach = {l.split("\t")[0]: l.rstrip("\n").split("\t")[1:] for l in open("reach_real.tsv")}; num = lambda s: -1. if s == "-" else float(s.strip("*"))
hit = {"bering": "joins found: 2,690.345, no repeats, settings open (a tribute, not an original)", "golden": "pieces found: 1,615.83, advance 506 (slowed and raised 3.193 times)", "neo": "pieces found: 5,160, advance 346 (14.9 times slower)", "form": "pieces found: 5,160, advance about 1,208 (4.27 times slower)", "form2": "pieces found: 5,160, advance about 1,151 (4.48 times slower)", "retio": "joins found: 1,853.0, advance not measurable (parts left out)", "wingset": "joins found: 1,853.0, advance not measurable (parts left out)", "sqen": "OPEN: a dip every 3,839.4 samples, no repeats, not a length of SoundTouch", "resqen": "OPEN: a dip every 3,839.4 samples, no repeats, not a length of SoundTouch"}
def verdict(n):
    b = n.split("/")[-1].lower(); return hit["form2"] if b == "form-2" else hit["form"] if "form" in n.lower() else hit.get(b)
o = open("table.tsv", "w"); print("sound", "side", "seconds", "stretches of 30 s", "result", "would have seen repeats (slowed 1.5)", "would have seen joins (pitch halved)", sep="\t", file=o); N = collections.Counter()
for n, c, sr, ch, d, f in table():
    for s in range(min(2, int(ch))):
        p = S/("%s_%d.npz" % (n.replace("/", "~"), s)); r = reach.get(n)
        if not p.exists(): v, k, a, b = "not covered: "+("too short" if n in ("one-offs/zufcho", "one-offs/brill-49999-short") else "the same as the left side" if n in ("one-offs/nameless", "one-offs/hull", "one-offs/delock", "series/dual-9", "series/dual-0") else "silent"), 0, "-", "-"
        else:
            k = len(np.load(p)["at"]); v = verdict(n) or "none"
            a = "not measured" if not r else "yes" if max(num(r[1]), 0) >= 8 else "no"; b = "not measured" if not r else "yes" if max(num(r[6]), num(r[7])) >= 8 or r[8].endswith("*") else "no"
            if v == "none": v = {"yesyes": "none, where the test would have seen both kinds", "yesno": "none; joins of a sped-up or lowered sound could be missed", "noyes": "none; repeats could be missed"}.get(a+b, "none; the test is weak or unmeasured here")
        N[v] += 1; print(n, s, d, k, v, a, b, sep="\t", file=o)
for v, k in N.most_common(): print(k, v)
