from joint import *
import time,sys,itertools,resource
k=sys.argv[1];N=int(float(sys.argv[2]));d=setup(k);r=np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int)
if k[0]=='c':r[127,84:]=r[126,84:]
lab,sz=regions(r);b1=lab[120,35];b2=lab[120,80];wh=lab[15,60]
bestE=1e99
for a,b,c in itertools.product((-1,1),repeat=3):
    w=1;L=r.copy();L[lab==b1]=-1;L[lab==b2]=1;L[lab==wh]=w
    for g,o in((lab[2,2],a),(lab[1,50],b),(lab[2,120],c)):L[lab==g]=w+o
    t=time.time();S=min((anneal(d,L,p,0,1,.1)[0],p) for p in range(8));R=[]
    for seed in(1,2):
        e,L2,pad,out,rd,rr=anneal(d,L,S[1],N,6,.3,seed);R.append(round(e))
        if e<bestE:bestE=e;np.savez('t2_%s.npz'%k,L=L2,pad=pad,e=e,rd=rd,rr=rr,out=out)
    print('topleft %+d top %+d topright %+d'%(w+a,w+b,w+c),'start %.0f end'%S[0],R,'last: dc %.0f ref %.0f prior %.0f pad %d scan bits %d now top corners %d %d %d %.0fs'%(*out[:3],pad,out[5],L2[2,2],L2[1,50],L2[2,120],time.time()-t),flush=True)
print('peak memory MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
