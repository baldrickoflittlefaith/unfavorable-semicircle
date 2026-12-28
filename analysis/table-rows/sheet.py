"""sheet.py RESULT.jsonl OUT.png [NAME_PART ...]: the strongest run of each listed soundtrack laid out in its own rows, from a few rows before to a few after. Prints one line for each."""
import sys, json, numpy as np; from PIL import Image, ImageDraw
import judge; from confirm import load, level, rows, limits
C = []
for l in open(sys.argv[1]):
    d = json.loads(l); nm = d["f"].split("/")[-1]
    if sys.argv[3:] and not any(p in nm for p in sys.argv[3:]): continue
    r = judge.runs(d["R"])
    if not r: continue
    g = r[0]; T = g["T"]/1000; a, b = g["a"], min(g["b"], g["a"]+150*T); pad = 25*T; ch = {"both": "L", "L-R": "D"}.get(g["ch"], g["ch"]); x = load(d["f"], ch, a-pad, b+pad); top = {"S": 18000, "A": 18000, "B": 18000, "C": 5000, "D": 5000}.get(g["lv"], 1200); y = level(x, 2/T, top); n = 220; M = rows(y, T, n)[:200]; M = M/(M.std(1, keepdims=True)+.2*M.std()+1e-9); lo, hi = np.percentile(M, [2, 98]); im = Image.fromarray((np.clip((M-lo)/(hi-lo+1e-9), 0, 1)*255).astype("u1")).resize((220, 180)); C.append((nm[:26], g, len(r), im)); print(nm[:30], "| runs", len(r), "|", g["ch"], g["lv"], g["kind"], "T %.4f ms = %.2f values of 44,100, %.2f of 48,000" % (g["T"], g["T"]*44.1, g["T"]*48), "| %.1f to %.1f s" % (g["a"], g["b"]), "| Z %.0f m %.2f far %.1f H %.0f q %.1f hb %.0f" % tuple(g["best"][k] for k in ("Z", "m", "far", "H", "q", "hb")))
W = 7; S = Image.new("L", (W*230, (len(C)+W-1)//W*210), 12); D = ImageDraw.Draw(S)
for k, (nm, g, n, im) in enumerate(C): S.paste(im, (k % W*230, k//W*210+22)); D.text((k % W*230, k//W*210+1), nm.encode("ascii", "replace").decode()+"\n%.3f ms %.1fs" % (g["T"], g["a"]), fill=230)
S.save(sys.argv[2])
