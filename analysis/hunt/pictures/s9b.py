import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
import csv
R=list(csv.DictReader(open(D+'../videos.csv')))
def pairs(k):
    o=np.argsort(k,kind='stable');s=k[o];P=[]
    i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j]==s[i]:j+=1
        P+=[(o[a],o[b]) for a in range(i,j) for b in range(a+1,j)];i=j
    return P
print('season: same-cell pairs obs/exp; of these same char obs/exp z')
for s in [2,3,4,5,6,7,8,9,10,11,13,14,16,17]:
    I=np.where((se==s)&dot&(ci>=0))[0]
    if s==7:I=I[I>=np.where(se==7)[0][0]+270]
    n=len(I);q=dy[I]*50+dx[I];P=pairs(q);c=ci[I];fr=np.bincount(c)/n;ps=(fr**2).sum()
    so=sum(c[a]==c[b] for a,b in P);e=n*(n-1)/2/2500
    print(s,n,'%d/%.0f z=%.1f'%(len(P),e,(len(P)-e)/e**.5),'same %d/%.1f z=%.1f'%(so,len(P)*ps,(so-len(P)*ps)/(len(P)*ps*(1-ps)+1e-9)**.5))
I=np.where((se==9))[0];q=dy[I]*50+dx[I];b=ci[I]-26;t=T['t'][I];n=len(I)
print('gaps',[(int(k),int(g)) for k,g in enumerate(np.diff(t)) if g>600])
P=pairs(q);S=[(a,c) for a,c in P if b[a]==b[c]];F=[(a,c) for a,c in P if b[a]!=b[c]]
h=lambda P:np.histogram([c-a for a,c in P],np.arange(0,1451,100))[0]
print('lag hist same',h(S));print('lag hist diff',h(F))
print('same pairs positions',sorted((int(a),int(c)) for a,c in S)[:80])
print('same-pair colours equal',sum((rgb[I[a]]==rgb[I[c]]).all() for a,c in S),'diff-pair colours eq',sum((rgb[I[a]]==rgb[I[c]]).all() for a,c in F))
# split-point scan: is there a cut where each half has no repeats?
best=[]
for cut in range(0,n,1):
    w=sum((a<cut)==(c<cut) for a,c in S);best.append(w)
print('best cut',int(np.argmin(best)),min(best))
print('first repeats per bit as you go: ',[sorted(int(c) for a,c in S if b[a]==k)[:10] for k in(0,1)])
for k in(0,1):print('bit',k,'count',(b==k).sum(),'distinct cells',len(set(q[b==k])),'expected distinct %.0f'%(2500*(1-(1-1/2500)**(b==k).sum())))
