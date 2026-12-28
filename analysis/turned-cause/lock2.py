"""Part 1e, 1f in half A: direction, place, scale, channels   -> lock2.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from lib import *
a=video("lock"); m=HALF; c=chans(a); y,x=np.mgrid[:N,:N]-124.5; rad=np.hypot(y,x)
print("channel against channel (rows here, columns turned once), G4 grain")
K=("R","G","B","brightness","R-G","G-B"); Z={k:less(c[k]) for k in K}
for k in K: print("  %-10s"%k,*["%6.3f"%cor(Z[k],np.rot90(Z[j]),m) for j in K])
print("relative grain x/surround, both surroundings >8 (quarter, half)")
Rg={k:np.where(surround(c[k])>8,np.log((np.maximum(c[k],0)+4)/(surround(c[k])+4)),np.nan) for k in("R","G","B")}
for k in Rg: print("  ",k,show(Rg[k],np.rot90(Rg[k]),m),show(Rg[k],np.rot90(Rg[k],2),m))
print("scale: bands by Gauss (small scales first)")
g=lambda b,s:(lambda ok:G(np.nan_to_num(b),s)/np.maximum(G(ok,s),1e-3))(np.isfinite(b)*1.)
for k in("R-G","brightness"):
    b=c[k]; sm=[b]+[g(b,s) for s in(1,2,4,8,16)]; print("  ",k,*[n+" "+show(np.where(np.isfinite(b),u-v,np.nan),np.rot90(np.where(np.isfinite(b),u-v,np.nan)),m) for n,u,v in zip(("0-1","1-2","2-4","4-8","8-16"),sm,sm[1:])])
s=surround(a.max(2)); sc=np.rot90(s); lo,hi=np.minimum(s,sc),np.maximum(s,sc)
print("brightness of surroundings: darker of the two (rows), brighter (columns); red minus green: likeness (pairs), and covariance / 100")
E=[0,8,25,60,256]; z=Z["R-G"]; q=np.rot90(z)
for i in range(4): print("  ",*["%s (%d)"%(show(z,q,w),w.sum()) for j in range(i,4) for w in[m&np.isfinite(z*q)&(lo>=E[i])&(lo<E[i+1])&(hi>=E[j])&(hi<E[j+1])]])
print("distance from middle",*["%d: %s"%(r,show(z,q,m&(rad>=r)&(rad<r+25))) for r in range(0,175,25)])
print("direction (standardised third moments, turn 1: here x, turned c)")
for k in K:
    u,v=Z[k],np.rot90(Z[k]); w=m&np.isfinite(u*v); U,V=(u[w]-u[w].mean())/u[w].std(),(v[w]-v[w].mean())/v[w].std(); d=U*V*V-U*U*V; print("  %-10s x c c %.3f  x x c %.3f  difference %.3f +- %.3f  skew %.2f"%(k,(U*V*V).mean(),(U*U*V).mean(),d.mean(),d.std()/w.sum()**.5,(U**3).mean()))
print("local model x = k + p s + w c + q cs, by brightness of own surroundings and turned ones; R,G,B pooled, turn 1 and 3")
for t in(1,3):
    for i in range(4):
        for j in range(4):
            Q=[];Yv=[]
            for ch in range(3):
                b=a[...,ch]; S=surround(b); C,CS=np.rot90(b,t),np.rot90(S,t); w=m&np.isfinite(b*C)&(S>=E[i])&(S<E[i+1])&(CS>=E[j])&(CS<E[j+1]); Q.append(np.stack([np.ones(w.sum()),S[w],C[w],CS[w]],1)); Yv.append(b[w])
            Q,Yv=np.concatenate(Q),np.concatenate(Yv); be,*_=np.linalg.lstsq(Q,Yv,rcond=None); r=Yv-Q@be; cv=np.linalg.inv(Q.T@Q)*r.var(); print("  turn",t,"own %d-%d turned %d-%d"%(E[i],E[i+1],E[j],E[j+1]),"n",len(Yv),"own %.2f turned pixel %.3f+-%.3f its surroundings %.3f+-%.3f"%(be[1],be[2],cv[2,2]**.5,be[3],cv[3,3]**.5))
