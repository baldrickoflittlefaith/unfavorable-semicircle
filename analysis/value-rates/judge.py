"""judge.py RATES.jsonl TABLE.tsv [-v] : applies the marks of CHECKS.txt to every sound; one row a side in TABLE, a verdict a sound in print."""
import sys, json, math, numpy as np
BASE = {"50": 50., "44.1/1024": 44100/1024, "48/1024": 48000/1024, "44.1/1152": 44100/1152, "48/1152": 48000/1152}
def block(f, tol, own):
    for n, b in BASE.items():
        if n not in own: continue
        if abs(f-round(f/b)*b) <= tol: return n
    return ""
def families(codec, sr): return {"opus": ["50"], "mp3": ["44.1/1152" if sr == 44100 else "48/1152"]}.get(codec, ["44.1/1024" if sr == 44100 else "48/1024"])
def judge(v, own):
    """best curve of one side -> (class, rate, line, count, K, explained, lines outside blocks)"""
    K = v["K"]; tol = max(.07, 1.01*v["bin"]); need = min(K, max(3, math.ceil(.03*K))); best = None; many = 0
    for c in ("d2", "t2", "w4"):
        L = [x for x in v[c] if x[3] >= 12 and x[2] >= need]; fam = {}
        for x in L: fam.setdefault(block(x[0], tol, own), []).append(x)
        free = list(fam.pop("", []))
        for n, X in fam.items():
            g = sorted(x[4] for x in X)
            for x in X:
                if len(X) == 1 or x[4] >= 5*np.median([y[4] for y in X if y is not x]): free.append(x)
        many = max(many, len(free))
        for x in free:
            e = [y for y in free if min(abs(y[0]*q/x[0]-round(y[0]*q/x[0]))*x[0]/q for q in (3, 4)) <= tol*1.5]; s = len(e)/len(free)
            if s >= .5:
                k = (len(e), x[4]); t = (k, c, x, s, len(free))
                if best is None or k > best[0]: best = t
    return best, many
if __name__ == "__main__":
    o = open(sys.argv[2], "w"); o.write("id\tname\tcodec\tsample rate\tseconds\tside\tstretches\tverdict\tcurve\trate\tmean\tstretches with line\tgeometric mean\t-log10 chance\tshare explained\tlines outside blocks\n"); n = {}
    for l in open(sys.argv[1]):
        r = json.loads(l); S = r["sides"]; w = []
        if not S: o.write(f"{r['id']}\t{r['name']}\t{r['codec']}\t{r['sr']}\t{r['dur']:.1f}\t-\t0\tSILENT"+"\t"*8+"\n"); n["SILENT"] = n.get("SILENT", 0)+1; continue
        for s, v in S.items():
            b, m = judge(v, families(r["codec"], r["sr"])); q = "RATE" if b else "MANY LINES" if m else "none"; x = b[2] if b else ["", "", "", "", ""]
            o.write(f"{r['id']}\t{r['name']}\t{r['codec']}\t{r['sr']}\t{r['dur']:.1f}\t{s}\t{v['K']}\t{q}\t{b[1] if b else ''}\t{x[0]}\t{x[1]}\t{x[2]}\t{x[4]}\t{x[3]}\t{'%.2f' % b[3] if b else ''}\t{m}\n"); w.append((q, s, x[0], x[2], v["K"], x[4], m))
        q = "RATE" if any(a[0] == "RATE" for a in w) else "MANY LINES" if any(a[0] == "MANY LINES" for a in w) else "none"; n[q] = n.get(q, 0)+1
        if q != "none" or "-v" in sys.argv: print(q.ljust(11), r["id"], r["name"][:44].ljust(44), "%.0f s" % r["dur"], " | ".join("%s %s (%s/%s) g%s of %d" % (a[1], a[2] or a[0], a[3], a[4], a[5], a[6]) for a in w))
    print(n)
