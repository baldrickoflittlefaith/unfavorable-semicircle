"""plain_words.py DICTIONARY FILE.jsonl ... : added after the marks, and says so: every followed window of any gain is asked for a run of 15 or more characters made only of dictionary words of 3 letters or more (short words between them allowed) of which at least 8 in 10 are different words. Counted forwards on the readings, and on the same readings with their letters' words shuffled as luck."""
import sys, json, re, random
W = {l.split("/")[0].strip().lower() for l in open(sys.argv[1], encoding="utf-8", errors="replace")}; small = "a i an as at be by do go he if in is it me my no of on or so to up us we".split()
def runs(t):
    best = ""; cur = []
    for w in t.replace("\\n", " ").split(" ")+["\0"]:
        k = re.sub("[^a-z]", "", w.lower())
        if k in small or (len(k) > 2 and k in W): cur.append(w); continue
        s = " ".join(cur); d = {re.sub("[^a-z]", "", x.lower()) for x in cur}; s = s if len([x for x in d if len(x) > 3]) >= 3 and len(d) >= .8*len(cur) else ""; best = max(best, s, key=len); cur = []
    return best
for f in sys.argv[2:]:
    n = 0; out = []
    for l in open(f):
        r = json.loads(l)
        for c in r.get("c", []):
            if "text" in c: n += 1; b = runs(c["text"]); (len(b) >= 15 and c["sg"] <= 3) and out.append((len(b), round(c["fwd"]-c["back"]), c["sg"], r["id"], r["side"], round(r["t"]+c["t"], 1), c["R"], b))
    out.sort(reverse=True); print(f.split("/")[-1], n, "readings;", len(out), "with such a run and error 3 or less"); [print("  ", *o) for o in out[:14]]
