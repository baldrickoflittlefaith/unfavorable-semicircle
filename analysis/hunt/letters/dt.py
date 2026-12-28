import sys;sys.path.insert(0,sys.argv[1])
from common import *
import subprocess,os
dt=np.r_[-1,np.diff(ut)]
for s in [4,5,7,16]:
  i=np.where(us==s)[0]; i=(i[270:] if s==7 else i)[3:-3]
  k=i[uc[i]==36]
  q=lambda a:tuple(np.percentile(dt[a],[10,50,90]).round())
  print(s,'normal',q(i[uc[i]<36]),'37th',q(k),*[('+%d'%j,q(k+j)) for j in(-2,-1,1,2,3)])
  # by character: median dt
  m=[np.median(dt[i[uc[i]==c]]) for c in range(37)];print('  median dt by char',m)
  sz=np.array([os.path.getsize(U[a]['path']) for a in i]);print('  corr log size/dt',np.corrcoef(np.log(sz),np.log(dt[i]+1))[0,1],'size37',np.median(sz[uc[i]==36]),'size other',np.median(sz[uc[i]<36]))
  for j in(-3,-2,-1,1,2,3):print('   size(prev%+d) vs dt'%j,round(np.corrcoef(np.log(sz[3:-3]),np.log(np.roll(dt[i],-j)[3:-3]+1))[0,1],3),end='')
  # clustering of 37 : counts of pairs at gap 1..10
  print('\n  pairs at gap',[int(np.isin(k+g,k).sum()) for g in range(1,11)],'exp',round(len(k)**2/len(i),1))
