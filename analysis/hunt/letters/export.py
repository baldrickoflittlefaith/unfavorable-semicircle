import sys;sys.path.insert(0,sys.argv[1])
from common import *
un.astype(np.int32).tofile('titles.i32')
f=open('windows.txt','w')
def out(nm,x):print(nm,len(x),*x,file=f)
for s in(4,5,7,16,17,6,9,10):
  x=uc[us==s];t=ut[us==s];need=14 if s in(4,5,7,16) else 20 if s==17 else 60;n=0
  if s==7:x=x[270:];t=t[270:]
  best=[]
  for i in range(len(x)-need):
    if (x[i:i+need]>=0).all() and (x[i:i+need]<36).all():best.append((-np.diff(t[i:i+need]).min(),i))
  best.sort();used=[]
  for m,i in best:
    if all(abs(i-j)>need for j in used):used.append(i);out('s%d@%d_mindt%d'%(s,i,-m),x[i:i+need])
    if len(used)==2:break
u=0
for i in range(100,len(bc),7000):
  while not((bc[i:i+14]>=0).all() and (bc[i:i+14]<36).all()):i+=1
  if u<2:out('brill@%d'%i,bc[i:i+14]);u+=1
