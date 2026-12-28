import sys;sys.path.insert(0,sys.argv[1])
from common import *;from words import *
import math
def enc(w):
  v=0
  for c in w:v=v*37+AL.index(c)
  return v
Wd={L:np.array(sorted(enc(w) for w in base if len(w)==L)) for L in range(5,12)}
bm=np.zeros(37**5,bool);p5=set()
for w in base:
  if len(w)>=5:bm[enc(w[:5])]=True
nW={L:len(v) for L,v in Wd.items()};print('dict',nW)
dec=lambda v,L:''.join(AL[v//37**(L-1-i)%37] for i in range(L))
uc[17500:17770]=-1
log=[];tot=collections.Counter();exp=collections.Counter();best=[];lw=collections.Counter()
seasL=[2,3,4,5,7,8,11,13,14,16,18,19,24,25]
def test(name,s,q=36):
  # s: codes with -1/36 as break ; expected under uniform q
  s=np.asarray(s,dtype=np.int64);n=len(s)
  if n<5:return
  good=(s>=0)&(s<36);v=np.zeros(n-4,np.int64);g=np.ones(n-4,bool)
  for i in range(5):v=v*37+np.where(good[i:n-4+i],s[i:n-4+i],0);g&=good[i:n-4+i]
  nw=g.sum();cand=np.where(g&bm[np.where(g,v,0)])[0]
  for L in range(5,12):
    e=nw*nW[L]*36.0**-L;exp[L]+=e
    c=cand[cand+L<=n]
    if len(c)==0:continue
    x=np.zeros(len(c),np.int64);ok=np.ones(len(c),bool)
    for i in range(L):x=x*37+np.maximum(s[c+i],0);ok&=good[c+i]
    h=ok&np.isin(x,Wd[L])
    for ci,xi in zip(c[h],x[h]):
      tot[L]+=1
      if L>=7:best.append((L,dec(int(xi),L),name,int(ci),float(e)))
      lw[dec(int(xi),L)]+=1
  log.append(name)
def join(parts):
  o=[]
  for p in parts:o+=list(p)+[-1]
  return np.array(o)
def orders():
  S=[np.where(us==s)[0] for s in seasL];A=np.concatenate(S);hue=np.arctan2(1.732*(rgb[:,1]-rgb[:,2]),2*rgb[:,0]-rgb[:,1]-rgb[:,2])
  K={'upload':np.arange(len(us)),'title':un,'titlestr':np.argsort(np.argsort([str(x) for x in un])),'titlerev':np.argsort(np.argsort([str(x).zfill(6)[::-1] for x in un])),
   'r':rgb[:,0]*10**6,'g':rgb[:,1]*10**6,'b':rgb[:,2]*10**6,'lum':rgb.sum(1)*10**6,'hue':np.round(hue*1e9),'rgb':rgb[:,0]*65536+rgb[:,1]*256+rgb[:,2],'bgr':rgb[:,2]*65536+rgb[:,1]*256+rgb[:,0],
   'ytid':np.argsort(np.argsort([r['youtube_id'] for r in U])),'num+order':un%1000*10**6+un//1000}
  for k,v in K.items():
    yield k+'/season',join([uc[s[np.lexsort((np.arange(len(s)),v[s]))]] for s in S])
    yield k+'/all',uc[A[np.lexsort((np.arange(len(A)),v[A]))]]
O=list(orders())
def tr(kind,a,b):
  t=np.full(38,-1)
  for i in range(36):
    if kind=='36':t[i]=(a*i+b)%36
    elif kind=='36n': j=(i+10)%36;k=(a*j+b)%36;t[i]=(k-10)%36
    elif kind=='26' and i<26:t[i]=(a*i+b)%26
    elif kind=='26' :t[i]=i
    elif kind=='37': k=(a*i+b)%37;t[i]=k if k<36 else -1
  return t
def ap(t,s):return t[np.where(s<0,37,s)]
A36=[a for a in range(36) if math.gcd(a,36)==1];A26=[a for a in range(26) if math.gcd(a,26)==1]
mode=sys.argv[2]
if mode=='orders':
  for k,s in O:
    for d in(1,-1):
      test(k+('' if d==1 else ' rev'),s[::d]);test(k+' no37'+str(d),s[s<36][::d] if '/all' in k else s[s!=36][::d])
      for a in A36:
        for b in range(36):
          if (a,b)!=(1,0):test('%s aff36 %d,%d d%d'%(k,a,b,d),ap(tr('36',a,b),s)[::d])
      if 'upload' in k or k.startswith('title/'):
        for a in A26:
          for b in range(26):
            if (a,b)!=(1,0):test('%s aff26 %d,%d d%d'%(k,a,b,d),ap(tr('26',a,b),s)[::d])
elif mode=='dec':
  for s in seasL+['all']:
    x=uc[us==s] if s!='all' else uc[np.isin(us,seasL)]
    for w in range(2,min(501,len(x)//5+1)):
      y=join([x[i::w] for i in range(w)])
      for d in(1,-1):test('season %s every %d d%d'%(s,w,d),y[::d])
elif mode=='key':
  KEYS=CUST+['H','IAMNOTH','UNFAVORABLESEMICIRCLE','ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789','0123456789','FREE','BIRD','NOTH','SAGITTARIUS','SEMICIRCLE']
  KEYS=sorted(set(KEYS))
  for s in seasL+['all']:
    x=uc[us==s] if s!='all' else uc[np.isin(us,seasL)]
    for key in KEYS:
      k=np.array([AL.index(c) for c in key]);kk=k[np.arange(len(x))%len(k)]
      for off,nm in((0,'A0'),(10,'0A')):
        g=x>=0;X=(x+off)%36;KK=(kk+off)%36
        for op,y in(('vig',X-KK),('beau',KK-X),('var',X+KK)):
          y=(y-off)%36;y=np.where((x<0)|(x==36),-1,y);test('%s %s %s %s'%(s,key,nm,op),y);test('%s %s %s %s rev'%(s,key,nm,op),y[::-1])
        # autokey plaintext
        if s!='all' and len(x)>50:
          p=np.full(len(x),-1);pr=(k+off)%36
          for i in range(len(x)):
            kv=pr[i] if i<len(pr) else p[i-len(pr)]
            if x[i]<0 or x[i]==36:p[i]=0;continue
            p[i]=(X[i]-kv)%36
          y=np.where((x<0)|(x==36),-1,(p-off)%36);test('%s %s %s autokey'%(s,key,nm),y)
      # keyed substitution alphabet
      ka=''.join(dict.fromkeys(key+AL)); t=np.array([ka.index(c) for c in AL]+[-1,-1]);t2=np.array([AL.index(c) for c in ka]+[-1,-1])
      test('%s %s keyed'%(s,key),ap(t,x));test('%s %s keyed inv'%(s,key),ap(t2,x))
print('readings',len(log))
for L in range(5,12):print(L,'hits',tot[L],'expected',round(exp[L],2))
best.sort(key=lambda b:(-b[0],b[2]))
for b in best[:40]:print(b)
print('custom words hit:',[(w,lw[w]) for w in CUST if len(w)>=5 and lw[w]])
if mode=='orders':
  print('PLAIN ORDER HITS')
  for k,s in O:
    t=''.join(AL[c] if 0<=c<36 else ' ' for c in s);print(k,sorted([w for w in base if len(w)>=5 and w in t]),'| rev',sorted([w for w in base if len(w)>=5 and w in t[::-1]]))
