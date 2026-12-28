"""python3 -B links.py REAL.npz ROWS.npz > links.txt : steps 3, 4 and 5. ROWS.npz holds number and character of each video, in the same order.
Every chance comes from 1,000 shuffles, read as a bell curve so that small ones can be told apart (z = distance from the shuffles' mean in their own spread)."""
import sys,numpy as np; from scipy import stats,sparse; from dots import *
g=np.random.default_rng(3); SH=1000
Y,U,V=load(sys.argv[1]); v,q,d,b=find(Y); N=len(Y); R=np.load(sys.argv[2]); num=R['num']; ch=np.unique(R['char'],return_inverse=True)[1]
bu,bv=(np.median(x.reshape(N,-1),1) for x in (U,V)); y=d+b[v]
s=(b[v]<=90)&(y>=110); sv,sq,sy=v[s],q[s],y[s]; r,c=sq//50,sq%50; n=np.bincount(sv,minlength=N); ok=np.flatnonzero(n>0); print('dots found',len(v),'strong dots',len(sv),'in',len(ok),'videos')
mean=lambda x:np.bincount(sv,x,N)[ok]/n[ok]
W=dict(row=mean(r),column=mean(c),shade=mean(sy)); K=num[ok]; B=strata(b,num,ok); tests=[]
def shuf():
    p=np.arange(len(ok)); 
    for k in range(40): i=np.flatnonzero(B==k); p[i]=i[g.permutation(len(i))]
    return p
P=[shuf() for _ in range(SH)]
def note(name,x,null,two=True,family='3'):
    null=np.asarray(null,float); z=(x-null.mean())/null.std(); p=2*stats.norm.sf(abs(z)) if two else stats.norm.sf(z); tests.append((family,name,p)); print(f"{name:52s} {x:12.5g}  luck {null.mean():.5g} +- {null.std():.3g}  z {z:+.2f}  chance {p:.3g}")
rk=lambda a:(lambda t:(t-t.mean())/t.std()/len(t)**.5)(stats.rankdata(a))
def corr(name,w,x,perms=P,fam='3'): w,x=rk(w),rk(x); note(name,w@x,[w[p]@x for p in perms],family=fam)
def groups(name,w,l):
    l=np.unique(l,return_inverse=True)[1]; k=np.bincount(l); w=(w-w.mean())/w.std(); f=lambda w:(np.bincount(l,w)**2/k).sum(); note(name,f(w),[f(w[p]) for p in P],False)
print('\n3a NUMBER')
for m,w in W.items():
    corr(f'{m} with number',w,K)
    for t in (10,100,1000): groups(f'{m} by number mod {t}',w,K%t)
print('\n3b CHARACTER')
for m,w in W.items(): groups(f'{m} by character',w,ch[ok])
sqr=sparse.csr_matrix((np.ones(len(sv)),(np.searchsorted(ok,sv),r//5*10+c//5)),(len(ok),100)).toarray(); C=np.eye(ch.max()+1)[ch[ok]]
def tab(a): t=C.T@a; e=t.sum(1,keepdims=True)*t.sum(0)/t.sum(); return ((t-e)**2/e).sum()
note('character by square of 5 x 5',tab(sqr),[tab(sqr[p]) for p in P],False)
print('\n3c BACKGROUND')
free=[within(num[ok]>21001,g) for _ in range(SH)]
for m,w in W.items():
    for l,x in (('brightness',b),('U',bu),('V',bv)): corr(f'{m} with background {l}',w,x[ok],free)
print('\n3d PLACE IN THE PICTURE')
for m,w in W.items(): groups(f'{m} by picture row',w,K//1000); corr(f'{m} with picture column',w,K%1000)
print('\n3e INSIDE A VIDEO'); 
i0,i1=np.triu_indices(20,1); st=np.r_[0,np.cumsum(n)]; pa,pb=[],[]
for k in range(N):
    m=n[k]
    if m>1: a,e=np.triu_indices(m,1); pa.append(a+st[k]); pb.append(e+st[k])
pa,pb=np.concatenate(pa),np.concatenate(pb)
def dots(r,c,y):
    dr,dc=abs(r[pa]-r[pb]),abs(c[pa]-c[pb]); far=np.maximum(dr,dc)>2; return [np.var(np.bincount(sv,x,N)[ok]/n[ok]) for x in (r,c,y)]+[(far&(dr==0)).sum(),(far&(dc==0)).sum(),(far&(dr<5)&(dc<5)).sum()]
def deal():   # dots dealt out at random between videos of nearly the same background; a video never gets the same place twice in the real data, luck gives that to 1 pair in 2,500
    p=np.arange(len(sv)); D=B[np.searchsorted(ok,sv)]
    for k in range(20): i=np.flatnonzero(D==k); p[i]=i[g.permutation(len(i))]
    return p
X=dots(r,c,sy); L=np.array([dots(r[p],c[p],sy[p]) for p in (deal() for _ in range(SH))])
for k,m in enumerate(('spread of video means, row','spread of video means, column','spread of video means, shade','pairs in the same row','pairs in the same column','pairs within 4 places')): note(m,X[k],L[:,k])
for m,x in (('row',r),('column',c)):
    a,e=rk(sy),rk(x); note(f'shade of a dot with its own {m}',a@e,[a[within(num[sv]>21001,g)]@e for _ in range(SH)])
print('\n3f OTHER VIDEOS')
at=np.full(num.max()+1001,-1); at[K]=np.arange(len(ok))
for gap in (1,2,1000):
    i=np.flatnonzero(at[K+gap]>=0); j=at[K[i]+gap]
    for m,w in W.items(): w=(w-w.mean())/w.std(); note(f'{m} with that of the video {gap} later',(w[i]*w[j]).mean(),[(w[p][i]*w[p][j]).mean() for p in P])
hot=sparse.csr_matrix((np.ones(len(sv),np.float32),(np.searchsorted(ok,sv),sq)),(len(ok),2500))
def other(a,i,j):   # the same videos paired at random, never a video with itself
    j=j[g.permutation(len(j))]; k=i!=j; return a[np.flatnonzero(k)].multiply(hot[j[k]]).sum()*len(k)/k.sum()
for gap in [*range(1,21),1000]:
    i=np.flatnonzero(at[K+gap]>=0); j=at[K[i]+gap]; a=hot[i]; note(f'places shared with the video {gap} later',a.multiply(hot[j]).sum(),[other(a,i,j) for _ in range(200)])
T3=[t for t in tests if t[0]=='3']; print(f'\n{len(T3)} tests; mark {.05/len(T3):.2g}; smallest chance {min(t[2] for t in T3):.3g} ({min(T3,key=lambda t:t[2])[1]}); under 0.05: {sum(t[2]<.05 for t in T3)}, luck {len(T3)*.05:.1f}')
print('\n4 ANOTHER PICTURE')
def share(y,l): 
    k=np.bincount(l); m=np.bincount(l,y)/np.maximum(k,1); return (k*(m-y.mean())**2).sum()/((y-y.mean())**2).sum()
def place(name,y): note(name,share(y,sq),[share(y[g.permutation(len(y))],sq) for _ in range(SH)],False,'4')
place('4a share of shade explained by place',sy)
e=(r%16)*16+c%16+256*((r==49)|(r==0))+512*((c==49)|(c==0)); flat=lambda y:y-(np.bincount(e,y)/np.maximum(np.bincount(e),1))[e]
def close(y):
    o=np.lexsort((num[sv],sq)); a,bb=o[:-1],o[1:]; t=0;k=0
    for gap in range(1,9):
        a,bb=o[:-gap],o[gap:]; w=(sq[a]==sq[bb])&(num[sv[bb]]-num[sv[a]]<=1000); t+=(y[a][w]*y[bb][w]).sum(); k+=w.sum()
    return t/k/y.var(),k
x,k=close(sy-sy.mean()); note(f'4b agreement at the same place within 1,000 ({k} pairs)',x,[close((sy-sy.mean())[within(num[sv]>21001,g)])[0] for _ in range(SH)],False,'4')
pic=np.full((30,1000),np.nan); pic[num//1000,num%1000]=b; fl=np.pad(pic,1,constant_values=np.nan); eight=np.stack([fl[1+i:31+i,1+j:1001+j] for i in(-1,0,1) for j in(-1,0,1) if i or j]); m8=np.nanmean(eight,0)[K//1000,K%1000]
w=W['shade']; bb=b[ok]; fit=lambda a:a-np.polyval(np.polyfit(bb,a,3),bb); corr('4c shade with the 8 pixels round this one',fit(w),fit(m8),fam='4')
for name,dr,dc in (('centred on this one',25,25),('starting at this one',0,0)):
    R0,C0=num[sv]//1000+r-dr,num[sv]%1000+c-dc; ins=(R0>=0)&(R0<30)&(C0>=0)&(C0<1000); t=np.where(ins,pic[np.clip(R0,0,29),np.clip(C0,0,999)],np.nan); h=np.isfinite(t)&((r!=dr)|(c!=dc)); a,x=rk(sy[h]),rk(t[h]); note(f'4c shade with the picture {name} ({h.sum()} dots)',a@x,[a[within(num[sv[h]]>21001,g)]@x for _ in range(SH)],family='4')
note('4a again, block position and edges taken out',share(flat(sy),sq),[share(flat(sy[within(num[sv]>21001,g)]),sq) for _ in range(SH)],False,'4')
print('\n5 THE SAME PATTERN TWICE (all dots found)')
u=np.unique(v*2500+q); vv,qq=u//2500,u%2500
def twice(qq):
    H=sparse.csr_matrix((np.ones(len(qq),np.int8),(vv,qq)),(N,2500)); H.data[:]=1; h=np.zeros(20,int); top=[]
    for i in range(0,N,2000):
        G=(H[i:i+2000]@H.T).tocoo(); k=G.col>G.row+i; h+=np.bincount(G.data[k],minlength=20)[:20]; w=k&(G.data>=5); top+=list(zip(G.data[w],G.row[w]+i,G.col[w]))
    return h,top
def fair(qq):   # shuffle places between videos, no place twice in one
    x=qq[g.permutation(len(qq))]
    while True:
        o=np.lexsort((x,vv)); dup=o[1:][(vv[o][1:]==vv[o][:-1])&(x[o][1:]==x[o][:-1])]
        if not len(dup): return x
        j=g.integers(0,len(x),len(dup))
        for a,e in zip(dup,j): x[a],x[e]=x[e],x[a]
h,top=twice(qq); S=np.array([twice(fair(qq))[0] for _ in range(20)])
for k in range(2,9): print(f'  {k} places shared: {h[k]} pairs; 20 shuffles: {S[:,k].min()} to {S[:,k].max()}, mean {S[:,k].mean():.1f}')
for k,i,j in sorted(top,reverse=True)[:6]: print('   ',k,'shared by BRILL',num[i],'and',num[j])
hq=np.bincount(sq,minlength=2500); e=len(sq)/2500; x=((hq-e)**2/e).sum(); print(f'\nEVENNESS (added): strong dots per place {hq.min()} to {hq.max()}, mean {e:.1f}; unevenness {x/2499:.3f} (1 is even), chance {stats.chi2.sf(x,2499):.3g}')
for m,l in (('rows',r),('columns',c)): h=np.bincount(l,minlength=50); print(f'  {m}: unevenness {((h-h.mean())**2/h.mean()).sum()/49:.2f}, first {h[0]}, last {h[-1]}, mean of the rest {h[1:-1].mean():.0f}')
