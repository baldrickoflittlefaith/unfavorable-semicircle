import sys;sys.path.insert(0,sys.argv[1])
from common import *
rng=np.random.default_rng(1)
for s in range(1,27):
  m=us==s;print(s,m.sum(),'t0',ut[m][0],'dur',ut[m][-1]-ut[m][0],'syms',len(set(uc[m])),'n37',(uc[m]==36).sum(),'noise',(uc[m]<0).sum(),'sorted-ties?',np.mean(np.diff(un[m])[np.diff(ut[m])==0]>0) if (np.diff(ut[m])==0).any() else None,(np.diff(ut[m])==0).sum())
print('titles raw zero-pad?',sum(r['title'][1:]!=str(int(r['number'])) for r in U))
N=len(un);print('min max',un.min(),un.max())
def z(cnt): 
  e=cnt.sum()/len(cnt);x=((cnt-e)**2/e).sum();return round((x-len(cnt)+1)/np.sqrt(2*(len(cnt)-1)),2)
print('uniform z 1000bins',z(np.bincount(un//1000,minlength=1000)),'mod1000',z(np.bincount(un%1000,minlength=1000)))
print('len',collections.Counter(len(str(x)) for x in un))
d=N-len(set(un));sim=[N-len(np.unique(rng.integers(0,10**6,N))) for _ in range(300)];print('dups',d,'sim',np.mean(sim),np.std(sim))
pairs=collections.defaultdict(list)
for i,x in enumerate(un):pairs[x].append(i)
D=[(v[i],v[j]) for v in pairs.values() for i in range(len(v)) for j in range(i+1,len(v))]
D=np.array(D);g=D[:,1]-D[:,0];print('pairs',len(D),'expected',N*(N-1)/2/1e6)
gs=np.sort(g);print('min gaps',gs[:15],'exp count<100',N*100/1e6,(g<100).sum(),'median/N',np.median(g)/N,'exp',1-1/2**.5)
a,b=uc[D[:,0]],uc[D[:,1]];ok=(a>=0)&(b>=0);print('same char in dup',np.mean(a[ok]==b[ok]),'null',np.mean([np.mean(rng.permutation(a[ok])==b[ok]) for _ in range(200)]))
print('same season',np.mean(us[D[:,0]]==us[D[:,1]]),'exp',sum(((us==s).sum()/N)**2 for s in range(1,27)))
# same gap repeated?
print('gap repeats',collections.Counter(g).most_common(5))
# relations: chi2 between char and functions of title, prev title, time, colour
full=[s for s in range(1,27) if s in(3,4,5,7,8,11,13,14,16)]
m=np.isin(us,full)&(uc>=0);m[17500:17770]=False
idx=np.where(m)[0]
def ds(x):return np.array([sum(map(int,str(v))) for v in x])
F={}
for q in range(2,101):
  F['num%%%d'%q]=un%q;F['time%%%d'%q]=ut%q;F['dnum%%%d'%q]=np.r_[0,np.diff(un)]%q;F['num+t%%%d'%q]=(un+ut)%q;F['order%%%d'%q]=np.arange(N)%q
for b in (10,36,37,50,100):F['num//%d'%b]=un*b//10**6
F['digsum']=ds(un);F['digsum%9']=ds(un)%9
for p in range(6):F['digit%d'%p]=un//10**p%10
F['b36len0']=un//36%36;F['b36_2']=un//1296%36;F['b36_3']=un//46656
rs=rgb.sum(1)
for q in range(2,65):
  for j,k in enumerate('rgb'):F['%s%%%d'%(k,q)]=rgb[:,j]%q
  F['rgb%%%d'%q]=rs%q;F['r*65536+..%%%d'%q]=(rgb[:,0]*65536+rgb[:,1]*256+rgb[:,2])%q
def chi(x,y):
  _,x=np.unique(x,return_inverse=True);_,y=np.unique(y,return_inverse=True)
  T=np.bincount(x*(y.max()+1)+y,minlength=(x.max()+1)*(y.max()+1)).reshape(x.max()+1,-1).astype(float);E=T.sum(1,keepdims=True)*T.sum(0)/T.sum();dof=(T.shape[0]-1)*(T.shape[1]-1)
  return (((T-E)**2/E).sum()-dof)/np.sqrt(2*dof)
for lag in(0,1,-1):
  res=[];nul=[]
  for k,f in F.items():
    ii=idx[(idx+lag>=0)&(idx+lag<N)];x=f[ii+lag];y=uc[ii];res.append((chi(x,y),k));nul.append(chi(x,rng.permutation(y)))
  res.sort(reverse=True);print('char vs f(video at lag %d)'%lag,len(res),'top',[(round(a,2),k) for a,k in res[:5]],'shuffled max',round(max(nul),2))
# partial-leak control: 2% of chars = num%36
y=uc.copy();w=rng.random(N)<.05;y[w]=un[w]%36;print('control 5% leak',chi(un[idx]%36,y[idx]))
# char as add/sub of num
# title vs prev title
for q in(2,3,4,5,7,8,9,10,16,25,32,36,37,64,100):
  print('title%%%d vs prev'%q,round(chi(un[1:]%q,un[:-1]%q),2),'vs time',round(chi(un%q,ut%q),2),end='; ')
print()
print('corr lags',max((abs(np.corrcoef(un[l:],un[:-l])[0,1]),l) for l in range(1,3000)),'exp max ~',4/np.sqrt(N))
for s in(4,5,6,7,10,16,17):
  x=un[us==s];print(s,'corr with order',np.corrcoef(x,np.arange(len(x)))[0,1]*np.sqrt(len(x)),end=' ')
print()
# digit-only / title digits vs char
