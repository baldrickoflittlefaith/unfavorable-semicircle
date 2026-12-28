"""Half A only: dark pixel on a white turned one (and the reverse): does its state follow the pixel two and three turns away?   -> thirdA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
O,p=orbits(lay(rgb())); h=halves(len(O)); O=O[h]; S=step(O); S[O<30]=0; S[O>221]=5
a=np.concatenate([np.roll(S,-j,1) for j in range(4)]); n=147; yy,xx=np.mgrid[:n,:n]; p=p[h]
pos=np.concatenate([np.stack([np.rot90(yy,j)[p[:,0]+73,p[:,1]+73],np.rot90(xx,j)[p[:,0]+73,p[:,1]+73]],1) for j in range(4)]); r,c=pos.T
inb=(r>=16)&(r<=93)&(c>=55)&(c<=133)|(r>=62)&(r<=92)&(c<55)
def kind(s):
    s=set(s.tolist()); return "black" if s=={0} else "white" if s=={5} else "48" if s=={1} else "207" if s=={4} else "tint48" if s=={0,1} else "tint207" if s=={4,5} else "pure" if s=={0,5} else "tint107" if s=={0,2} else "tint148" if s=={3,5} else "other"
K=np.array([[kind(x) for x in s] for s in a]); names=["black","white","pure","48","tint48","207","tint207","tint107","tint148","other"]
for cc,kinds in (("white",("black","tint48","48","pure","white","tint148")),("black",("white","tint207","207","pure","black","tint107"))):
    for t in (2,3):
        print("turned pixel",cc,"| outside block and band | rows X, columns pixel after",t,"turns:",names)
        for x in kinds: m=(K[:,1]==cc)&(K[:,0]==x)&~inb; print("   %-8s"%x,[int((K[m,t]==q).sum()) for q in names],int(m.sum()))
