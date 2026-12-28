"""Addition E: every flat picture over itself at every move, brightness and red minus green   -> all.tsv"""
import sys; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
import numpy as np, pictures, scipy.fft as F; from scipy.ndimage import gaussian_filter as G; from lib import lay, rgb
A=pictures.pictures(); A["BRING"]=lay(np.clip(rgb(),0,255)); out=open("analysis/bring-unmixed/all.tsv","w")
print("picture","values","found","a","b","c","height","likeness","mirrored","turn","move","likeness one pixel off","quarters","next height","next",sep="\t",file=out)
skip=("GOLDEN whole","averaged","CRIMP","UPRIGHT","LANYARD","STRAND")
def less(b): ok=np.isfinite(b); f=np.where(ok,b,0); return np.where(ok,b-G(f,4)/np.maximum(G(ok.astype(float),4),1e-3),0),ok.astype(float)
def corr(p,pk,q,qk,d,sel=None):
    h,w=p.shape; H,W=q.shape; dy,dx=d; y0,y1=max(0,dy),min(h,H+dy); x0,x1=max(0,dx),min(w,W+dx); u=(slice(y0,y1),slice(x0,x1)); v=(slice(y0-dy,y1-dy),slice(x0-dx,x1-dx)); k=(pk[u]*qk[v]>0); k=k if sel is None else k&sel[u]; a,b=p[u][k],q[v][k]; return (float(np.corrcoef(a,b)[0,1]),int(k.sum())) if k.sum()>50 and a.std()*b.std()>0 else (0.,int(k.sum()))
for n,a in A.items():
    if any(s in n for s in skip) or min(a.shape[:2])<60: continue
    a=a.astype(float)
    if n=="SECOND": h,w=a.shape[0]//4*4,a.shape[1]//4*4; import warnings; warnings.simplefilter("ignore"); a=np.nanmean(a[:h,:w].reshape(h//4,4,w//4,4,3),(1,3))
    for nm,b in (("brightness",a.max(2)),("red - green",a[...,0]-a[...,1])):
        z,k=less(b); z=np.where(k>0,z-z[k>0].mean(),0); sd=z[k>0].std(); h,w=z.shape
        if sd<.3: print(n,nm,"no colour" if nm!="brightness" else "flat",sep="\t",file=out); continue
        m=F.next_fast_len(h+max(h,w)); m2=F.next_fast_len(w+max(h,w)); fz,fk=F.rfft2(z,(m,m2)),F.rfft2(k,(m,m2)); C=[]; T={}
        for mi in (0,1):
            for t in range(4):
                g=lambda v:np.rot90(v[:,::-1] if mi else v,t); q,qk=g(z),g(k); T[mi,t]=(q,qk); c=F.irfft2(fz*np.conj(F.rfft2(q,(m,m2))),(m,m2)); N=F.irfft2(fk*np.conj(F.rfft2(qk,(m,m2))),(m,m2)); u=c/np.sqrt(np.maximum(N,1))/sd**2; u[N<.2*k.sum()]=-99
                e0=np.minimum(np.arange(m),m-np.arange(m))[:,None]; e1=np.minimum(np.arange(m2),m2-np.arange(m2))[None]
                if (mi,t)==(0,0): u[np.maximum(e0,e1)<10]=-99
                for _ in range(4):
                    i=int(u.argmax()); dy,dx=divmod(i,m2); H=float(u.flat[i]); C.append((H,mi,t,((dy+m//2)%m-m//2,(dx+m2//2)%m2-m2//2))); yy=(np.arange(m)-dy)%m; xx=(np.arange(m2)-dx)%m2; u[np.ix_(np.minimum(yy,m-yy)<=3,np.minimum(xx,m2-xx)<=3)]=-99
        C.sort(reverse=True); H,mi,t,d=C[0]; inv=(mi,(-t)%4) if not mi else None
        rest=[c for c in C[1:] if not (not mi and (c[1],c[2])==inv and abs(c[0]-H)<.02*H) and not ((mi,t)==(0,0) and all((c[3][i]-s*d[i])%[h,w][i] in (0,1,[h,w][i]-1) for i in (0,1) for s in (1,)) ) and not ((mi,t)==(0,0) and all((c[3][i]+d[i])%[h,w][i] in (0,1,[h,w][i]-1) for i in (0,1)))]
        q,qk=T[mi,t]; L,N=corr(z,k,q,qk,d); off=max(corr(z,k,q,qk,(d[0]+i,d[1]+j))[0] for i,j in ((0,1),(1,0),(0,-1),(-1,0))); Y,Xx=np.mgrid[:h,:w]
        qs=[corr(z,k,q,qk,d,(Y>=h/2)*2+(Xx>=w/2)==i) for i in range(4)]; A1=H>=6 and H>=1.25*rest[0][0]; B1=off<=.5*L; C1=all(l>=2/max(1,c)**.5 for l,c in qs)
        print(n,nm,"YES" if A1 and B1 and C1 else "no",A1,B1,C1,round(H,1),round(L,3),mi,90*t,d,round(off,3),[round(l,3) for l,_ in qs],round(rest[0][0],1),rest[0][1:],sep="\t",file=out,flush=True)
