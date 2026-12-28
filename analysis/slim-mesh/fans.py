import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from collections import defaultdict
X=rounds(unwaved(np.load(o+"/rgb.npy"))); lab=np.load(o+"/lab.npy"); T=(np.arange(2,2+P)%P).reshape(-1,3); L=lab[T]
at=defaultdict(list)
for t in range(len(T)):
    for c in range(3): at[L[t,c]].append((t,c))
# closed fans: triangles round a group whose outer edges form one ring
fans=[]
for g,u in at.items():
    nx={}
    for t,c in u: nx.setdefault(L[t,(c+1)%3],[]).append((L[t,(c+2)%3],t,c))
    if any(len(v)>1 for v in nx.values()): continue
    s=next(iter(nx)); k=s; ring=[]
    while k in nx: v,t,c=nx.pop(k)[0]; ring.append((t,c)); k=v
    if k==s and len(ring)==len(u): fans.append((g,ring))
print("groups whose triangles close into one ring:",len(fans),"of",len(at),"ring sizes",np.bincount([len(r) for _,r in fans]).tolist())
W=np.load(o+"/lab.npy")
for g,r in fans[5:200:30]:
    print("corner group",g,"ring of",len(r))
    for t,c in r:
        q=[T[t,(c+i)%3] for i in range(3)]; print(f"  triangle {t:5d} first corner {'ABC'[c]}"); 
        for n,x in zip(("centre","next  ","last  "),q): print("    ",n,f"{x:6d} g{lab[x]:<6d}"," | ".join("%4d%4d%4d"%tuple(X[k,x].round()) for k in range(6)))
