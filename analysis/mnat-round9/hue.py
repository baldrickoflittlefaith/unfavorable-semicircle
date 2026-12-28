"""hue.py OUTDIR: test 3. Do neighbouring frames share their largest and smallest number but not their hue? Run from the project folder. Marks in CHECKS.txt."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, subprocess, glob, pathlib, numpy as np
O = pathlib.Path(sys.argv[1])/"hue"; O.mkdir(parents=True, exist_ok=True); Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
L = [("BREADTH 0", Y+"*BREADTH 0*"), ("BREADTH 1", Y+"*BREADTH 1*"), ("STEM", "one-offs/second-channel/*STEM*"), ("CULLET", "one-offs/ot-channel/*CULLET*"), ("DIAGONAL", "one-offs/second-channel/*DIAGONAL*"), ("DUAL 0", Y+"*DUAL 0*"), ("DUAL 5", Y+"*DUAL 5*.webm"), ("SLIM 0", Y+"*SLIM 0*"),
     ("SLIM 1", Y+"*SLIM 1-*"), ("FEND 1", Y+"FEND 1-*"), ("FEND 5", Y+"FEND 5*"), ("FOND 0", Y+"FOND 0*"), ("MOTH 0", Y+"*MOTH 0*"), ("LOCUS 0", Y+"*LOCUS 0*"), ("LOCUS 1", Y+"*LOCUS 1-*"), ("ROOT", T+"*ROOT*"), ("HARVEST, last eighth", "one-offs/second-channel/*HARVEST*")]
def colours(n, pat):
    p = O/(n+".npy")
    if not p.exists():
        f = sorted(glob.glob(pat))[0]; a = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=40:40,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
        np.save(p, np.frombuffer(a, np.uint8).reshape(-1, 3))
    return np.load(p).astype(np.int16)
def hue(c):
    c = c.astype(np.float32); m, n = c.max(1), c.min(1); d = np.maximum(m-n, 1); k = c.argmax(1); r, g, b = c.T
    return 60*np.select([k == 0, k == 1], [(g-b)/d % 6, (b-r)/d+2], (r-g)/d+4)
def shares(c, parts=64):
    A = np.zeros((parts, 2)); B = np.zeros((parts, 3, 2)); n = len(c); mx, mn, h = c.max(1), c.min(1), hue(c); C = mx-mn; w = np.minimum(np.arange(n)*parts//n, parts-1)
    for lag in range(1, 9):
        i = np.arange(n-lag); j = i+lag; ok = np.minimum(C[i], C[j]) >= 40; same = ok & (abs(mx[i]-mx[j]) <= 2) & (abs(mn[i]-mn[j]) <= 2); dh = abs((h[i]-h[j]+180) % 360-180) > 20
        A[:, 0] += np.bincount(w[i[same & dh]], minlength=parts); A[:, 1] += np.bincount(w[i[same]], minlength=parts)
        for q in range(3):
            o = [x for x in range(3) if x != q]; s = ok & (abs(c[i][:, o]-c[j][:, o]) <= 2).all(1); t = abs(c[i, q]-c[j, q]) >= C[i]/3; B[:, q, 0] += np.bincount(w[i[s & t]], minlength=parts); B[:, q, 1] += np.bincount(w[i[s]], minlength=parts)
    return A[:, 0]/np.maximum(A[:, 1], 1), A[:, 1], (B[..., 0]/np.maximum(B[..., 1], 1)).max(1)
def judge(n, c):
    a, m, b = shares(c); hot = (a >= .1) & (a >= 4*b) & (m >= 30); run = [i for i in range(61) if hot[i:i+4].all()]
    print("%-22s %8d frames  A in the 64 stretches: middle %.3f, highest %.3f; B middle %.3f, highest %.3f; pairs a stretch, middle %d; %s" % (n, len(c), np.median(a), a.max(), np.median(b), b.max(), np.median(m), "SECOND LAYER, stretches %d to %d" % (run[0]+1, run[-1]+4) if run else "no second layer"), flush=True); return a, b, run
if __name__ == "__main__":
    rng = np.random.default_rng(9)
    for n, p in L:
        if len(sys.argv) > 2 and sys.argv[2] not in n: continue
        c = colours(n, p); c = c[len(c)*7//8:] if "HARVEST" in n else c; a, b, run = judge(n, c)
        if n == "BREADTH 0": print("   A:", a.round(2).tolist(), "\n   B:", b.round(2).tolist())
        if n in ("BREADTH 0", "HARVEST, last eighth"): continue
        for sh in (.01, .02, .05, .1):   # laid on by us: largest and smallest number stay, the hue comes from a random other frame
            k = int(len(c)*sh); s = int(rng.integers(len(c)-k)); d = c.copy(); x = c[s:s+k].astype(float); z = hue(c)[rng.integers(0, len(c), k)]; mx, mn = x.max(1), x.min(1); q = lambda t: mn+(mx-mn)*np.clip(np.abs((z/60-t+3) % 6-3)-1, 0, 1); f = lambda t: mn+(mx-mn)*np.clip(2-np.abs((z/60-t+3) % 6-3), 0, 1)
            d[s:s+k] = np.stack([f(0), f(2), f(4)], 1).round(); aa, _, bb = shares(d); hot = (aa >= .1) & (aa >= 4*bb); w0, w1 = s*64//len(c), (s+k)*64//len(c); print("     laid on by us, %2.0f %% of the list: highest A %.2f, B there %.2f, %d stretches pass in a row" % (100*sh, aa[w0:w1+1].max(), bb[w0:w1+1].max(), max([sum(1 for _ in g) for v, g in __import__("itertools").groupby(hot) if v] or [0])), flush=True)
