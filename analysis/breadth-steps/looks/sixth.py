import numpy as np,sys
BS=sys.argv[1]+"/bs"; sys.path.insert(0,BS); from seq import *
h=load(BS); a=np.load(BS+"/state.npz"); seen,miss,keep,sz,p=[a[x] for x in("seen","miss","keep","sz","pos3")]; n=354; N=len(seen); co=coef(N+10); m=np.cumsum(keep)-1; g=seen|miss; idx=np.arange(N); cp=(idx%n)//177
f=lambda w:"%.2f(%d)"%(seen[w].sum()/max(1,(seen|miss)[w].sum()),(seen|miss)[w].sum())
for c in(0,1):
    for s in(1,2):
        b=g&(cp==c)&(sz==s); print("copy",c+1,"size",s)
        print("  step Y",[f(b&(idx//n//16==t)) for t in range(16)]); print("  step Z",[f(b&(idx//n%16==t)) for t in range(16)])
        for ax in range(3): e=np.quantile(p[b][:,ax],np.linspace(0,1,9)); print("  coordinate",ax,[f(b&(p[:,ax]>=e[t])&(p[:,ax]<=e[t+1])) for t in range(8)])
        l=[(f(b&(idx%n==t))) for t in range(n) if (b&(idx%n==t)).sum()]; print("  by corner",l[:60])
res=[]
for nm,ix in(("full",idx),("after 2",m)):
    for s in range(400):
        r=rnd(start(s,h),co); 
        for c in(0,1,2):
            b=g if c==2 else g&(cp==c); u,w=r[ix[b&seen]],r[ix[b&miss]]; res.append((abs((u.mean()-w.mean())/np.sqrt(1/12/len(u)+1/12/len(w))),nm,s,c))
res.sort(reverse=True); print(res[:6])
