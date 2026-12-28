"""score.py: turns measures.tsv into one value per habit per work, by the rules in habits.txt -> by_work.tsv, scores.txt.   python3 -I analysis/file-habits/score.py"""
import csv, collections, math
H = "analysis/file-habits/"; R = [r for r in csv.DictReader(open(H + "measures.tsv"), delimiter="\t") if r["account"] != "copy"]
rule = {r["item"]: r for r in csv.DictReader(open(H + "frame_rule.tsv"), delimiter="\t")}
beat = {(r["account"], r["item"]): r for r in csv.DictReader(open(H + "beat.tsv"), delimiter="\t")}
OPUS = {r["path"]: r["acodec"] == "opus" for r in csv.DictReader(open(H + "probe.tsv"), delimiter="\t")}   # Opus removes any offset, so it can't be scored
F = lambda v: float(v) if v not in ("", None) else None
def vals(r):
    v = {}; w, h = int(r["w"]), int(r["h"]); v["size 50x50"] = "yes" if (w, h) == (50, 50) else "no" if max(w, h) not in (128, 640, 854, 1920) or r["account"] in ("first", "others") else ""
    v["square"] = "yes" if abs(w / h - 1) < .02 else "no"; v["saved speed"] = r["fps"]
    b = beat.get((r["account"], r["item"])); f = rule.get(r["item"])
    v["speed"] = "25 as 30" if r["fps"] == "30" and (r["speed"] == "25.0" or b and float(b["still"]) < .9 and b["splits"] == "8" and r["work"] in ("STEM", "MOTH", "LOCUS") or r["work"] in ("SECOND", "STRAND")) else "" if int(r["changes"] or 0) < 300 else "own" if r["speed"] == "own" else "other"
    v["repeat place (at 25)"] = "" if v["speed"] != "25 as 30" else "3" if f and .33 < float(f["head_start_from"]) < .34 else "4" if f and .49 < float(f["head_start_from"]) < .51 else "5" if f and .66 < float(f["head_start_from"]) < .67 else ""
    if r["work"] == "ROOT": v["speed"] = v["repeat place (at 25)"] = ""   # it is LOCUS 12 over again, so its beat is not its own
    if r["work"] in ("MOTH", "LOCUS") and b: v["speed"] = "25 as 30"; v["repeat place (at 25)"] = b["place"] if r["work"] != "MOTH" or " 0-" in r["item"] else ""   # too slow for frame_rule.py; places from step_size.py
    v["matrix"] = r["matrix"]; v["range"] = "studio" if F(r["yunder"]) < .005 and F(r["yover"]) < .005 else "full"
    v["last picture doubled"] = r["last_same"] if int(r["changes"] or 0) > .3 * min(int(r["frames"]), 40000) else ""
    v["sound"] = r["sound"] or "none"; v["channels"] = r["ach"]; lr = F(r["lr"]); v["left/right"] = "" if r["ach"] != "2" or lr is None else "same" if lr > .99 else "partly" if lr > .2 else "unrelated"
    d = F(r["alen"]) - F(r["vlen"]) if r["ach"] else None; v["lengths"] = "" if d is None else "equal" if abs(d) <= .1 else "sound longer" if d > 0 else "sound shorter"
    v["silent end"] = "" if r["sound"] != "present" else "yes" if F(r["tail_silent"]) > 5 else "no"; c = F(r["cutoff"]); v["cut under 14.5k"] = "" if c is None else "yes" if c < 14500 else "no"
    v["off-centre"] = "" if r["sound"] != "present" or OPUS.get(r["path"]) else "yes" if max(abs(F(r["dc_l"])), abs(F(r["dc_r"]))) > .01 else "no"; v["clipped"] = "" if r["sound"] != "present" else "yes" if F(r["clip"]) > .001 and F(r["peak"]) > .9 else "no"
    v["over full scale*"] = "" if r["sound"] != "present" else "yes" if F(r["peak"]) > 1 else "no"
    return v
W = {}
for r in R:
    w = "numbered series" if r["work"].startswith("unnamed-") else r["work"]
    if r["item"].startswith("♐AZO 0 "): continue   # the poorer copy
    W.setdefault((r["account"], w), []).append(vals(r))
names = list(vals(R[0])); one = {k: {h: (collections.Counter(v[h] for v in vs if v[h] != "").most_common(1) or [("", 0)])[0][0] for h in names} for k, vs in W.items()}
open(H + "by_work.tsv", "w").write("account\twork\t" + "\t".join(names) + "\n" + "".join("\t".join((*k, *(str(v[h]) for h in names))) + "\n" for k, v in one.items()))
def fisher(a, b, c, d):
    n = a + b + c + d; p = lambda x: math.comb(a + b, x) * math.comb(c + d, a + c - x) / math.comb(n, a + c); p0 = p(a); return sum(p(x) for x in range(max(0, a - d), min(a + b, a + c) + 1) if p(x) <= p0 * (1 + 1e-9))
out = open(H + "scores.txt", "w"); tests = 0
def say(s): print(s); print(s, file=out)
for title, acc, dis in (("YOUTUBE", ("first", "second", "newing"), (("OT",), ("third",), ("others",))), ("TWITTER", ("twitter1",), (("twitter2",),))):
    say(f"\n{title}: share of works with the accepted works' commonest value")
    for h in names:
        a = [v[h] for k, v in one.items() if k[0] in acc and v[h] != ""]
        if not a: say(f"{h:22s} nothing to score"); continue
        top, n = collections.Counter(a).most_common(1)[0]; s = f"{h:22s} {top:>9s}: accepted {n}/{len(a)} {'STEADY' if len(a) >= 8 and n / len(a) >= .8 else 'too few' if len(a) < 8 else 'varies'}"
        for d in dis:
            b = [v[h] for k, v in one.items() if k[0] in d and v[h] != ""]; m = sum(x == top for x in b)
            if b:
                p = fisher(n, len(a) - n, m, len(b) - m); tests += d != ("others",); s += f" | {d[0]} {m}/{len(b)} {'' if d == ('others',) else 'p=%.3g' % p} {'' if m == len(b) else dict(collections.Counter(x for x in b if x != top))}"
        say(s)
say(f"\n{tests} comparisons of accepted with disputed; the line for one of them is {0.05 / tests:.4f}; by luck about {tests * .05:.1f} fall under 0.05")
