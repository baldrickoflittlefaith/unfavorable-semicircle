import sys;sys.path.insert(0,'WORK_FOLDER/hunt/pictures')
from lib import *
import re
t=open(D+'../../wb/nil.html').read()
rows=re.findall(r"<td>(\d+)</td><td>#([0-9a-f]{6})</td><td>([^<]*)</td>",t)
txt=open('PROJECT_FOLDER/transcripts/nil.txt').read().strip()
NC=np.full((len(txt),3),np.nan)
nl=np.full(len(txt),-1)
for i,h,c in rows:
    i=int(i);NC[i]=[int(h[k:k+2],16) for k in(0,2,4)];nl[i]=A.find(c) if len(c)==1 else -1
tl=np.array([A.find(c) for c in txt]);
h=~np.isnan(NC[:,0]);print('NIL colours',h.sum(),'letters agree html vs txt',(nl[h]==tl[h]).mean())
I=np.where(se==99)[0];BC=np.full((29274,3),np.nan);BC[num[I]]=T['rgb'][I];bl=np.full(29274,-1);bl[num[I]]=ci[I]
BC=(BC-16)/1.0 
def sim(a,b):
    m=~np.isnan(a[:,0])&~np.isnan(b[:,0])
    if m.sum()<100:return -9
    x=a[m];y=b[m];x=x-x.mean(0);y=y-y.mean(0);return (x*y).sum()/((x*x).sum()*(y*y).sum())**.5
L=6424;print('same index colour corr',sim(NC[:L],BC[:L]))
sc=[(sim(NC[max(0,-o):L],BC[max(0,o):max(0,o)+L-max(0,-o)]),o) for o in range(-1500,20000)]
sc.sort(reverse=True);print('best global offsets',[(round(float(a),3),o) for a,o in sc[:6]])
# local offset path
tot=ok=0;path=[]
for s in range(0,L-400,200):
    b=max((sim(NC[s:s+400],BC[s+o:s+o+400]),o) for o in range(max(-s,-600),1500));path.append((s,b[1],round(float(b[0]),2)))
print(path)
# letters at matched places: +-10 neighbours of local offset
for e in range(-10,11):
    a=[];
    for s,o,r in path:
        k=np.arange(s,s+200);k=k[(k+o+e>=0)];x=tl[k];y=bl[k+o+e];g=(x>=0)&(y>=0);a.append((g.sum(),(x[g]==y[g]).sum()))
    a=np.array(a).sum(0);z=(a[1]-a[0]/36)/(a[0]/36*35/36)**.5;print(e,'%d/%d z=%.1f'%(a[1],a[0],z),end='; ')
print()
# BRILL: letters v picture
B=np.where(bl>=0)[0];f=np.nan_to_num(BC,nan=np.nanmean(BC));c=bl;w=1000;res=[]
r=f-np.mean([np.roll(f,o,0) for o in(-1,1,-w,w)],0)
for ch in range(3):
    res+=[(kw(c[B],r[B,ch])[2],'resid',ch),(kw(c[B],abs(r[B,ch]))[2],'absresid',ch)]
    for m in(2,4,8,16):res.append((cont(c[B],np.rint(f[B,ch]).astype(int)%m)[2],f'mod{m}',ch))
for k in list(range(-150,151))+[w*j+e for j in range(-5,6) for e in range(-3,4)]:
    J=B[(B+k>=0)&(B+k<29274)]
    if k:res.append((kw(c[J],abs(f[J]-f[J+k]).sum(1))[2],'shift',k))
for ww in range(2,1100):res.append((cont(c[B],B%ww)[2],'col',ww)) if len(B)/ww>25 else 0
res.sort(key=lambda x:x[0]);print(len(res),[('%.1e'%x[0],)+x[1:] for x in res[:5]],'min*n %.2f'%(res[0][0]*len(res)))
