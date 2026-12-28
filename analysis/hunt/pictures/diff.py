import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
import re
t=open(D+'../../wb/nil.html').read()
rows=re.findall(r"<td>(\d+)</td><td>#([0-9a-f]{6})</td><td>([^<]*)</td>",t)
I=np.where(se==99)[0];p={num[i]:i for i in I}
R=[(p[int(i)],[int(h[k:k+2],16) for k in(0,2,4)],A.find(c) if len(c)==1 else -1) for i,h,c in rows if int(i) in p]
i=np.array([r[0] for r in R]);n=np.array([r[1] for r in R]);nl=np.array([r[2] for r in R]);d=rgb[i]-n;ad=abs(d).max(1)
print('n',len(R),'max-channel diff pct',np.percentile(ad,[5,25,50,75,95,99]),'>12:',(ad>12).sum())
g=(ci[i]>=0)&(nl>=0)
for ch in range(3):print('diff vs BRILL char %.2g NIL char %.2g'%(kw(ci[i][g],d[g,ch])[2],kw(nl[g],d[g,ch])[2]))
u=(ci[i][g]-nl[g])%36;print('diff vs letter difference %.2g'%kw(u,ad[g])[2])
S=[3,4,5,6,7,9,10,16,17];best=[]
for a in range(len(S)):
    for b in range(a+1,len(S)):
        x=T['rgb'][se==S[a]].mean(1);y=T['rgb'][se==S[b]].mean(1);L=min(len(x),len(y))
        best.append((round(float(np.corrcoef(x[:L],y[:L])[0,1]),2),S[a],S[b]))
print('season brightness corr same index',sorted(best,key=lambda q:-abs(q[0]))[:6])
