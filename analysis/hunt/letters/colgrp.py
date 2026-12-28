import sys;sys.path.insert(0,sys.argv[1])
from common import *
def pr(g): 
  t=''.join('-' if c<0 else (AL+'_')[c] for c in g);return t
# for each season: same exact colour pairs & same char within; expected 1/k
for s in range(2,18):
  i=np.where((us==s))[0]
  if s==7:i=i[270:]
  G=collections.defaultdict(list)
  for a in i:G[tuple(rgb[a])].append(uc[a])
  k=len(set(uc[i]));pairs=same=0
  for g in G.values():
    g=np.array(g);n=len(g);pairs+=n*(n-1)//2;c=np.unique(g,return_counts=True)[1];same+=(c*(c-1)//2).sum()
  big=sorted(G.items(),key=lambda x:-len(x[1]))[:8]
  print(s,'n',len(i),'colours',len(G),'same-colour pairs',pairs,'same char',same,'exp',round(pairs/k,1),'top',[(tuple(map(int,c)),len(g),len(set(g))) for c,g in big])
b=np.where((rgb.sum(1)==0)&(uc>=0))[0];print([(int(us[a]),int(a),pr([uc[a]])) for a in b])
for s in(11,13,14):
  i=np.where(us==s)[0];G=collections.defaultdict(list)
  for a in i:G[tuple(rgb[a])].append(uc[a])
  for c,g in sorted(G.items(),key=lambda x:-len(x[1]))[:30]:print(s,tuple(map(int,c)),len(g),len(set(g)),''.join(sorted(pr(g))))
