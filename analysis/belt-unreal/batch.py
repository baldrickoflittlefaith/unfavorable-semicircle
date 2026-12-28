"""batch.py HITS.txt OUTDIR : read.py for every place in HITS.txt (output of analysis/table-rows/unreal_scan.py, all hits), once a place, louder side. Prints one line a piece."""
from read import *
import re, os, sys
nm = None; seen = []; os.makedirs(sys.argv[2], exist_ok=True)
for l in open(sys.argv[1]):
    if "hits;" in l: nm = l.split(".mp4")[0].strip("⊕ ").strip()+".mp4"; continue
    m = re.findall(r"[-\d.]+|'L-R'|'[LR]'", l)
    if len(m) < 11 or m[5] not in ("'L'", "'R'", "'L-R'"): continue
    a, b, T = float(m[6]), float(m[7]), float(m[8])/1000; q = [s for s in seen if s[0] == nm and abs(s[1]-a) < .15 and abs(s[2]/T-1) < .003 and b <= s[3]+.05]
    if q: continue
    seen.append((nm, a, T, b)); x, sr = sound(nm); y = x[int(a*sr):int(b*sr)]; ch = "LR"[int(y[:, 1].std() > y[:, 0].std())]; n = int(round((b-a)/T)); o = f"{sys.argv[2]}/{nm[5:7]}_{a:.2f}_{ch}.npz"
    try: r = read(side(x, ch), sr, a, n, T, None, verbose=0)
    except Exception as e: print(nm, a, "failed", type(e).__name__, e, flush=True); continue
    np.savez(o, **r, name=nm, ch=ch, a=a, n=n); D = np.median(r["D"], 0)
    print(nm, ch, "%.2f" % a, "row %.4f rows %d rule %.2f errors %s within %s | class %d outer %d %d name %d flags %d | position %d to %d" % (r["T"]*1e3, n, r["rule"], r["err"].round(1), r["within"].round(2), D[23], D[31], D[32], D[35], D[43], r["P"][0], r["P"][-1]), flush=True)
