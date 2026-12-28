import sys;sys.path.insert(0,sys.argv[1])
from common import *
dt=np.diff(ut);dn=np.diff(un);same=np.diff(us)==0
for d in range(0,12):
  m=same&(dt==d);print(d,m.sum(),round(np.mean(dn[m]>0),3))
for r in U:
  if (r['r'],r['g'],r['b'])==('135','132','67'):print(r['season'],r['number'],r['char'],r['time_utc_epoch'],r['audio_md5'])
for s in range(1,27):
  if (us==s).sum()<1000: print(s,''.join('-' if c<0 else (AL+'_')[c] for c in uc[us==s]))
