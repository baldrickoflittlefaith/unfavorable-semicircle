"""followgsm.py WORK PROJECT > followgsm.txt: rules F1 and F5 for the GSM hits, and longer stretches for slow ones."""
import sys, subprocess, glob, numpy as np, detect as D; from detect import G, H
W, PR = sys.argv[1:3]; T = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(H+"/list.tsv")}
def get(i, side, t, d): f = PR+"/"+T[i][5]; q = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")); ch = min(2, int(T[i][4])); x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", f, "-t", str(d), "-map", "0:a:0", "-ac", str(ch), "-ar", str(q), "-f", "s16le", "-"], capture_output=True).stdout, "<i2").reshape(-1, ch); return x[:, side].astype(float)/32768, q
def above(x, FS, P): n = len(x)//65536*65536 or len(x); b = x[:n].reshape(-1, min(65536, n)); s = (abs(np.fft.rfft((b-b.mean())*np.hanning(b.shape[1]), axis=1))**2).mean(0); f = np.linspace(0, FS/2, len(s)); return s[f > 1.1*80/P*FS].sum()/s[f > 1].sum()
src = open(D.__file__).read(); LG = {"D": D}; exec(src.replace("FS*120", "FS*400").replace("ac = np.fft.irfft(np.abs(F)**2, m)[:min(n//4, FS//2)]", "ac = np.fft.irfft(np.abs(F)**2, m)[:min(n//4, FS)]").replace("__file__", "D.__file__"), LG)
print("sound\tstretch\tG\tperiod\tchanges\treturn\tpower above 1.1 x half the point rate that GSM would have")
from scipy.signal import decimate
def G4(x, FS): r = LG["G"](decimate(x, 4, ftype="fir"), FS//4); return r[0], r[1]*4, r[2], r[3]   # long stretches, a quarter of the samples
def show(n, t, x, FS, g=G): r = g(x, FS); print(n, t, "%.3f" % r[0], "%.2f" % r[1], r[2], "%.3f" % r[3], "%.4f" % above(x, FS, r[1]) if r[1] else "-", sep="\t", flush=True)
for f in sorted(glob.glob(W+"/snd/ours_*-gsm-*.npy")): show(f.split("/")[-1][:-4], "all", np.load(f)/32768., 44100)
for i, s in (("f47ccf3f", 0), ("5e1085c4", 0), ("9fd825ec", 0), ("5a71ba4a", 0), ("6c5ca3fd", 0)):
    x, q = get(i, s, 0, 60); k = np.flatnonzero(abs(x) > .02); x = x[k[0]:k[-1]]; [show(i+" "+T[i][2], "half %d" % (h+1), x[h*len(x)//2:(h+1)*len(x)//2], q) for h in (0, 1)]
a, q = get("f47ccf3f", 0, 0, 60); b, _ = get("5a71ba4a", 0, 0, 60); c, _ = get("5e1085c4", 0, 0, 60); d, _ = get("9fd825ec", 0, 0, 60); r = lambda u, v: float(np.corrcoef(u[:min(len(u), len(v))], v[:min(len(u), len(v))])[0, 1]); print("likeness 621998 with 859927: %.4f; 781246 with 223900: %.4f" % (r(a, b), r(c, d)))
for i, s, L in (("d747a3b6", 1, (100, 600, 1100)), ("c685bb18", 1, (0, 125, 249)), ("ed09ace4", 0, (0, 30)), ("db7690b8", 1, (60, 300, 570)), ("cf174f35", 0, (100, 500, 851)), ("99dc989b", 0, (146, 500, 851)), ("304c1dc1", 0, (245, 795, 1345)), ("4210cd56", 1, (300, 1114, 1900)), ("cf174f35", 1, (100, 600)), ("e92ae4d9", 0, (0,)), ("c685bb18", 1, (0,))):
    for t in L: big = i == "d747a3b6" or (i, s) == ("cf174f35", 1) or t == 0 and L == (0,); x, q = get(i, s, t, 400 if big else 60); show(i+" "+T[i][2]+(" R" if s else " L"), "from %d s" % t, x, q, G4 if big else G)
