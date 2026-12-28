"""extras.py: posting hours, titles and large offsets -> extras.txt. Run: python3 -I analysis/file-habits/extras.py"""
import csv, json, math, re
H = "analysis/file-habits/"; out = open(H + "extras.txt", "w")
def say(s): print(s); print(s, file=out)
t = open("analysis/audit/dates.txt").read().split("2. The channel")[0]; A = [int(m[1]) for l in t.splitlines() if "BRINE" not in l and (m := re.search(r"2016 (\d\d):", l))]
B = [int(v["posted_utc"][11:13]) for v in json.load(open("sources/web-finds/third-channel-live/channel.json"))["videos"] if v.get("posted_utc")]
def fisher(a, b, c, d):
    n = a + b + c + d; p = lambda x: math.comb(a + b, x) * math.comb(c + d, a + c - x) / math.comb(n, a + c); return sum(p(x) for x in range(max(0, a - d), min(a + b, a + c) + 1) if p(x) <= p(a) * (1 + 1e-9))
a, b = sum(h < 6 for h in A), sum(h < 6 for h in B); say(f"posted 00:00-05:59 UTC: second channel, Feb-May 2016 without BRINE, {a} of {len(A)}; third channel {b} of {len(B)}; p = {fisher(a, len(A) - a, b, len(B) - b):.2f}")
W = {}
for r in csv.DictReader(open(H + "measures.tsv"), delimiter="\t"):
    if r["account"] != "copy" and r["sound"] == "present": W.setdefault((r["account"], r["work"]), []).append(min(float(r["dc_l"]), float(r["dc_r"])))
for lim in (.5,):
    c = {}
    for (ac, w), v in W.items():
        c.setdefault(ac, [0, 0, []]); c[ac][1] += 1; m = sorted(v)[len(v) // 2]
        if min(v) < -lim: c[ac][0] += 1; c[ac][2].append(f"{w} {min(v):.2f}")
    for ac, v in c.items(): say(f"{ac}: {v[0]} of {v[1]} works sit further than {lim} below the middle line: {', '.join(v[2])}")
