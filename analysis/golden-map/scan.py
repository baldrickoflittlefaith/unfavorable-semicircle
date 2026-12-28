"Search of the whole world. usage: scan.py TARGETS.npz WORLD.npz OUT.npz [weights: all9 or five] [names...]"
import sys, time, math, numpy as np, torch
from lib import *
tf,wf,out,mode=sys.argv[1:5]; names=sys.argv[5:]; Z=np.load(tf); names=names or [k[:-2] for k in Z.files if k.endswith("|T")]
X,Y,ny,nx=cells(16); hw=weights(ny,nx)[:9 if mode=="all9" else 5]; idx=torch.arange(ny*nx,device=dev).view(ny,nx)
flips=[idx,idx.flip(0,1),idx.flip(1),idx.flip(0)]          # as is, turned by 180, mirrored left-right, mirrored and turned by 180
cols=[]; A=[];Q=[];SIGN=[]
for n in names:
    for t in range(4):
        T=down(Z[n+"|T"][t],ny,nx); w0=down(Z[n+"|W"][t],ny,nx)
        for h,hv in enumerate(hw):
            for f,fl in enumerate(flips):
                w=(w0*hv); q=w/w.sum().clamp(min=1e-6); m=(T*q).sum(); sd=((T-m)**2*q).sum().sqrt().clamp(min=1e-3); p=fl.flatten()
                A.append(((T-m)*q/sd)[p]); Q.append(q[p]); cols.append((n,t,h,f))
A=torch.stack(A,1); nt=len(names)*4*len(hw); land_t=torch.tensor([c[1]<3 for c in cols],device=dev); QU,inv=torch.unique((torch.stack(Q,1)*1e6).round(),dim=1,return_inverse=True); QU=QU/QU.sum(0)
W=World(wf); K=48; keep=[]; eu=[]; t0=time.time(); total=0; ANG=torch.arange(36,device=dev)*5*math.pi/180
for step in range(200):
    wide=500*1.08**step
    if wide>20000: break
    m=W.blur(wide/nx,wide); big=W.blur(wide*.5,wide)
    s=wide/18; rows=np.arange(-90+math.degrees(s/R)/2,90,math.degrees(s/R)); C=[]
    for la in rows:
        n=max(1,int(round(2*math.pi*R*math.cos(math.radians(la))/s))); C+= [((k+.5*(len(C)%2))/n*2*math.pi-math.pi,math.radians(la)) for k in range(n)]
    C=torch.tensor(C,dtype=torch.float32,device=dev); fr=W.sample(big,C[None,:,0],C[None,:,1],torch.zeros(1,len(C),dtype=torch.bool,device=dev))[0,0]; C=C[(fr>.04)&(fr<.97)]
    for proj in ("equal-area","plate","mercator","conic","orthographic","polar N","polar S"):
        if wide<2000 and proj not in ("equal-area","plate"): continue
        c=C
        if proj in ("plate","mercator"): c=C[C[:,1].abs()<math.radians(75)]
        if proj=="conic": c=C[C[:,1].abs()>.17]
        if proj=="polar N": c=C[C[:,1]>-.35]
        if proj=="polar S": c=C[C[:,1]<.35]
        top=torch.full((nt,K),-1.,device=dev); arg=torch.zeros((nt,K,3),device=dev); etop=torch.full((nt,K),-1.,device=dev); earg=torch.zeros((nt,K,3),device=dev)
        for i in range(0,len(c),500):
            b=c[i:i+500]; n=len(b); lon=b[:,0].repeat_interleave(36)[:,None]; lat=b[:,1].repeat_interleave(36)[:,None]; an=ANG.repeat(n)[:,None]
            x,y=turn(X[None]*wide,Y[None]*wide,an); L=W.sample(m,*place(proj,lon,lat,x,y)); total+=4*n*36
            r=torch.empty((n*36,A.shape[1]),device=dev)
            for ch,sel in ((0,land_t),(1,~land_t)):
                l=L[ch]; mu=l@QU; va=(l*l)@QU-mu*mu; j=inv[sel]; ok=(va[:,j]>(.03 if ch==0 else .0008)); 
                if ch==0: ok&=(mu[:,j]>.1)&(mu[:,j]<.9)
                v=(l@A[:,sel])/va[:,j].clamp(min=1e-4).sqrt(); r[:,sel]=torch.where(ok,v.abs() if ch==0 else v,torch.tensor(-1.,device=dev))
            r=r.view(n*36,nt,4); up=torch.stack([an[:,0]<.55,an[:,0]>2.6],1)
            inside=(lat[:,0]>math.radians(35))&(lat[:,0]<math.radians(70))&(lon[:,0]>math.radians(-12))&(lon[:,0]<math.radians(45))
            for tp,ar,rr in ((top,arg,r),(etop,earg,None)):
                if rr is None:
                    if not(1500<=wide<=9000) or proj[:5]=="polar" or not bool(inside.any()): continue
                    rr=r[:,:,:2].masked_fill(~(up&inside[:,None])[:,None,:],-1.)
                v,f=rr.max(2); v,o=v.topk(min(K,len(v)),0); f=f.gather(0,o); new=torch.stack([b[o//36,0],b[o//36,1],(o%36+100*f).float()],-1).transpose(0,1); v=v.T
                vv=torch.cat([tp,v],1); aa=torch.cat([ar,new],1); tt,oo=vv.topk(K,1); tp.copy_(tt); ar.copy_(aa.gather(1,oo[...,None].expand(-1,-1,3)))
        pid=("equal-area","plate","mercator","conic","orthographic","polar N","polar S").index(proj)
        ex=lambda t,a: torch.cat([t[...,None],a,torch.full_like(t,wide)[...,None],torch.full_like(t,pid)[...,None]],-1).cpu().numpy().astype(np.float32)
        keep.append(ex(top,arg)); eu.append(ex(etop,earg))
    if step%8==0: print(f"{wide:.0f} km, {len(C)} centres, {total/1e6:.0f} million placements, {time.time()-t0:.0f} s",flush=True)
keep=np.concatenate(keep,1); eu=np.concatenate(eu,1)
def best(a,k=400): o=np.argsort(-a[...,0],1)[:,:k]; return np.take_along_axis(a,o[...,None],1)
np.savez(out,keys=np.array(["|".join(map(str,cols[4*i][:3])) for i in range(nt)]),top=best(keep),europe=best(eu,150),placements=total)
print(f"placements {total/1e6:.0f} million, {time.time()-t0:.0f} s, GPU memory {torch.cuda.max_memory_allocated()/1e9:.2f} GB")
