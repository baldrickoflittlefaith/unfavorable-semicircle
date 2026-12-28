"""Half A of BRING: where are the mixed pixels? by row, column, and the same of the turned place   -> mask1.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from method import *
P=lay(np.clip(rgb(),0,255)); n=147; T=np.rot90(P); O=np.arange(n*n).reshape(n,n); lab=np.minimum.reduce([np.rot90(O,k) for k in range(4)])
o,w=orbits(P); h=halves(len(w)); A=np.zeros((n,n),bool); ids=lab[w[h][:,0]+73,w[h][:,1]+73]; A=np.isin(lab,ids)&np.isfinite(P[...,0])
bl=lambda v:v.max(-1)<34; wh=lambda v:v.min(-1)>221; pure=((P<34)|(P>221)).all(-1); mid=((P>30)&(P<225)).any(-1); y,x=np.mgrid[:n,:n]
_,j=explained(P.reshape(-1,3),T.reshape(-1,3),.82,.42); j=j.reshape(n,n); g=(j==0)|(j==7); c=(j>0)&(j<7)
blk=(y>=16)&(y<=93)&(x>=55)&(x<=133)|(y>=62)&(y<=92)&(x<55); told=A&~blk&(bl(T)|wh(T)); tg=told&(bl(P)&wh(T)|wh(P)&bl(T)|(j>=0)&g); tc=told&(pure&~bl(P)&~wh(P)|c)
def disp(t,m,v,name):
    k=np.bincount(v[t],minlength=n); s=np.bincount(v[t&m],minlength=n); p=(t&m).sum()/t.sum(); u=k>0; X=((s-k*p)[u]**2/(k*p*(1-p))[u]).sum(); print("  %-28s chi2 / freedom %.2f (%d)"%(name,X/(u.sum()-1),u.sum()-1)); return s,k
for nm,t,m in (("grey P",tg,g),("coloured P",tc,c)):
    print(nm,"told",t.sum(),"mixed",(t&m).sum()); 
    for v,name in((y,"row"),(x,"column"),(y-x+73,"diagonal"),(y+x-73,"other diagonal")):
        q=(v>=0)&(v<n); s,k=disp(t&q,m,np.clip(v,0,146),name)
        if name in("row","column"): print("    ",*["%d:%d/%d"%(i,s[i],k[i]) for i in range(n) if k[i]])
