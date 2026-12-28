"""python3 -I overlap.py WORK: does one offset hold over the WHOLE stretch two soundtracks would share?
Candidates: every offset found by screen.py with a score of 0.6 or more (25 most frequent per pair), plus the three claimed on Discord.
Each candidate is checked at 44.1 kHz in 0.74 s windows, both channels, allowing +-2048 samples of drift.
share = windows scoring >=0.9 out of all windows where either soundtrack is not silent. Overlaps under 10 s are skipped."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from collections import defaultdict
W=1<<15; D=2048; NF=1<<16
def prof(A,B,off):
    """windows of A at time i, B at i-off. returns per window/channel: A time, score, extra lag, state"""
    a0=max(0,off); b0=a0-off; n=min(len(A)-a0,len(B)-b0); out=[]
    for i in range(0,n-W-2*D,W):
        a=f32(A[a0+i+D:a0+i+D+W]); b=f32(B[b0+i:b0+i+W+2*D])
        a=np.diff(a,axis=0,prepend=a[:1]); b=np.diff(b,axis=0,prepend=b[:1])
        for c in (0,1):
            ea=float((a[:,c]**2).sum()); cs=np.concatenate([[0],np.cumsum(b[:,c].astype(np.float64)**2)]); eb=cs[W:]-cs[:-W]
            sa,sb=ea/W<1e-9,eb[D]/W<1e-9
            if sa and sb: out.append((a0+i+D,c,np.nan,0)); continue
            if sa or sb: out.append((a0+i+D,c,0,0)); continue
            r=np.fft.irfft(np.fft.rfft(b[:,c],NF)*np.conj(np.fft.rfft(a[:,c],NF)),NF)[:2*D+1]/np.sqrt(ea*np.maximum(eb,ea*1e-4))
            j=int(r.argmax()); out.append((a0+i+D,c,r[j],j-D))
    return np.array(out,np.float64).reshape(-1,4),n
if __name__=='__main__':
    w=sys.argv[1]; r=np.concatenate([np.load(f'{w}/s{k}.npz')['rows'] for k in 'AB'])
    cand=defaultdict(list)
    for s,c,a,d,t,tc,j,v in r:
        if t>=12 or d!=1 or v<0.6 or c!=tc: continue
        x,y=DISTINCT.index(int(s)),int(t); o=(a-j)*4
        if x>y: x,y,o=y,x,-o
        if x==y: continue
        cand[x,y].append(o)
    claims={(0,14):886115,(0,4):886713,(6,16):2694774}
    for x in range(12):
        for y in range(x+1,12):
            A,B=DISTINCT[x],DISTINCT[y]; o=np.sort(cand[x,y]); L=[]
            if len(o): L=[int(np.median(q)) for q in sorted(np.split(o,np.where(np.diff(o)>400)[0]+1),key=len)[::-1][:25]]
            L=[(q,'') for q in L]
            if (A,B) in claims: L+=[(claims[A,B],'claim'),(-claims[A,B],'claim-')]
            res=[]
            for q,tag in L:
                if abs(q)>16337920-441000: continue
                p,n=prof(belt(A,w),belt(B,w),q); act=p[~np.isnan(p[:,2])]
                if not len(act): continue
                g=act[act[:,2]>=.9]; res.append((len(g)/len(act),q,n/SR,len(g),len(act),np.median(act[:,2]),(g[:,3].min(),g[:,3].max(),np.median(g[:,3])) if len(g) else 0,tag))
            res.sort(key=lambda z:-z[0]); keep=res[:3]+[z for z in res[3:] if z[-1]]
            for z in keep: print(f'{A}->{B} off {z[1]} ({z[1]/SR:.2f}s) overlap {z[2]:.1f}s share {z[0]:.2f} ({z[3]}/{z[4]}) median {z[5]:.2f} lag(min,max,med) {z[6]} {z[7]}',flush=True)
