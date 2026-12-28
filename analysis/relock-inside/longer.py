"""The step of the wave across single silent periods and breaks.  python -B longer.py WORK RELOCK.webm   (after rule.py)"""
from jump import *
W,f=sys.argv[1:3]; R=load(f); kept=np.load(W+"/kept.npy"); B=np.load(W+"/B.npy"); u=np.load(W+"/u.npy"); dead=np.ones(100650,bool); dead[kept]=False; rng=np.random.default_rng(1)
b,l,r=B[:,1],B[:,2],B[:,3]; m=(l>=3)&(r>=3)&(b+r+1<100640); b,l,r=b[m],l[m],r[m]; one=u[(kept[u]-kept[u-1]==2)]
sets=(("single silent periods",kept[one]-2,kept[one]),("breaks, silence before the burst",b-l-1,b),("breaks, silence after the burst",b,b+r+1),("breaks, burst left out",b-l-1,b+r+1))
for c in (0,1):
    x=R[:,c]; k=kept[5:-5]
    for nm,p,q in sets:
        d=np.abs(x[st(q)+6]-x[en(p)-6]); ks=np.unique(np.r_[p,q]); 
        a=np.abs(x[(st(ks)[:,None]+np.arange(20,440,60))+13]-x[st(ks)[:,None]+np.arange(20,440,60)]); z=np.abs(x[st(np.roll(q,7))+6]-x[en(p)-6]); e=np.std([np.median(rng.choice(d,len(d))) for _ in range(1000)])
        print("side %d %-34s n %5d  step %.3f +- %.3f  inserted %.3f  no link %.3f"%(c,nm,len(d),np.median(d),e,np.median(a),np.median(z)))
