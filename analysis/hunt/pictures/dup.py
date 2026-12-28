import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
import csv,collections
R=list(csv.DictReader(open(D+'../videos.csv')));md=np.array([r['audio_md5'] for r in R])
FR=np.zeros((len(R),3750),np.uint8)
for p in range(3):FR[p::3]=np.load(D+f'yuv{p}.npy',mmap_mode='r')
import hashlib
fh=np.array([hashlib.md5(x.tobytes()).hexdigest()[:12] for x in FR[:48259]])
print('season | pairs with identical decoded frame: total, same char, expected same char')
tot=np.zeros(3)
for s in range(1,27):
    I=np.where((se==s)&T['ok'])[0]
    if s==7:I=I[I>=np.where(se==7)[0][0]+270]
    g=collections.defaultdict(list)
    for i in I:g[fh[i]].append(i)
    P=[(a,b) for v in g.values() for k,a in enumerate(v) for b in v[k+1:] if ci[a]>=0 and ci[b]>=0]
    c=ci[I];c=c[c>=0]
    if not len(P):continue
    ps=((np.bincount(c)/len(c))**2).sum();o=sum(ci[a]==ci[b] for a,b in P)
    dd=sum(1 for a,b in P if not dot[a]);so=sum(1 for a,b in P if ci[a]==ci[b] and not dot[a])
    print(s,len(I),'pairs',len(P),'same',o,'exp %.1f'%(len(P)*ps),'| no-dot pairs',dd,'same',so, '| md5 same among same-char:',sum(md[a]==md[b] for a,b in P if ci[a]==ci[b]))
I=np.where(se==9)[0];q=dy[I]*50+dx[I];b=ci[I];W=(rgb[I]==255).all(1)
top=collections.Counter(map(tuple,rgb[I].tolist())).most_common(4);print('S9 colours',top)
w=(rgb[I]==np.array(top[0][0])).all(1);nw=w.sum();d=len(set(zip(q[w],b[w])))
print('commonest colour',nw,'distinct (dot,char)',d,'; draws needed for that many distinct out of 5000: %.0f'%(np.log(1-d/5000)/np.log(1-1/5000)))
P=[(i,j) for i in range(len(I)) for j in range(i+1,len(I)) if q[i]==q[j]]
for nm,f in(('both commonest',lambda i,j:w[i]and w[j]),('otherwise',lambda i,j:not(w[i]and w[j]))):
    Q=[x for x in P if f(*x)];print(nm,len(Q),'same char',sum(b[i]==b[j] for i,j in Q))
