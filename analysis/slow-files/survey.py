"""survey.py PIECES LIST OUT.tsv [ID ...]: measurements A and B on every soundtrack and side. One line for each rate tried, and one line 'edge' for each side."""
import sys, pathlib, subprocess, time, numpy as np, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from measure import *
P = pathlib.Path(__file__).resolve().parents[2]; ROUND = [20, 25, 50, 75, 100, 150, 200, 250, 300, 400, 500, 600, 625, 650, 700, 750, 800, 900, 1000, 1200, 1250, 1500, 1600, 2000, 2205, 2400, 2500, 2756.25, 3000, 3200, 4000, 4410, 4800, 5000, 5512.5, 6000, 7000, 7350, 8000]
D = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[3]); done = {l.split("\t")[0] for l in open(out)} if out.exists() else set(); o = open(out, "a")
if not done: o.write("id\tside\tcodec\twhat\trate or edge\tline or drop\ttie\twrong tie\tshare\twrong share\tblock multiple\tother multiples\tfile\n")
for l in open(P/sys.argv[2]):
    i, d, ch, _, f = l.rstrip("\n").split("\t")
    if i in done or (sys.argv[4:] and i not in sys.argv[4:]): continue
    a = np.load(D/(i+".npy")); name = f.split("/")[-1][:50]
    if not a.shape[1]: o.write(f"{i}\t-\t-\tsilent"+"\t"*9+name+"\n"); continue
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout.strip().split(","); codec, sr = q[0], float(q[1]); base = 50. if codec == "opus" else sr/1024 if codec in ("aac", "vorbis") else sr/1152
    t0 = time.time()
    for s, X in sides(a):
        rows = []; dr, at = edge(spectrum(X)); rows.append(("edge", at, dr) + ("",)*6); Fs = flatten(X); fr, r = clock(Fs); top = []; long = len(X) > 1
        mult = lambda q: abs(q/base-round(q/base))*base < .06
        near = lambda q: r[max(int(round(q*N/FS))-2, 0):int(round(q*N/FS))+3].max()
        nm = 0
        for k in np.argsort(-r)[:30000]:
            x = float(fr[k])
            if r[k] < 4 or len(top) >= 24: break
            if any(abs(x-y) < 2 for y in top): continue
            if mult(x):
                nm += 1
                if nm > 6: continue
            top.append(x)
        rates = sorted(set(round(x, 3) for x in top) | {x for x in ROUND if near(x) >= 4 or not long})
        B1 = 1 << 12 if long else 1 << 10; A = {}
        for x in rates:
            B = 1 << 14 if x < 300 and long else 1 << 12 if x < 300 else B1
            if B not in A: A[B] = Ties(Fs, B, 2500)
            T = A[B]; m = T.level(x); w = [T.level(x+e) for e in (-11.7, 7.3, 17.9)]; oth = ""
            if mult(x): n0 = round(x/base); oth = "%.1f" % np.median([near((n0+j)*base) for j in (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6) if n0+j > 1 and (n0+j)*base < 7990])
            rows.append(("rate", x, near(x), m[0], max(v[0] for v in w), m[1], max(v[1] for v in w), str(round(x/base)) if mult(x) else "", oth))
        for w in rows: o.write("\t".join([i, s, codec]+[("%.3f" % v if isinstance(v, float) else str(v)) for v in w]+[name])+"\n")
    o.flush(); print(i, name, "%.0f s" % (time.time()-t0), flush=True)
