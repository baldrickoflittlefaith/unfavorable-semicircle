"""Step 4b. Place of the first dip in all sides, and in pieces of known samples played at different rates. python -B stripes.py"""
from lib import *; from scipy.signal import welch; import csv,collections
def dip(f,p,a=380,b=560):
    g=10*np.log10(p); s=np.array([g[(f>x-12)&(f<x+12)].mean() for x in np.arange(a,b,2)]); i=s.argmin(); lo=np.median(g[(f>250)&(f<350)]); return a+2*i,lo-s[i]
X={}
print("side, dip Hz, depth under 250-350 Hz in dB; ridge 850-1,150 Hz")
for k in REP+["RATE"]:
    X[k]=load(k)
    for c in (0,1): f,p=welch(X[k][c].astype(float),SR,nperseg=8192); m=(f>850)&(f<1150); print(k,"LR"[c],"%d Hz %.1f dB  ridge %.0f"%(*dip(f,p+1e-20),f[m][p[m].argmax()]))
M=list(csv.DictReader(open(P/"analysis/snb-overlay/matches.tsv"),delimiter="\t")); G=collections.defaultdict(dict)
for r in M:
    if not r["clock"] or not r["soundtrack"].startswith("BR"): continue
    try: v=float(r["clock"])
    except ValueError: continue
    if v>0: G[(r["soundtrack"],int(round(48*np.log2(44100/v))))][round(float(r["time"])/.15)]=(float(r["time"]),float(r["length"]),v)
print("known samples: soundtrack, values a second, seconds, dip Hz, depth")
for (st,q),d in sorted(G.items(),key=lambda z:(z[0][0],z[0][1])):
    k=int(st[2:-1]); c="LR".index(st[-1]); sec=sum(z[1] for z in d.values())
    if sec<1 or k not in X: continue
    acc=0
    for t,l,v in d.values():
        x=X[k][c][int(t*SR):int((t+l)*SR)].astype(float); acc=acc+abs(np.fft.rfft((x-x.mean())*np.hanning(len(x)),32768))**2
    f=np.fft.rfftfreq(32768,1/SR); print(st,"%.0f %.1f s  %d Hz %.1f dB"%(np.median([z[2] for z in d.values()]),sec,*dip(f,acc)))
