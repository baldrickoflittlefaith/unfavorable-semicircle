"""MATCH test for A2: every soundtrack in which 3 or more pieces of a recording share a line. Eight pieces lasting 30 s in the other video, evenly over the recording, searched over the whole soundtrack at speeds within 3% of the lead; how many fall on one line (0.5 s)?
python leads.py LIST speed.tsv > leads.txt     The backwards lines go through the same test: that is the luck."""
from lib import *; import runpy,io,contextlib
sys.argv=["speed_summary.py",sys.argv[1],sys.argv[2]]; b=io.StringIO()
with contextlib.redirect_stdout(b): G=runpy.run_path("speed_summary.py")
NM,U,lines=G["NM"],G["U"],G["lines"]; seen=set(); out=[]
for d in "fb":
    for n,g,tot,m in lines([r for r in U if r[4]==d]):
        if n<3 or (g[0],g[3],d) in seen: continue
        seen.add((g[0],g[3],d)); k,c,rg,nm,_=g; low=rg=="low"; q0=np.median([u[2] for u in m]); x=recording(nm); rate=2000 if low else 8000; z=np.load(W+"f/%s.npz"%k); F=feat(z["low" if low else "mid"]["LR".index(c)]); best=0; dur=len(x)/8820; w=min(30*q0,dur/3); P={}
        for q in q0*(1+np.arange(-.03,.0301,.005)):
            y=resample(x,next_fast_len(int(len(x)/8820/q*rate))).astype(np.float32)
            Y=feat(power(y,rate,low)); H=int(w/q*4); T=np.linspace(0,len(Y)-H-1,8).astype(int); N_=next_fast_len(len(F)+H,True); FF=rfft(F,N_,axis=0); c2=np.cumsum(np.r_[0.,(F*F).sum(1)]); e=c2[H:]-c2[:-H]; e=np.maximum(e,.3*H*NB*.5)**.5
            for j,t in enumerate(T):
                p=Y[t:t+H]; p=(p[::-1] if d=="b" else p)/np.sqrt((p*p).sum()+1e-9); s=irfft((FF*rfft(p,N_,axis=0).conj()).sum(1),N_)[:len(e)]/e; i=int(s.argmax()); 
                if s[i]>P.get(j,(0,))[0]: P[j]=(float(s[i]),i/4,t/4*q,q)
        v=list(P.values()); s=1 if d=="f" else -1; cnt=max(sum(abs((b_[1]-a[1])-s*(b_[2]-a[2])/q0)<.5+.012*abs(b_[2]-a[2])/q0 for b_ in v) for a in v); out.append((cnt,d,n,tot,NM[k],c,rg,nm,q0,np.median([u[0] for u in v])))
print("lines tried: forwards %d, backwards %d. A match needs 5 of 8"%(sum(o[1]=="f" for o in out),sum(o[1]=="b" for o in out)))
for o in sorted(out,key=lambda o:(-o[0],-o[2]))[:16]: print("%d of 8 on one line, middle score %.2f | %s, was %d of %d | %s %s %s %s x%.3f"%(o[0],o[9],{"f":"forwards","b":"backwards"}[o[1]],o[2],o[3],*o[4:8],o[8]))
