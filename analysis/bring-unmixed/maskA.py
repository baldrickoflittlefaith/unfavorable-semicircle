"""Half A only: which pixels are mixed? Neighbours, place in the row of frames, the turned pixel's own state   -> maskA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
def state(X,C):
    "per pixel: 1 mixed, 0 not mixed, -1 cannot be told. Compares X with P, .81P+.19C (P grey), .42P+.58C (P coloured) over the 8 corner colours of P"
    cor=np.array([[i&1,i>>1&1,i>>2&1] for i in range(8)])*255.; w=np.where((cor.max(1)==cor.min(1)),.81,.42)
    e0=np.linalg.norm(X[:,None]-cor[None],axis=2).min(1); M=w[None,:,None]*cor[None]+(1-w)[None,:,None]*C[:,None]; d=np.linalg.norm(X[:,None]-M,axis=2); same=np.linalg.norm(M-cor[None],axis=2)<25; j=d.argmin(1); e1=d[np.arange(len(X)),j]
    q=np.linalg.norm(X[:,None]-cor[None],axis=2).argmin(1); amb=np.linalg.norm(w[q][:,None]*cor[q]+(1-w[q])[:,None]*C-cor[q],axis=1)<25
    s=np.where((e1<30)&(e1<e0-12),1,np.where(e0<30,0,-1)); s[(s==0)&amb]=-1; return s,j,q
if __name__=="__main__":
    V=np.clip(rgb(),0,255); P=lay(V); O,p=orbits(P); h=halves(len(O)); O=O[h]; p=p[h]; n=147; yy,xx=np.mgrid[:n,:n]
    pos=np.concatenate([np.stack([np.rot90(yy,j)[p[:,0]+73,p[:,1]+73],np.rot90(xx,j)[p[:,0]+73,p[:,1]+73]],1) for j in range(4)]); a=np.concatenate([np.roll(O,-j,1) for j in range(4)])
    s,_,_=state(a[:,0],a[:,1]); print("mixed, not, cannot tell",(s==1).sum(),(s==0).sum(),(s<0).sum())
    F=np.full((n,n),-1); F[pos[:,0],pos[:,1]]=s; f=np.where(F<0,np.nan,F)
    zone=np.zeros((n,n),bool); zone[96:,14:91]=1; z=np.where(zone,f,np.nan); m=np.nanmean(z); print("zone share",m)
    for d in ((0,2),(2,0),(1,1),(1,-1),(0,4),(4,0),(2,2),(2,-2),(0,6),(6,0),(3,3),(3,-3)):
        b=np.roll(z,d,(0,1)); k=np.isfinite(z)&np.isfinite(b); print("  neighbour",d,k.sum(),"likeness %.2f"%np.corrcoef(z[k],b[k])[0,1])
    for t in (1,2,3):
        b=np.rot90(f,t); k=np.isfinite(f)&np.isfinite(b)&(f.shape[0]>0); print("state of pixel turned by",t,"| zone:",[(i,j,int((z[k]==i)[b[k]==j].sum())) for i in (0,1) for j in (0,1)])
    idx=(yy*n+xx+3)//2; k=np.isfinite(z)
    best=[]
    for q in range(2,60):
        c=np.bincount(idx[k]%q,minlength=q); g=np.bincount(idx[k]%q,z[k],minlength=q); best.append((float((((g-m*c)**2)/(m*(1-m)*np.maximum(c,1))).sum()/(q-1)),q))
    print("period of the frame number (chi2 per degree, period)",sorted(best)[::-1][:4])
    from PIL import Image
    im=np.full((n,n,3),60,np.uint8); im[F==1]=(255,220,0); im[F==0]=(0,90,255); Image.fromarray(im).resize((1029,1029),0).save("analysis/bring-unmixed/maskA.png")
