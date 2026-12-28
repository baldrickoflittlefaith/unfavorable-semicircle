"""Half A only: whole colours (six steps for each channel) of a pixel and of the turned one   -> typesA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *; from collections import Counter
O,p=orbits(lay(rgb())); h=halves(len(O)); O=O[h]; p=p[h]; S=step(O); n=147; yy,xx=np.mgrid[:n,:n]
a=np.concatenate([np.roll(S,-j,1) for j in range(4)]); pos=np.concatenate([np.stack([np.rot90(yy,j)[p[:,0]+73,p[:,1]+73],np.rot90(xx,j)[p[:,0]+73,p[:,1]+73]],1) for j in range(4)])
nm=lambda s:"".join("0a34b5"[i] for i in s)      # a=48 3=107 4=148 b=207
def kind(s):
    s=list(s); lo=[i for i in s if i<=1]; 
    if set(s)<={0}: return "black"
    if set(s)<={5}: return "white"
    if set(s)<={0,5}: return "pure colour"
    if set(s)<={1}: return "grey48"
    if set(s)<={4}: return "grey207"
    if set(s)<={0,1}: return "black+tint48"
    if set(s)<={4,5}: return "white+tint207"
    if set(s)<={0,2}: return "black+tint107"
    if set(s)<={3,5}: return "white+tint148"
    return "other"
K=["black","white","pure colour","grey48","grey207","black+tint48","white+tint207","black+tint107","white+tint148","other"]
r,c=pos.T; zone=(r>=95)&(c>=14)&(c<=92)|(r<=60)&(c>=20)&(c<=52)
for z,q in (("zone",zone),("elsewhere",~zone)):
    for t in (1,3):
        T=np.zeros((10,10),int); 
        for s in a[q]: T[K.index(kind(s[0])),K.index(kind(s[t]))]+=1
        print(z,"rows X, columns pixel turned by",t,K); [print("%-14s"%K[i],T[i],T[i].sum()) for i in range(10)]
for k in K[3:]:
    print(k,Counter((nm(s[0]),nm(s[1])) for s in a if kind(s[0])==k).most_common(24))
