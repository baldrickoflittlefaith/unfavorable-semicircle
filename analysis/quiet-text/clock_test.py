"""clock_test.py SURVEY.jsonl LIST DICTIONARY : the leads by the marks (new-weighted lead over the control's highest, fwd 25 or more, error 3 or less), then the two further marks.
WORDS: share of the letters that stand in dictionary words of 3 letters or more. CLOCK: error of the reading at the lead's rate and at rates 1, 2 and 3% off, each with its own best starting place; a text has one rate, a wave that repeats reads as well at others.
A plant of our own in silence is measured first."""
import sys, json, re, plant; from plant import *
W = {l.split("/")[0].strip().lower() for l in open(sys.argv[3], encoding="utf-8", errors="replace")}; path = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")}
def words(t): w = re.findall("[A-Za-z]+", t.replace("\\n", " ")); n = sum(map(len, w)); return sum(len(x) for x in w if len(x) > 2 and (x.lower() in W or x.lower().rstrip("s") in W))/max(n, 1)
def clock(x, R, t0, sign, n):
    out = []
    for d in (0, -.03, -.02, -.01, .01, .02, .03):
        r = read(x, SR, R*(1+d), t0+n/2/R-n/2/R/(1+d), sign, n); out.append("%.2f/%d" % (r["sg"], r["fwd"]-r["back"]))
    return " ".join(out)
core.OP, core.STAGES = 12/(2*np.pi), 2; lim = float(sys.argv[4]) if len(sys.argv) > 4 else 49.4
w, _ = wave(TXT[3000:9000], 300.); w = w*.1/w.std(); x = torch.tensor(w, device=dev, dtype=torch.float32); print("columns: lead, words, error/gain at the rate, then 3, 2, 1% below and 1, 2, 3% above\nPLANT, OURS   ", clock(x, 300., 2., 1, 192), flush=True)
C = []
for l in open(sys.argv[1]):
    r = json.loads(l)
    for c in r.get("c", []):
        if "fwd" in c and c["sg"] <= 3 and c["fwd"] >= 25 and (c["fwd"]-c["back"])*share(c["text"]) > lim: C.append((round((c["fwd"]-c["back"])*share(c["text"]), 1), r, c))
C.sort(key=lambda q: -q[0]); print(len(C), "leads over", lim)
for g, r, c in C[:40]:
    _, _, ch, _, f = path[r["id"]]; a = audio(P/f, min(int(ch), 2), SR, r["t"], 32); s = a[0] if r["side"] in ("one", "L") else a[1] if r["side"] == "R" else (a[0]+a[1])/2 if r["side"] == "M" else (a[0]-a[1])/2
    opus = "opus" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout
    x = undo(torch.tensor((s-s.mean())[None].copy(), device=dev, dtype=torch.float32), SR, torch.tensor([opus], device=dev))[0]
    print(g, f.split("/")[-1][:18], r["side"], round(r["t"]+c["t"], 1), "R %.2f" % c["R"], "words %.2f" % words(c["text"]), clock(x, c["R"], max(c["t"], 0), c["sign"], c["n"]), "|", c["text"][:60], flush=True)
