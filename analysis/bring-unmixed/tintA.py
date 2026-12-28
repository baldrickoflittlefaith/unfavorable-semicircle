"""Half A only: the dark tints (0 and 48 mixed among the channels) on a white turned pixel: does the hue follow another pixel?   -> tintA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from undoA import *
from collections import Counter
P=lay(rgb()); O,p=orbits(P); h=halves(len(O)); n=147; yy,xx=np.mgrid[:n,:n]; use=np.zeros((n,n),bool)
for j in range(4): use[np.rot90(yy,j)[p[h][:,0]+73,p[h][:,1]+73],np.rot90(xx,j)[p[h][:,0]+73,p[h][:,1]+73]]=1
S=np.full((n,n,3),-1); k=np.isfinite(P[...,0]); v=P[k]; s=step(v); s[v<30]=0; s[v>221]=5; S[k]=s
C=np.rot90(S); lo=np.isin(S,(0,1)).all(2)&(S==1).any(2)&(S==0).any(2)&use; T=lo&(C==5).all(2); hue=(S==1)
print("tints on white",T.sum(),"channels lit R G B",hue[T].sum(0),"kinds",Counter(map(tuple,hue[T].astype(int))).most_common())
chroma=lambda z:(z>=3).astype(float)-(z>=3).mean(-1,keepdims=True)
h0=hue[T]-hue[T].mean(1,keepdims=True); res=[]
for t in range(4):
    R=np.rot90(S,t); ok0=np.rot90(use,t)
    for dy in range(-6,7):
        for dx in range(-6,7):
            if (dy+dx)%2: continue
            Q=np.roll(R,(dy,dx),(0,1))[T]; ok=(np.roll(ok0,(dy,dx),(0,1))[T])&(Q[:,0]>=0); q=chroma(Q[ok]); sc=(h0[ok]*q).sum(); nn=(q**2).sum()*(h0[ok]**2).sum(1).mean()/2; res.append((sc/max(nn,1e-9)**.5,t,dy,dx,int((np.ptp(q,axis=1)>0).sum())))
res.sort(reverse=True); print("hue like another pixel (units of chance, turn, row, column, coloured pixels):",[(round(a[0],1),)+a[1:] for a in res[:6]],"lowest",[(round(a[0],1),)+a[1:] for a in res[-3:]])
# values of the unlit channels, and place
print("mean of lit",P[T][hue[T]].mean(),"unlit",P[T][~hue[T]].mean()); A=(S==1).all(2)&use&(C==5).all(2)
for nm,m in (("tint",T),("grey 48",A)):
    print(nm,"rows by 14",np.bincount(yy[m]//14,minlength=11),"columns",np.bincount(xx[m]//14,minlength=11))
    for t in (2,3): R=np.rot90(S,t)[m]; print("   turned",t,"black",(R==0).all(1).mean().round(2),"white",(R==5).all(1).mean().round(2))
    for d in ((1,1),(1,-1),(0,2),(2,0)):
        R=np.concatenate([np.roll(S,e,(0,1))[m] for e in (d,(-d[0],-d[1]))]); print("   neighbours",d,"black %.2f white %.2f tint48 %.2f grey48 %.2f pure %.2f"%((R==0).all(1).mean(),(R==5).all(1).mean(),(np.isin(R,(0,1)).all(1)&(R==1).any(1)&(R==0).any(1)).mean(),(R==1).all(1).mean(),(np.isin(R,(0,5)).all(1)&(np.ptp(R,axis=1)>0)).mean()))
