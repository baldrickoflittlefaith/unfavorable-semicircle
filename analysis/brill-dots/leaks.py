"""python3 -B leaks.py REAL.npz ROWS.npz : do the group results of step 7 that passed come from smudges? Added after groups.py. A 'leak' is a dot with a stronger one touching it."""
import sys,numpy as np; from scipy import stats; from dots import *
Y,U,V=load(sys.argv[1]); num=np.load(sys.argv[2])['num']; N=len(Y); v,q,d,b=find(Y); y=d+b[v]; g=np.random.default_rng(8)
D=np.zeros((N,52,52),np.float32); D[v,q//50+1,q%50+1]=abs(d); r,c=q//50+1,q%50+1; nb=np.max([D[v,r+i,c+j] for i in(-1,0,1) for j in(-1,0,1) if i or j],0); leak=nb>abs(d)
ed=lambda q:np.isin(q//50,(0,49))|np.isin(q%50,(0,49))|np.isin(q//50,(1,48))|np.isin(q%50,(1,48))
print('leaks',leak.sum(),'of',len(v),'dots; near the edge %.0f%%, other dots %.0f%%'%(100*ed(q[leak]).mean(),100*ed(q[~leak]).mean()),'; up to BRILL 21001:',(leak&(num[v]<=21001)).sum(),'after:',(leak&(num[v]>21001)).sum())
for t,k in (('all dots',np.ones(len(v),bool)),('without leaks',~leak),('without leaks, after BRILL 21001',~leak&(num[v]>21001))):
    k=k&(b[v]<=90); vv,qq,yy,dd=v[k],q[k],y[k],d[k]; o=np.lexsort((yy,vv)); first=o[np.r_[True,vv[o][1:]!=vv[o][:-1]]]; ok=np.unique(vv); B=strata(b,num,ok); n=np.bincount(vv,minlength=N)[ok]; st=np.r_[0,np.cumsum(n)[:-1]]; o=np.argsort(vv,kind='stable'); Bd=B[np.searchsorted(ok,vv[o])]
    def mix():
        p=np.arange(len(Bd))
        for s in range(40): i=np.flatnonzero(Bd==s); p[i]=i[g.permutation(len(i))]
        return p
    e=lambda l:(lambda h:((h-h.mean())**2/h.mean()).sum()/49)(np.bincount(l,minlength=50)); P=[mix() for _ in range(300)]; y1=yy[o]; m1=(dd<0)[o].astype(float)
    print(t,'\n   darkest dot: unevenness of rows %.2f, columns %.2f (even 1 +- 0.2)'%(e(qq[first]//50),e(qq[first]%50)),end='')
    for name,f in (('spread of the darkest shade',lambda p:np.minimum.reduceat(y1[p],st).var()),('spread of the count of dots darker than the background',lambda p:np.add.reduceat(m1[p],st).var())):
        x=f(np.arange(len(y1))); L=[f(p) for p in P]; print('\n   %s %.4g, dealt %.4g +- %.2g, z %+.1f'%(name,x,np.mean(L),np.std(L),(x-np.mean(L))/np.std(L)),end='')
    w=dd<0; print('\n   darker than background: unevenness of rows %.2f, columns %.2f'%(e(qq[w]//50),e(qq[w]%50)))
mu,mv=(np.median(x.reshape(N,-1),1) for x in (U,V)); cu=U[v,q//100,q%50//2]-mu[v]; cv=V[v,q//100,q%50//2]-mv[v]; k=(b[v]<=90)&(y>=110)&(num[v]>21001)&(cu<0)&(cv<0)&(np.hypot(cu,cv)>=4); w=k&(abs(mu[v]-128)<2)&(abs(mv[v]-128)<2)
for t,k in (('all backgrounds',k),('grey backgrounds only',w),('coloured ones',k&~w)): print('green dots, shade against background brightness,',t,k.sum(),'rank correlation %+.3f chance %.2g'%stats.spearmanr(y[k],b[v][k]))
