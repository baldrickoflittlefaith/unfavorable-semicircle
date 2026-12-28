"""Part 1a-1d: LOCK's quarter turn, whole   -> lock1.txt"""
import sys; sys.path[:0]=["analysis/turned-cause","analysis/turned"]
from lib import *
V={"LOCK video":video("lock"),"RELOCK video":video("relock"),"copy of 2022":copy2022()}
P=V["LOCK video"]; C=V["copy of 2022"]; k=np.isfinite(P); print("video against the copy of 2022: likeness %.4f, middle difference %.1f"%(cor(P,C),np.median(abs(P-C)[k])))
gone=~k[...,0]; y,x=np.mgrid[:N,:N]-124.5; sec=((np.arctan2(y,x)+np.pi)//(np.pi/2)).astype(int)%4; t0=np.arange(N*N).reshape(N,N)
for n,a in V.items():
    print("\n"+n,"shown",np.isfinite(a[...,0]).sum()); met=0
    for c,b in chans(a).items():
        z=less(b); q,h=np.rot90(z),np.rot90(z,2); A,B=cor(z,q),cor(z,h); e=np.hypot(err(z,q),err(z,h)); ok=B<A/3 and A-B>5*e; met+=ok*(c!="G-B")
        w=[z,q]; f=np.where(np.isfinite(z),z-np.nanmean(z),0); o=np.isfinite(z)*1.; F=lambda u,v: np.fft.irfft2(np.fft.rfft2(u,(500,500))*np.conj(np.fft.rfft2(v,(500,500))),(500,500)); fq,oq=np.rot90(f),np.rot90(o)
        M=F(f,fq)/np.sqrt(F(f*f,oq)*F(o,fq*fq)+1e-9); r=np.arange(-30,31); S=M[np.ix_(r%500,r%500)]; at=S[30,30]; S=S.copy(); S[30,30]=0; j=np.unravel_index(S.argmax(),S.shape)
        print("  %-10s quarter"%c,show(z,q),"half",show(z,h),"1b",ok,"| other moves highest %.3f at"%S.max(),(int(j[0]-30),int(j[1]-30)),"spread %.4f, times %.2f"%(S.std(),at/S.max()),"| sectors",*[show(z,q,sec==i) for i in range(4)])
    print("  1b met in",met,"of 5")
    z=less(a[...,0]-a[...,1]); q=np.rot90(z); dt=abs(t0-np.rot90(t0)); m=np.median(dt); print("  1d pairs near in time",show(z,q,dt<m),"far",show(z,q,dt>=m),"nearest tenth",show(z,q,dt<np.quantile(dt,.1)))
a=C; z=less(a[...,0]-a[...,1]); q=np.rot90(z); g2=gone|np.rot90(gone); print("\ncopy of 2022, red minus green: both pixels in the video",show(z,q,~g2),"one or both lost by the video",show(z,q,g2),"both lost",show(z,q,gone&np.rot90(gone)))
print("\n1c other pictures against LOCK (red minus green | brightness), position 0-7 (turn, +4 mirrored), at move 0")
import pictures; A=pictures.pictures()
for n,b in A.items():
    if n in("LOCK","RELOCK") or 250 not in b.shape[:2] and 249 not in b.shape[:2]: continue
    for s in range(0,b.shape[1]-N+1,250):
        w=np.full((N,N,3),np.nan); w[:b.shape[0]]=b[:N,s:s+N]; print("  ",n,"columns from",s)
        for f in (lambda u:u[...,0]-u[...,1],lambda u:u.max(2)):
            zl,zo=less(f(P)),less(f(w)); print("     ",*[show(zl,np.rot90(zo[:,::-1] if i>3 else zo,i%4)) for i in range(8)]) if np.nanstd(zo)>0 else print("      no colour")
