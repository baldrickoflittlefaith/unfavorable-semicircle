"""Does the whole series laid end to end show anything that its runs don't?
Run: nice python3 -I analysis/original-series/parts/together.py > analysis/original-series/parts/together.txt
1. Across the breaks: compare the videos just after each break with those just before it, at every distance 12 to 250. If one row width ran
   through the series, the same distance would dip at many breaks. Dips are measured as in widths.py and added over all breaks between runs of 60 or more.
   Baseline: the same sum with the 'before' side of each break swapped for that of another break (200 random swaps).
2. The whole series as one: its clearest distances, and which runs supply them."""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
R,_=load(); X=np.array([r["rgb"] for r in R],float); n=len(X); H=os.path.dirname(os.path.abspath(__file__))
cut=[0]+[b["place"] for b in json.load(open(H+"/breaks.json")) if b["verdict"]=="break"]+[n]; J=[i for a,i,b in zip(cut,cut[1:],cut[2:]) if i-a>=60 and b-i>=60]
LL=np.arange(12,251)
def curve(before,after):   # after[k] against before[-(L-k)]: only pairs that straddle the join
    v=2*np.r_[before,after].var(0).sum()+1e-9; c=np.full(len(LL)+14,np.nan)
    for q,L in enumerate(range(5,258)):
        k=np.arange(max(0,L-len(before)),min(L,len(after)))
        if len(k)>=5: c[q]=np.minimum(((after[k]-before[len(before)-L+k])**2).sum(1),v).mean()/v
    d=np.array([np.nanmedian(np.r_[c[i-7:i],c[i+1:i+8]])-c[i] for i in range(7,len(c)-7)]); d=np.nan_to_num(d); return d/(1.4826*np.median(np.abs(d))+1e-9)
B=[X[max(a,i-257):i] for a,i in zip([max(q for q in cut if q<i) for i in J],J)]; A=[X[i:min(b,i+257)] for i,b in zip(J,[min(q for q in cut if q>i) for i in J])]
import warnings; warnings.simplefilter("ignore")
tab=[[curve(b,a) for b in B] for a in A]; k=len(J); real=sum(np.clip(tab[i][i],-6,6) for i in range(k)); o=np.argsort(-real)[:5]; rng=np.random.default_rng(3); base=[]
while len(base)<200:
    p=rng.permutation(k)
    if (p!=np.arange(k)).all(): base.append(sum(np.clip(tab[i][p[i]],-6,6) for i in range(k)).max())
print(f"1. breaks used {k}, distances tried {len(LL)}. Highest summed dips: {[(int(LL[i]),round(float(real[i]),1)) for i in o]}. With the sides swapped the highest is typically {np.median(base):.1f} (range {min(base):.1f} to {max(base):.1f}); as high or higher in {np.mean(np.array(base)>=real.max()):.0%} of swaps")
def match(L,a,b): v=2*X.var(0).sum(); d=np.minimum(((X[a+L:b]-X[a:b-L])**2).sum(1),v)/v; return d
c=np.array([match(L,0,n).mean() for L in range(5,258)]); d=np.array([np.median(np.r_[c[i-7:i],c[i+1:i+8]])-c[i] for i in range(7,len(c)-7)]); z=d/(1.4826*np.median(np.abs(d-np.median(d)))); o=np.argsort(-z)[:6]
print("2. whole series, clearest distances:",[(int(LL[i]),round(float(z[i]),1)) for i in o])
for i in o[:4]:
    L=int(LL[i]); s=[]
    for a,b in zip(cut,cut[1:]):
        if b-a>L+20: w=[match(l,a,b).mean() for l in list(range(L-7,L))+list(range(L+1,L+8))]; s.append(((np.median(w)-match(L,a,b).mean())*(b-a-L)/(n-L)/d[i],R[a]["season"],a))
    s.sort(reverse=True); print(f"   distance {L}: share of the dip from each run:",", ".join(f"season {q}{'' if q!=7 else 'a' if R[p]['kind']=='01' and p==17500 else 'b'} {100*x:.0f}%" for x,q,p in s[:4]))
