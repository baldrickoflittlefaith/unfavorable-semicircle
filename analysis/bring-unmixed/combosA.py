"""Half A only: given the colour of the turned pixel, how often each colour of X   -> combosA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *; from collections import Counter
O,p=orbits(lay(rgb())); h=halves(len(O)); O=O[h]; p=p[h]; n=147; yy,xx=np.mgrid[:n,:n]
S=step(O); S[(O<34)]=0; S[O>221]=5
a=np.concatenate([np.roll(S,-j,1) for j in range(4)]); pos=np.concatenate([np.stack([np.rot90(yy,j)[p[:,0]+73,p[:,1]+73],np.rot90(xx,j)[p[:,0]+73,p[:,1]+73]],1) for j in range(4)])
nm=lambda s:"".join("0a34b5"[i] for i in s); r,c=pos.T
for C in ("555","000","050","500","005","055","505","550"):
    q=[nm(s[0]) for s in a if nm(s[1])==C]; print("turned pixel",C,len(q),Counter(q).most_common(40 if C in("555","000") else 14))
f=lambda sel,name:print(name,sel.sum(),"rows by 21",np.bincount(r[sel]//21,minlength=7),"columns",np.bincount(c[sel]//21,minlength=7),"col mod 3",np.bincount(c[sel]%3),"row mod 3",np.bincount(r[sel]%3))
N=np.array([nm(s[0]) for s in a]); D=np.array([nm(s[1]) for s in a])
part=np.isin(N,["00a","0a0","a00","aa0","0aa","a0a"])
f(part&(D=="555"),"dark tint 48, copy white"); f((N=="aaa")&(D=="555"),"grey 48, copy white"); f((N=="bbb"),"grey 207")
f(np.isin(N,["003","030","300","330","033","303"]),"tint 107"); f(np.isin(N,["554","545","455","544","454","445"]),"tint 148")
f(np.isin(N,["005","050","500","550","055","505"]),"pure colours"); f((N=="000")&(D=="555"),"black, copy white"); f((N=="555")&(D=="000"),"white, copy black")
