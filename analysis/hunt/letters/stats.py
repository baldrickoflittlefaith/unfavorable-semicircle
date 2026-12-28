import sys;sys.path.insert(0,sys.argv[1])
from common import *
# periodic (any Vigenere/polyalphabetic up to long periods), and lag difference/sum tests. analytic nulls (chi2 -> z)
seas=[3,4,5,7,8,11,13,14,16,'all']
n=0;out=[]
def seq(s):
  m=(us==s) if s!='all' else np.isin(us,[2,3,4,5,7,8,11,13,14,16]);x=uc[m&~((np.arange(len(us))>=17500)&(np.arange(len(us))<17770))];
  return x
def chi(c):
  N=c.sum();k=len(c);return ((c-N/k)**2/(N/k)).sum()-(k-1),2*(k-1)
for s in seas:
  x=seq(s);N=len(x)
  for q,name in((36,'36'),(37,'37'),(26,'26')):
    ok=(x>=0)&(x<q);f=np.bincount(x[ok],minlength=q)/ok.sum()
    for p in range(1,min(3001,N//40)):
      i=np.where(ok)[0];T=np.bincount(i%p*q+x[i],minlength=p*q).reshape(p,q);E=T.sum(1,keepdims=True)*f[None]
      z=(((T-E)**2/E).sum()-(p-1 if p>1 else 0)*(q-1))/np.sqrt(2*max(1,p-1)*(q-1)) if p>1 else 0
      out.append((z,'period',s,name,p));n+=1
    for l in range(1,min(3001,N//2)):
      a,b=x[l:],x[:-l];g=ok[l:]&ok[:-l]
      for op in(1,-1):
        c=np.bincount((a[g]+op*b[g])%q,minlength=q);t,v=chi(c);out.append((t/np.sqrt(v),'lag%+d'%op,s,name,l));n+=1
      if q==37 and l>300:pass
out.sort(key=lambda o:-o[0]);print('tests',n)
from math import *
def tail(z,k): # Wilson-Hilferty
  x=(k+z*sqrt(2*k))/k; u=(x**(1/3)-(1-2/(9*k)))/sqrt(2/(9*k));return .5*erfc(u/sqrt(2))
for o in out[:14]:
  q=int(o[3]);k=(q-1)*(o[4]-1 if o[1]=='period' else 1);p=tail(o[0],k);print(o,'p',p,'x tries',p*n)
# triple consecutive sums, constant-difference; word-length between 37s
for s in ['all']:
  x=seq(s);pos=np.where(x==36)[0];g=np.diff(pos)-1;print('separator gaps n',len(g),'mean',g.mean(),'exp 36')
  h=np.bincount(np.minimum(g,60),minlength=61);p=1/37;e=len(g)*(1-p)**np.arange(61)*p;e[60]=len(g)*(1-p)**60;print('chi2 df~60',((h-e)**2/e).sum(),'obs 0-12',h[:13],'exp',np.round(e[:13],1))
  for d,nm in((1,'after'),(-1,'before')):
    c=np.bincount(x[np.clip(pos+d,0,len(x)-1)],minlength=37);z=chi(c);print('char',nm,'37th chi2-z',z[0]/z[1]**.5)
  sm=[x[pos[i]+1:pos[i+1]] for i in range(len(pos)-1) if 2<=pos[i+1]-pos[i]-1<=12];print('short segments',' '.join(''.join(AL[c] if c>=0 else '-' for c in w) for w in sm))
