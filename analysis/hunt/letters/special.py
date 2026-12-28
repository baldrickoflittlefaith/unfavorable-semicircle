import sys;sys.path.insert(0,sys.argv[1])
from common import *;from words import *
import re;sys.set_int_max_str_digits(0)
from math import *
C=''.join('.' if c<0 else (AL+'_')[c] for c in uc);S=lambda ix:''.join(C[i] for i in ix)
sp=np.array([us[i]!=us[i-1] if i else True for i in range(len(us))])
starts=np.where(sp)[0]
print('first chars of seasons',S(starts),'last',S(np.r_[starts[1:]-1,len(us)-1]))
j=C.find('SPOOK');print('SPOOK at',j,us[j],un[j:j+5],ut[j:j+5],rgb[j-2:j+7].tolist(),C[j-30:j+40])
for w in ('ATLAS','RAZOR'):
  j=C.find(w);print(w,j,us[j],un[j:j+5],np.diff(ut[j:j+5]),rgb[j:j+5].tolist())
let=(uc>=0)
dt=np.r_[10**6,np.diff(ut)]
def show(n,ix):
  ix=np.array(ix);t=S(ix);c=np.bincount(uc[ix][(uc[ix]>=0)&(uc[ix]<36)],minlength=36);N=c.sum();z=(((c-N/36)**2/(N/36)).sum()-35)/sqrt(70) if N else 0
  lw=[w for w in base if len(w)>=4 and w in t];nw=sum(1 for w in base if len(w)==4);print('*',n,len(ix),'chi2 z',round(z,2),t[:220],'| words>=4',sorted(lw)[:12],'exp4 %.2f'%(max(0,len(ix)-3)*nw/36**4))
full=let&np.isin(us,[2,3,4,5,7,8,11,13,14,16,18,19,24,25])&~((np.arange(len(us))>=17500)&(np.arange(len(us))<17770));f=np.where(full)[0]
F=lambda m:np.where(full&m)[0]
sd=rgb.max(1)-rgb.min(1)
for g in(600,1200,1800,3600):show('after pause>%ds'%g,F(dt>g));
show('before pause>1200',[i for i in F(np.r_[dt[1:],0]>1200)])
show('title<1000',f[un[f]<1000][np.argsort(un[f[un[f]<1000]])]);show('title<3000 sorted',f[un[f]<3000][np.argsort(un[f[un[f]<3000]])])
show('title palindrome',F(np.array([str(x)==str(x)[::-1] for x in un])));show('title 6 same-ish(<=2 digits)',F(np.array([len(set(str(x)))<=2 for x in un])))
show('title%1000==0',F(un%1000==0));show('title contains 36',F(np.array(['3636'in str(x) for x in un])))
r=np.round(np.sqrt(un)).astype(int);show('title square',F(r*r==un))
P=np.ones(10**6,bool);P[:2]=0
for i in range(2,1000):
  if P[i]:P[i*i::i]=0
show('prime title',F(P[un]))
show('black',F(rgb.sum(1)==0));show('white',F(rgb.sum(1)==765));show('pure R/G/B',F(((rgb==0).sum(1)==2)&(rgb.max(1)>=250)));show('grey',F((sd==0)&(rgb.sum(1)>0)&(rgb.sum(1)<765)))
cnt=collections.Counter(un);show('repeated titles (title order)',sorted(F(np.array([cnt[x]>1 for x in un])),key=lambda i:(un[i],i)))
D=collections.defaultdict(list)
for i in f:D[un[i]].append(i)
d=[(uc[v[0]],uc[v[1]]) for v in D.values() if len(v)>1];a=np.array(d);print('repeated-title diff mod37',np.bincount((a[:,1]-a[:,0])%37,minlength=37))
show('neighbours after 37th',[i for i in f if i and uc[i-1]==36]);show('neighbours before 37th',[i for i in f if i+1<len(uc) and uc[i+1]==36])
rc=collections.Counter(map(tuple,rgb[f]));show('unique colours seen once, brightest 200',sorted([i for i in f if rc[tuple(rgb[i])]==1],key=lambda i:-rgb[i].sum())[:200])
hr=(ut//3600);show('first of each hour',[i for i in f if hr[i]!=hr[i-1]]);dy=ut//86400;show('first of each day',[i for i in f if dy[i]!=dy[i-1]]);show('last of each day',[i for i in f if i+1<len(ut) and dy[i]!=dy[i+1]])
show('on the minute',F(ut%60==0)[:300]);show('on the hour',F(ut%3600<3))
# short custom names in plain upload order
t=C;print('names in plain order',[(w,len(re.findall('(?='+w+')',t)),round(len(f)*36.**-len(w),3)) for w in set(CUST+['HELP','EXIT','DOOR','LOOK','FIND','KEY','YES','UFSC','LOCK','LOVE','OPEN','STOP','CODE','GOLD','H8','EVE','404','911','666','420','HAL9000','IAM','NOT','WHO','WHY']) if w in t and len(w)>=4 or w in('H8',) ])
# longest chains of words>=3
W3={w for w in base if 3<=len(w)<=10};
def chains(t):
  n=len(t);best=[0]*(n+1);prev=[None]*(n+1)
  for i in range(n):
    for L in range(3,11):
      if i+L<=n and t[i:i+L] in W3 and best[i]+L>best[i+L]:best[i+L]=best[i]+L;prev[i+L]=L
  o=[]
  for e in range(n+1):
    if best[e]>=9:
      ws=[];p=e
      while p and prev[p]:ws.append(t[p-prev[p]:p]);p-=prev[p]
      o.append((best[e],' '.join(ws[::-1]),e))
  return sorted(o,reverse=True)
t=''.join(c if full[i] else '.' for i,c in enumerate(C));nw={L:sum(len(w)==L for w in W3) for L in range(3,11)}
# expected count of positions with word chain total length m
g=[1.0]+[0]*20
for m in range(1,21):g[m]=sum(g[m-L]*nw[L]*36.**-L for L in range(3,11) if m>=L)
for nm,x in(('fwd',t),('rev',t[::-1])):
  c=chains(x);print('chains',nm,c[:10],'counts',collections.Counter(k[0] for k in c),'exp',{m:round(len(f)*g[m],3) for m in range(9,16)})
# video IDs
ids=[r['youtube_id'].upper() for r in R]
grams=collections.defaultdict(list)
for i in range(len(t)-5):grams[t[i:i+6]].append(i)
h=0;b=[]
nwin=0
for d in set(ids):
  for k in range(6):
    s=d[k:k+6]
    if '-' in s or '_' in s:continue
    nwin+=1
    for p in grams.get(s,()):
      h+=1;L=6
      while k+L<11 and p+L<len(t) and t[p+L]==d[k+L]:L+=1
      b.append((L,d,k,p))
b.sort(reverse=True);print('6-char overlaps with the channels own video IDs',h,'windows',nwin,'exp~',round(nwin*len(f)/36**6,1),'(letters twice as likely than digits in case-folded IDs)',b[:4])
# season 17 digits
x=uc[us==17]-26;s=''.join(map(str,x));print('17 digits freq',np.bincount(x))
T=set(str(v) for v in un if v>=100000);hh=sum(s[i:i+6] in T for i in range(len(s)-5));print('title numbers inside digit stream',hh,'exp',len(s)*len(T)/1e6)
for w in(1,2,3):
  for off in range(w):
    y=x[off:];m=len(y)//w;v=y[:m*w].reshape(m,w)@(10**np.arange(w)[::-1]);c=np.bincount(v,minlength=10**w);e=m/10**w;print('digits',w,off,'z',round((((c-e)**2/e).sum()-10**w+1)/sqrt(2*(10**w-1)),2),end=' ')
    if w==2:
      for lo,hi,nm in((1,26,'A1Z26'),(65,90,'ASCII')):
        q=((v>=lo)&(v<=hi)).astype(int);run=max((len(a) for a in ''.join(map(str,q)).split('0')));print(nm,'longest run',run,'exp~',round(log(m*(1-(hi-lo+1)/100))/log(100/(hi-lo+1)),1),end=' ')
print()
def pi(n):
  k=10**(n+10);
  def at(z):
    a=t=k//z;i=3;sg=-1
    while t:t//=z*z;a+=sg*(t//i);i+=2;sg=-sg
    return a
  return str(4*(4*at(5)-at(239)))[:n]
pp=pi(20000);A=set(pp[i:i+8] for i in range(len(pp)-7));print('8-digit overlaps with pi 20000',sum(s[i:i+8] in A for i in range(len(s)-7)),'exp',len(s)*2e4/1e8)
for l in range(5,1,-1):
  pass
print('famous digits',[(w,s.count(w),round(len(s)*10.**-len(w),2)) for w in('3301','31415','314159','27182','16180','1337','31337','2015','1922','604946','8675309','42','666','11235813')])
