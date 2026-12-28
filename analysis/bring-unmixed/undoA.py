"""Half A only: the mixed pixels put back to their P. Does the likeness go? And how often is each kind mixed, by region   -> undoA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from maskA import *; from scipy.ndimage import gaussian_filter as G
cor=np.array([[i&1,i>>1&1,i>>2&1] for i in range(8)])*255.; NAMES=["black","red","green","yellow","blue","magenta","cyan","white"]
def less(z):
    ok=np.isfinite(z); f=np.where(ok,z,0); return np.where(ok,z-G(f,4)/np.maximum(G(ok.astype(float),4),1e-3),np.nan)
if __name__=="__main__":
    P=lay(np.clip(rgb(),0,255)); O,p=orbits(P); h=halves(len(O)); n=147; yy,xx=np.mgrid[:n,:n]
    use=np.zeros((n,n),bool)
    for j in range(4): use[np.rot90(yy,j)[p[h][:,0]+73,p[h][:,1]+73],np.rot90(xx,j)[p[h][:,0]+73,p[h][:,1]+73]]=1
    C=np.rot90(P,1); k=use; s,j,q=state(P[k],C[k]); Q=np.full_like(P,np.nan); Q[k]=np.where((s==1)[:,None],cor[j],P[k]); r,c=yy[k],xx[k]
    def rep(name,a,b,sel=None):
        o=[]
        for ch in range(3):
            u,v=a[...,ch],b[...,ch]; m=np.isfinite(u)&np.isfinite(v)&use; m=m if sel is None else m&sel; o.append(np.corrcoef(u[m],v[m])[0,1])
        print("%-60s likeness R G B"%name,np.round(o,3))
    L=lambda a: np.stack([less(a[...,i]) for i in range(3)],-1); lp,lq=L(P),L(Q); wP=L(np.where(use[...,None],P,np.nan))
    for t,nm in ((1,"quarter"),(2,"half"),(3,"three quarters")):
        rep("X and X turned "+nm,wP,np.rot90(wP,t)); rep("X with mixed put back and X turned "+nm,lq,np.rot90(wP,t)); rep("both put back "+nm,lq,np.rot90(lq,t))
    block=(r>=16)&(r<=93)&(c>=55)&(c<=133); band=(r>=62)&(r<=92)&(c<55); rest=~block&~band
    col=np.where(s==1,j,q); far=np.linalg.norm(cor[col]-C[k],axis=1)>200
    for nm,z in (("block",block),("band",band),("rest",rest)):
        print(nm,"P: mixed/told, where the turned pixel is clearly different:",[(NAMES[i],int((s[z&far&(col==i)]==1).sum()),int((s[z&far&(col==i)]>=0).sum())) for i in range(8)])
        g=(s==0)&((col==0)|(col==7)); cg=np.ptp(C[k],axis=1)<30; lo=C[k].max(1)<40; hi=C[k].min(1)>215
        T=[[int((z&(s!=1)&(col==a)&b).sum()) for b in (lo,hi)] for a in (0,7)]; print("   not seen as mixed: black/white (rows) on turned black/white",T,"mixed:",int((z&(s==1)&(col==0)&hi).sum()),int((z&(s==1)&(col==7)&lo).sum()))
