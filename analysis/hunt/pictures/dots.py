import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
import collections
# dot basics per season
for s in [1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17]:
    m=(se==s)&dot;x=dx[m];y=dy[m];n=m.sum();q=y*50+x
    cx=cont(np.r_[x],np.zeros(n))if 0 else ((np.bincount(x,minlength=50)-n/50)**2/(n/50)).sum();cy=((np.bincount(y,minlength=50)-n/50)**2/(n/50)).sum()
    O=np.bincount(q,minlength=2500);cq=((O-n/2500)**2/(n/2500)).sum()
    z=lambda a:np.corrcoef(a[:-1],a[1:])[0,1]*(len(a)-1)**.5
    print(s,n,'px %.1e py %.1e pcell %.1e'%(chi2sf(cx,49),chi2sf(cy,49),chi2sf(cq,2499)),'lag1 z x %.1f y %.1f xy %.1f'%(z(x*1.),z(y*1.),np.corrcoef(x,y)[0,1]*n**.5),'max cell',O.max(), 'num(range)',num[se==s].min(),num[se==s].max(),
     'corr num-x %.1f num-y %.1f z'%(np.corrcoef(num[m],x)[0,1]*n**.5,np.corrcoef(num[m],y)[0,1]*n**.5))
U=np.where(se<99)[0]
d=collections.defaultdict(list)
for i in U:d[num[i]].append(i)
P=[(a,b) for v in d.values() for k,a in enumerate(v) for b in v[k+1:]]
n=len(U);print('dup titles',sum(len(v)>1 for v in d.values()),'pairs',len(P),'expected pairs if uniform to 1e6',n*(n-1)/2e6)
same=lambda f:sum(f(a,b) for a,b in P)
print('same char',same(lambda a,b:ci[a]==ci[b]>=0),'of',same(lambda a,b:ci[a]>=0 and ci[b]>=0),'same dot',same(lambda a,b:dot[a]and dot[b] and dx[a]==dx[b] and dy[a]==dy[b]),'same season',same(lambda a,b:se[a]==se[b]),'same colour',same(lambda a,b:(rgb[a]==rgb[b]).all()),'adjacent',same(lambda a,b:abs(a-b)<5))
# season 7 no dots: where?
for s in (6,7,16,17):
    I=np.where(se==s)[0];nd=~dot[I];b=len(I)//20;print(s,'nodot by twentieth',[int(nd[k:k+b].sum()) for k in range(0,len(I),b)],'lum of nodot',np.percentile(T['y'][I][nd],[0,50,100]),'dot',np.percentile(T['y'][I][~nd],[0,50,100]))
