import sys;sys.path.insert(0,sys.argv[1])
from common import *
for s in [2,3,4,5,7,8,11,13,14,16]:
  i=np.where(us==s)[0]; i=i[270:] if s==7 else i
  k=i[uc[i]==36];d=np.diff(k)
  print(s,'n',len(k),'rate*37',round(len(k)/len(i)*37,2),'adjacent',(d==1).sum(),'exp',round(len(k)**2/len(i),1),'pos bins',np.bincount((k-i[0])*10//len(i),minlength=10),'tail',(k[-15:]-i[-1]))
  for a in k[:-1][d==1]:print('   ',a-i[0],un[a],un[a+1],'dt',ut[a+1]-ut[a],rgb[a],rgb[a+1],U[a]['audio_md5'][:5],U[a+1]['audio_md5'][:5])
