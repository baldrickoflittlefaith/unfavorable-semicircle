import sys; o=sys.argv[1]
import numpy as np
from collections import Counter,defaultdict
P=14130; l=np.load(o+"/lab10.npy"); T=(np.arange(2,2+P)%P).reshape(-1,3); L=l[T]; nt=len(L); N="AB BC CA".split(); H=defaultdict(list)
for t in range(nt):
    for i in range(3): H[(L[t,i],L[t,(i+1)%3])].append((t,i))
opp=np.zeros((3,3),int); same=opp.copy()
for (u,v),x in H.items():
    for t,i in x:
        for s,j in H.get((v,u),[]): opp[i,j]+=1
        for s,j in x:
            if s!=t: same[i,j]+=1
print("sides that meet, opposite ways (rows, columns AB BC CA; each meeting counted from both)\n",opp,"\nsame way\n",same)
U=np.zeros((l.max()+1,3),int)
for c in range(3): np.add.at(U[:,c],L[:,c],1)
print("uses as (A,B,C) of a corner:",Counter(map(tuple,U.tolist())).most_common(30)); print("corners used as A only",((U[:,0]>0)&(U[:,1:].sum(1)==0)).sum(),"as B or C only",((U[:,0]==0)&(U[:,1:].sum(1)>0)).sum(),"both",((U[:,0]>0)&(U[:,1:].sum(1)>0)).sum()); print("B uses minus C uses",sorted(Counter((U[:,1]-U[:,2]).tolist()).items()))
# undirected neighbours: triangles whose corner sets share two corners, whatever side
S=defaultdict(list)
for t in range(nt):
    for i in range(3): S[frozenset((int(L[t,i]),int(L[t,(i+1)%3])))].append((t,N[i]))
print("times a pair of corners is used in all",sorted(Counter(len(v) for v in S.values()).items()))
print("for pairs used twice or more, the sides:",Counter("+".join(sorted(x for _,x in v)) for v in S.values() if len(v)>1).most_common(12))
# print the 12 busiest A fans
F=defaultdict(list)
for t in range(nt): F[L[t,0]].append(t)
for g in sorted(F,key=lambda g:-len(F[g]))[:8]: 
    nm={}; print("A =",g,"pairs B>C:",[f"{nm.setdefault(L[t,1],len(nm))}>{nm.setdefault(L[t,2],len(nm))}" for t in F[g]],"at triangles",F[g])
