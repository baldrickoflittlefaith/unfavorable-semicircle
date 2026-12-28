import sys; o=sys.argv[1]
import numpy as np
from collections import Counter,defaultdict
P=14130
def net(lab,ph,say=1):
    x=(np.arange(ph,ph+P)%P).reshape(-1,3); t=lab[x]; dg=(t[:,0]==t[:,1])|(t[:,1]==t[:,2])|(t[:,0]==t[:,2]); E=defaultdict(lambda:[0,0])
    for a,b,c in t[~dg]:
        for u,v in ((a,b),(b,c),(c,a)): E[(min(u,v),max(u,v))][int(u>v)]+=1
    c=Counter(tuple(v) for v in E.values()); opp=sum(min(k)*n for k,n in c.items()); same=sum((k[0]*(k[0]-1)//2+k[1]*(k[1]-1)//2)*n for k,n in c.items()); prod=sum(k[0]*k[1]*n for k,n in c.items())
    if say: print(f"phase {ph}: triangles with a repeated group {dg.sum()}, edges {len(E)}, pairs of uses opposite {prod}, same way {same}; uses (one way, other way): {c.most_common(9)}")
    return E,t,dg
if __name__=="__main__":
    lab=np.load(o+"/lab.npy")
    for ph in (0,1,2): net(lab,ph)
    print("rows shuffled as triangles' corners at random:"); r=np.random.default_rng(0).permutation(lab); net(r,2)
