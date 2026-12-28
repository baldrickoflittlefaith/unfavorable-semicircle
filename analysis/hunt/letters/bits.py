import sys;sys.path.insert(0,sys.argv[1])
from common import *
from math import *
S={6:uc[us==6]-26,9:uc[us==9]-26,10:uc[us==10]-26,7:uc[us==7][:270]-26}
S['6+9+10']=np.concatenate([S[6],S[9],S[10]]);S['6t']=S[6][np.argsort(un[us==6])];S['9t']=S[9][np.argsort(un[us==9])];S['10t']=S[10][np.argsort(un[us==10])]
BAUD=" E\nA SIU\rDRJNFCKTZLWHYPQOBG?MXV?";BAUD="?E\nA SIU\rDRJNFCKTZLWHYPQOBG#MXV#"
n=0;top=[]
def zc(c,N,k):return (((c-N/k)**2/(N/k)).sum()-(k-1))/sqrt(2*(k-1))
for k,x in S.items():
  x=np.asarray(x);N=len(x);r=1+(np.diff(x)!=0).sum();o=x.sum()
  print(k,'N',N,'ones',o,'z',round((o-N/2)/sqrt(N/4),2),'runs',r,'z',round((r-(N+1)/2)/sqrt((N-1)/4),2))
  L=np.diff(np.r_[0,np.where(np.diff(x))[0]+1,N]);h=np.bincount(L);print('  runlens',h[1:],'exp',np.round([(N)/2**(i+1) for i in range(1,len(h))],1))
  dif=x[1:]^x[:-1];cum=np.cumsum(x)%2
  for nm,y in(('raw',x),('nrzi',dif),('integ',cum),('rev',x[::-1])):
    for w in range(3,17):
      for off in range(w):
        z=y[off:];m=len(z)//w;v=z[:m*w].reshape(m,w)@(1<<np.arange(w)[::-1])
        if m>8*2**w:top.append((zc(np.bincount(v,minlength=2**w),m,2**w),k,nm,w,off,'words'));n+=1
        # per-bit-position bias
        b=z[:m*w].reshape(m,w).sum(0);zz=np.abs(b-m/2)/sqrt(m/4);top.append((zz.max(),k,nm,w,off,'bitbias'));n+=1
        for inv in(0,1):
          vv=v^(inv*(2**w-1))
          for order in(0,1):
            if order: vv=(z[:m*w].reshape(m,w)^inv)@(1<<np.arange(w))
            t=None
            if w in(7,8,9):t=''.join(chr(c&127) if 32<=(c&127)<127 and c<128 else '~' for c in vv)
            if w==5:t=''.join(BAUD[c] for c in vv)
            if w==6:t=''.join(AL[c] if c<36 else '~' for c in vv)
            if t is None:continue
            n+=1
            tw=t.upper()
            ws.append((k,nm,w,off,inv,order,tw)) if 'ws' in globals() else globals().__setitem__('ws',[(k,nm,w,off,inv,order,tw)])
  for l in range(1,min(3000,N//2)):
    a=(x[l:]==x[:-l]).sum();m=N-l;top.append((abs(a-m/2)/sqrt(m/4),k,'autocorr',l,0,'lag'));n+=1
top=[t for t in top];top.sort(key=lambda t:-t[0]);print('stat tests',n);print(top[:15])
from words import base
W=[w for w in base if len(w)>=5 and w.isalpha()]
import re
from collections import defaultdict
byp=defaultdict(set)
for w in W:byp[w[:5]].add(w)
hits=collections.Counter();ex=[];exn=0
q={5:32,6:64,7:128,8:256,9:512}
cnt=collections.Counter(len(w) for w in W)
for k,nm,w,off,inv,o,t in ws:
  for L,cc in cnt.items():exn+=0
  mult=2 if w in(7,8,9) else 1
  for L in range(5,12):hits[('exp',w,L)]+=max(0,len(t)-L+1)*cnt[L]*(mult/q[w])**L
  for i in range(len(t)-4):
    for wd in byp.get(t[i:i+5],()):
      if t.startswith(wd,i):hits[(w,len(wd))]+=1;ex.append((len(wd),wd,k,nm,w,off,inv,o,i))
for w in(5,6,7,8,9):print('bits',w,[(L,hits[(w,L)],round(hits[('exp',w,L)],2)) for L in range(5,10)])
ex.sort(key=lambda e:-e[0]);print(len(ws),ex[:8],[e for e in ex if e[5]==7 or e[4]==7 or e[0]==5 and e[4] in(6,7)])
