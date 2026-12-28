"""python3 -I scan.py tab.npz season Wlo Whi step lag G q... : total cost against row width"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1]); s=int(sys.argv[2]); a,b,st,lag,G=map(int,sys.argv[3:8]); qs=[float(v) for v in sys.argv[8:]]
j=np.flatnonzero(T['season']==s); j=j[np.argsort(T['num'][j])] if s==99 else j
rgb=T['rgb'][j].astype(float); d2=((rgb-rgb.mean(0))**2).sum(1).mean()/2; s2=d2*float(os.environ.get('M','.3')); print('season',s,'n',len(rgb),'noise fraction',s2/d2)
for q in qs:
  print('q',q); R=[]
  for W in range(a,b+1,st):
    g,g0,c=align(rgb,W,G,q=q,s2=s2,K=3,KM=min(12,G-1),iters=8); R.append((W,round(c[0]),round(c[-1]),int(g[-1]),len(gaps(g)[0])))
  m=min(r[2] for r in R)
  for r in R: print('  W%4d forward %6d refined %6d (+%d) lost %d places %d'%(r[0],r[1],r[2],r[2]-m,r[3],r[4]))
