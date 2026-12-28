"""Half A only: did the copy come from the finished picture or from an earlier state of it?   -> orderA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from undoA import *
P=lay(rgb()); O,p=orbits(P); h=halves(len(O)); n=147; yy,xx=np.mgrid[:n,:n]; use=np.zeros((n,n),bool)
for j in range(4): use[np.rot90(yy,j)[p[h][:,0]+73,p[h][:,1]+73],np.rot90(xx,j)[p[h][:,0]+73,p[h][:,1]+73]]=1
k=use; X=P[k]; C=np.rot90(P)[k]; r,c=yy[k],xx[k]; sr,sc=c,146-r      # source place of the turned pixel
print("check of the source place",np.abs(P[sr,sc]-C).max())
inb=lambda r,c:(r>=16)&(r<=93)&(c>=55)&(c<=133)|(r>=62)&(r<=92)&(c<55)
src=inb(sr,sc); here=inb(r,c); g=lambda v,m,t=16:(abs(v-m)<t).all(1)
for nm,a,b in (("48 on white",48,252),("48 on 207",48,207),("207 on black",207,3),("207 on 48",207,48)):
    m=g(X,a,20)&g(C,b,20); print(nm,m.sum(),"mean of X",X[m].mean().round(1),"+-",(X[m].mean(1).std()/max(1,m.sum())**.5).round(1),"source in block",(m&src).sum(),"here in block",(m&here).sum())
S=step(X); T=step(C); pure=lambda s:np.isin(s,(0,5)).all(1)&(np.ptp(s,axis=1)>0)
S0=S.copy(); S0[X<34]=0; S0[X>221]=5
for nm,lev,base in (("tint 48 beside 0",1,0),("tint 207 beside 255",4,5),("tint 107 beside 0",2,0),("tint 148 beside 255",3,5)):
    m=np.isin(S0,(lev,base)).all(1)&(S0==lev).any(1)&(S0==base).any(1)
    want=np.where(S0==lev,{1:255,4:0,2:0,3:255}[lev],{1:0,4:255,2:0,3:255}[lev]) if lev in(1,4) else np.full(S0.shape,{2:0,3:255}[lev])
    ok=(abs(want-C)<62).all(1); wh=g(C,252,34); bl=g(C,3,34)
    for q,w in (("source in block",src),("source outside",~src)): print(nm,q,(m&w).sum(),"turned pixel as the mix asks",(m&w&ok).sum(),"white",(m&w&wh).sum(),"black",(m&w&bl).sum(),"| here in block",(m&w&here).sum())
gm=(g(X,48,20)|g(X,207,20))
for q,w in (("source in block",src),("source outside",~src)): print("grey mixed",q,(gm&w).sum())
