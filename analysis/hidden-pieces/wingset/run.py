"""run.py A|B|D : tests of CHECKS.txt with the project's own functions. Prints one row per sound."""
import sys,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent; P=H.parents[2]; sys.path.insert(0,str(P/"analysis/hidden-pieces"))
from sounds import read,table
SR=44100; T=table()
real=[r for r in T if r[0] in("one-offs/retio","one-offs/wingset")]+[r for r in T if (r[0].startswith("one-offs/") and 50<=float(r[4])<=400 and r[0] not in("one-offs/retio","one-offs/wingset")) or r[0].startswith(("brine/","brother/"))]
S=[(r[0],P/r[5],min(2,int(r[3])),int(r[2])) for r in real]+[("made/"+f.stem,f,1,SR) for f in sorted((H/"made").glob("*.webm"))]
if __name__=="__main__":
    t=sys.argv[1]; S=S[int(sys.argv[2]) if len(sys.argv)>2 else 0:]  # second argument: first row to do
    if t=="A":
        import constants as c
        for n,f,ch,sr in S:
            x=read(f,0,600,ch,sr)[0].astype(float)
            if x.std()<2e-4: print(n,"silent"); continue
            e=np.flatnonzero(np.abs(x)>1e-4); W,Q=c.side(x[e[0]:e[-1]+1],sr); c.tell(n,0,W[None],Q[None])
    if t=="B":
        from foldp import curves,prof,agree
        for n,f,ch,sr in S:
            x=read(f,0,600,ch,sr)[0].astype(float)
            if x.std()<2e-4: print(n,"silent"); continue
            k=sr/44100; rng=np.random.default_rng(1); N=rng.uniform(1853*.8,1853*1.2,300); N=N[np.abs(N-1853)>3]; o=[]; ok=[]
            for c,v in curves(x,sr).items():
                g=lambda p:agree(prof(v,p*k,16)); a=g(1853); m=max(g(q) for q in N); lo,hi=g(1852.5),g(1853.5); p=a>m and lo<a/2 and hi<a/2; ok.append(p); o.append("%s %.2f/%.2f(%.2f,%.2f)%s"%(c,a,m,lo,hi,"*" if p else ""))
            print("%-26s %s | %s"%(n,"PASS" if any(ok) else "no  ","  ".join(o)),flush=True)
    if t=="D":
        import subprocess; from fractions import Fraction; from scipy.ndimage import uniform_filter1d
        coder=lambda p:any(abs(p/b-float(Fraction(p/b).limit_denominator(16)))<.0004 for b in (576,1024))
        PP=np.round(np.arange(1700,2000.05,.1),1); PP=np.array([p for p in PP if not coder(p)])
        for n,f,ch,sr in S:
            x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar",str(SR),"-ac","1","-t","1200","-f","f32le","-"],capture_output=True).stdout,"f4").astype("f8")
            d=np.abs(np.diff(x,3)); d=np.minimum(d/(uniform_filter1d(d,2001)+1e-7),8); B=4; d=d[:len(d)//B*B].reshape(-1,B).mean(1); u=np.arange(len(d))
            for b in (576,1152,1024): i=u%(b//B); d=d-(np.bincount(i,d)/np.bincount(i))[i]
            t0=u*B; h=len(d)//2; r=[]
            for p in PP:
                m=int(p//24); k=np.minimum(((t0%p)*m/p).astype(int),m-1); g=[np.bincount(k[s],d[s],m)/np.maximum(np.bincount(k[s],minlength=m),1) for s in (slice(0,h),slice(h,None))]; r.append(np.corrcoef(*g)[0,1])
            r=np.array(r); o=np.argsort(-r); i=int(np.flatnonzero(PP==1853.0)[0]); print("%-26s %s best %.1f at %.2f | 1,853.0: %.2f, place %d of %d"%(n,"PASS" if abs(PP[o[0]]-1853)<.15 else "no  ",PP[o[0]],r[o[0]],r[i],int(np.flatnonzero(o==i)[0])+1,len(PP)),flush=True)
    if t=="LIST":
        for n,f,ch,sr in S: print(f)
