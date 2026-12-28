# title distribution tests. usage: python3 -I dist.py videos.csv
import sys,csv,math
import numpy as np
R=[r for r in csv.DictReader(open(sys.argv[1],newline='')) if r['series']=='unnamed']
n=np.array([int(r['number']) for r in R]);s=np.array([int(r['season']) for r in R]);N=len(n)
print('N',N,'min',n.min(),'max',n.max(),'distinct',len(np.unique(n)))
print('smallest',np.sort(n)[:8],'largest',np.sort(n)[-8:])
print('expected gap at each end',1e6/N)
raw=[''.join(c for c in r['title'] if c.isdigit()) for r in R]
print('titles with leading zero',sum(len(x)>1 and x[0]=='0' for x in raw),'below 100000:',(n<100000).sum(),'expected',N/10)
def z(c,e=None):
    e=c.sum()/len(c) if e is None else e
    return (((c-e)**2/e).sum()-(len(c)-1))/math.sqrt(2*(len(c)-1))
for b in (10,100,1000,4096): 
    c=np.bincount(n*b//10**6,minlength=b); e=np.bincount(np.arange(10**6)*b//10**6,minlength=b)*N/1e6
    print('bins',b,'z %.2f'%z(c,e))
q=[]
for m in range(2,1025):
    e=np.bincount(np.arange(10**6)%m,minlength=m)*N/1e6
    q.append((z(np.bincount(n%m,minlength=m),e),m))
q.sort();print('modulus 2..1024 top',[(round(a,2),m) for a,m in q[-6:]],'low',[(round(a,2),m) for a,m in q[:3]])
u=np.sort(n)/1e6;k=np.arange(N);D=max((u-k/N).max(),((k+1)/N-u).max());print('KS D*sqrt(N) %.3f (5%% level 1.36)'%(D*math.sqrt(N)))
def pairs(x):
    c=np.unique(x,return_counts=True)[1];return int((c*(c-1)//2).sum())
print('all: equal pairs',pairs(n),'expected %.1f'%(N*(N-1)/2e6))
T=E=0
for a in range(1,27):
    x=n[s==a];p=pairs(x);e=len(x)*(len(x)-1)/2e6;T+=p;E+=e;print('season',a,'n',len(x),'pairs',p,'exp %.2f'%e)
print('within-season total',T,'exp %.1f'%E)
# values reachable by single 15-bit draw maps
v=np.arange(32768)
for nm,S in (('floor(v*1e6/32768)',v*10**6//32768),('floor(v*1e6/32767)',v*10**6//32767),('round',np.rint(v*1e6/32768).astype(int)),('v*30 +0..29 max',None)):
    if S is not None: print('15-bit',nm,'titles in set',np.isin(n,S).sum(),'expected by chance %.0f'%(N*len(np.unique(S))/1e6))
# predicted tilt of 2^k mod 1e6 (extra weight on residues < 2^k mod 1e6)
for k in (20,24,30,31,32):
    M=2**k;r=M%10**6;f=M//10**6;p=(f+1)*r/M;o=(n<r).sum()
    print('2^%d %% 1e6: titles <%d obs %d; uniform %.0f; mod-model %.0f; sd %.0f'%(k,r,o,N*r/1e6,N*p,math.sqrt(N*r/1e6*(1-r/1e6))))
