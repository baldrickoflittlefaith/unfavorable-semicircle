"""quality.py BROAD.webm BRILL.webm SILVERLIGHT_DIR JFXWEBKIT HPS.tsv BRINE_BYTES_DIR LIBCEF QT5WEBKIT > quality.txt : how alike are the values heard and the genuine bytes, piece by piece (4,096 values), where the file is known?"""
import sys, re, os, csv, numpy as np
from losses import decode
BW, LW, SL, JFX, HPS, BB, CEF, QT = sys.argv[1:9]; A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); fs = 44100
def like(a, z): a = a-a.mean(); z = z-z.mean(); return float((a*z).sum()/np.sqrt((a*a).sum()*(z*z).sum()+1e-12))
def show(t, q, total): q = np.array(q); print("%s: %d pieces with a known file, %.0f%% of the sound; middle likeness %.2f; share of the known pieces at or over 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3: %s" % (t, len(q), 100*len(q)*4096/total, np.median(q), " ".join("%.0f%%" % (100*(q >= k).mean()) for k in (.95, .9, .8, .7, .6, .5, .4, .3))), flush=True)
def at(c, t, rate):
    a = max(0, int(min(t[0], t[-1])*fs)-50); z = int(max(t[0], t[-1])*fs)+100; k = np.arange(a, min(z, len(c))); g = lambda s: np.interp(s*fs, k, c[a:z]); return (g(t+.75/rate)-g(t+.25/rate))/(fs/rate/2)
F = {"libcef": np.fromfile(CEF, "u1").astype("f8"), "Qt5WebKit": np.fromfile(QT, "u1").astype("f8")}; q = []
for l in open(A+"/brine-cef/line.txt"):
    m = re.match(r"BRINE +(\d+) \| +(\d+) to +(\d+) .*?= (\w+) +(\d+) to", l)
    if m: v = np.load("%s/%s.npy" % (BB, m[1])).ravel(); a, z, o = int(m[2]), int(m[3]), int(m[5]); q += [like(v[i:i+4096].astype("f8"), F[m[4]][o+i-a:o+i-a+4096]) for i in range(a, z-4096, 4096)]
show("BRINE", q, 15*900000)
R = 4419.1909; c = np.r_[0, np.cumsum(decode(BW, fs)[:, 0], dtype="f8")]; G = {}; q = []; n = 4096; last = -9
for r in csv.reader(open(HPS), delimiter="\t"):
    t = float(r[0])
    if r[4] != "1" or t-last < n/R: continue
    if r[1] not in G: p = next((p for p in (SL+"/all/"+r[1], SL+"/"+r[1]) if os.path.isfile(p)), None); G[r[1]] = np.fromfile(p, "u1").astype("f8")
    o = int(round(float(r[2]))); b = G[r[1]][o:o+n]
    if len(b) == n and b.std() > 1: q.append(max(like(at(c, t+d/R+np.arange(n)/R, R), b) for d in np.arange(-.75, .76, .25))); last = t
show("BROAD", q, 14.13e6)
J = np.fromfile(JFX, "u1").astype("f8"); x = decode(LW, fs)
for s in (0, 1):
    c = np.r_[0, np.cumsum(x[:, s], dtype="f8")]; q = []
    for l in open(A+"/mnat-files/cover.txt"):
        m = re.match(r" +(forwards|backwards) +(\d+) +(\d+):(\d+) to (\d+):(\d+) ", l)
        if not m: continue
        d = 1 if m[1] == "forwards" else -1; C = int(m[2]); a, z = int(m[3])*60+int(m[4]), int(m[5])*60+int(m[6])
        for i in range(a*5000, z*5000-4096, 4096):
            k = C+d*(i+np.arange(4096)); b = J[k]
            if b.std() > 1: q.append(max(like(at(c, (i+np.arange(4096)+e)/5000, 5000.), b) for e in np.arange(-1.5, 1.6, .25)))
    show("BRILL 49999, side "+"LR"[s]+", 5,000 a second", q, 1324*5000)
