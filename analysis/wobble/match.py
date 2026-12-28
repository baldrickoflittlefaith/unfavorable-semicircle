"""Step 1 A, C, D of CHECKS.txt: is a clip's sound in LOCK's right channel, block for block?
  W=an empty folder; ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le $W/LOCK.f32
  nice PY -I -B analysis/wobble/match.py $W/LOCK.f32 all > analysis/wobble/match.txt          (all sounds; "forty" for the two sounds of the forty)
Run from the project folder. Only reads. PY: any Python 3 with numpy, scipy and soundfile."""
import sys, glob, pickle, subprocess, numpy as np, scipy.fft as sfft
sys.path.insert(0,"analysis/lock-right"); from screen import pattern
B=11815.4; P=B/160; R=48000; S=50; L=S*160; OFFS=4
def right(path):
    x=np.fromfile(path,"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); I=np.arange(len(c)); out=[]
    for o in range(OFFS): v=np.diff(np.interp(np.arange(o*P/OFFS,len(x),P),I,c))/P; v[1:]-=.9535*v[:-1]; v[0]=0; out.append(v)
    n=min(map(len,out)); return [v[:n] for v in out]
def sounds(which):
    N=pickle.load(open("analysis/season15/inputs/noise.pkl","rb")); D={}
    for m,o in N.items():
        if which=="all" or m[:8] in ("f47ccf3f","5e1085c4"): D[m[:8]]=(o["a"][:,0].astype(float),o["label"],o["count"])
    if which=="all":
        p=glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
        D["4d5ae083"]=(np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float),"clip 318834",26)
    return D
def grid(x):                                                                            # the block edge at which neighbouring blocks are most often the same
    best=(-1,0)
    for o in range(160):
        f=x[o:o+(len(x)-o)//160*160].reshape(-1,160); k=(np.sqrt(((f[1:]-f[:-1])**2).mean(1))<.05).mean()
        if k>best[0]: best=(k,o)
    return best[1]
def changed(f):
    u=np.diff(f,axis=1); e=np.sqrt((u*u).sum(1)); q=e<.02; c=np.zeros(len(f),bool); l=(u[1:]*u[:-1]).sum(1)/(e[1:]*e[:-1]+1e-12); c[1:]=np.where(q[1:]&q[:-1],False,np.where(q[1:]!=q[:-1],True,l<.7)); return c
class Finder:
    def __init__(s,path):
        s.v=right(path); s.n=n=len(s.v[0]); s.m=sfft.next_fast_len(n+L,real=True); s.f=[sfft.rfft(v.astype("f4"),s.m) for v in s.v]; s.e=[]
        for v in s.v: k=np.concatenate([[0],np.cumsum(v*v)]); s.e.append(np.sqrt(np.maximum(k[L:]-k[:-L],L*1e-6)))
    def find(s,q):
        """best likeness (signed) and place in old samples"""
        q=q-q.mean(); w=np.conj(sfft.rfft((q/np.sqrt((q*q).sum())).astype("f4"),s.m)); b=(0,0)
        for o in range(OFFS):
            r=sfft.irfft(s.f[o]*w,s.m)[:s.n-L+1]/s.e[o]; i=int(abs(r).argmax())
            if abs(r[i])>abs(b[0]): b=(float(r[i]),i+o/OFFS)
        return b
def slices(F,f,back,step=1):
    """f: blocks of the clip, in clip order. Rows: first block, likeness, place, start of the whole clip in LOCK by this slice"""
    c=changed(f); x=f.ravel(); n=len(f); rows=[]; skip=0
    for a in range(0,n-S+1,S*step):
        q=x[a*160:(a+S)*160]
        if c[a+1:a+S].sum()<2 or q.std()<1e-3: skip+=1; continue
        q=np.diff(q[::-1] if back else q,prepend=(q[-1] if back else q[0])); l,t=F.find(q); rows.append((a,l,t,t+(a+S if back else -a)*160))
    return rows,skip
def judge(F,rows,back):
    u=np.array([r[3] for r in rows]); w=np.array([abs(r[1]) for r in rows]); line=max(u,key=lambda c:w[abs(u-c)<80].sum()); line=float(np.median(u[abs(u-line)<80]))
    at=lambda a: line-(a+S)*160 if back else line+a*160
    ins=[r for r in rows if -80<=at(r[0])<=F.n-L+80]; ok=[abs(r[3]-line)<80 for r in ins]; best=run=0; prev=None
    for r,k in zip(ins,ok): run=(run+1 if k and abs(r[1])>=.5 else 0); best=max(best,run)
    m=float(np.median([abs(r[1]) for r in ins])) if ins else 0; h=sum(ok)
    return line,len(ins),h,best,m,("MATCH" if h>=10 and h>=.8*len(ins) and m>=.5 else "PARTIAL" if best>=5 else "no match")
def phi(r,g):
    """best agreement of two yes/no lists at any overlap of at least a third of the shorter"""
    n,m=len(r),len(g); z=sfft.next_fast_len(n+m); C=lambda a,b: np.rint(sfft.irfft(sfft.rfft(a,z)*np.conj(sfft.rfft(b,z)),z)); o=np.ones
    N=C(o(n),o(m)); a=C(r,o(m)); b=C(o(n),g); ab=C(r,g); d=np.sqrt(np.maximum((N*a-a*a)*(N*b-b*b),1)); p=np.where((N>min(n,m)/3)&(b>8)&(a>8),(N*ab-a*b)/d,0); k=int(p.argmax()); return float(p[k]),(k if k<n else k-z),int(N[k])
if __name__=="__main__":
    F=Finder(sys.argv[1]); r=pattern(sys.argv[1]); r[:140]=0; g=np.random.default_rng(0); print("LOCK's right channel:",F.n,"old samples,",F.n//160,"blocks; changes from block 140 on:",int(r.sum()),flush=True)
    for k,(x,lab,cnt) in sorted(sounds(sys.argv[2]).items(),key=lambda t:-t[1][2]):
        forty=k in ("f47ccf3f","5e1085c4"); o=grid(x); on=np.flatnonzero(abs(x)>.01)
        if not len(on): print(k,lab,"silent"); continue
        a=o+(on[0]-o)//160*160 if on[0]>=o else o; f=x[a:a+(on[-1]+1-a)//160*160].reshape(-1,160); c=changed(f).astype(float)
        jobs=[("",f)]+([("blocks shuffled",f[g.permutation(len(f))])] if forty else [])
        for tag,h in jobs:
            for back in (0,1):
                rows,skip=slices(F,h,back)
                if not rows: print(f"{k} {lab:24s} x{cnt} {tag} no slice to look for ({skip} left out)",flush=True); break
                j=judge(F,rows,back); cc=changed(h).astype(float); q=phi(r,cc[::-1] if back else cc)
                print(f"{k} {lab:24s} x{cnt} {tag:15s} {'backwards' if back else 'forwards ':9s} edge {o:3d}, blocks {len(h)}, changes {int(cc.sum())}; slices {len(rows)} (left out {skip}); best likeness {max(abs(z[1]) for z in rows):.3f}; line puts {j[1]} inside, on it {j[2]}, longest row {j[3]}, median {j[4]:.3f}: {j[5]}; clip starts at {j[0]*P/R:.2f} s; changes phi {q[0]:.3f}",flush=True)
