"The Europe window against the same window at other places. usage: europe_null.py SHAPES.npz WORLDFOLDER OUT.npz N_invented N_earth [draws]"
import sys, math, glob, time, numpy as np, torch
D0=sys.argv; TF,WD,OUT=D0[1:4]; NI,NE=int(D0[4]),int(D0[5])
src=open("analysis/golden-map/refine.py").read(); a=src.index("OTHER="); b=src.index("t0=time.time()")
from lib import *
PROJ=("equal-area","plate","mercator","conic","orthographic"); X,Y,ny,nx=cells(8); hw=weights(ny,nx); SX=(1,-1,-1,1); SY=(1,-1,1,-1); W=None; ONLY=[]
exec(src[a:b])
X2,Y2,n2,m2=cells(16); hw2=weights(n2,m2)[:5]; r=math.radians
def rotated(base,M):
    "the world turned so that M maps Europe's place onto the wanted place"
    w=World.__new__(World); w.h,w.w=base.h,base.w; w.c={}; w.r={}; la=pi/2-(torch.arange(w.h,device=dev)+.5)*pi/w.h; lo=(torch.arange(w.w,device=dev)+.5)*2*pi/w.w-pi; la,lo=la[:,None].expand(w.h,w.w),lo[None].expand(w.h,w.w)
    v=torch.stack([la.cos()*lo.cos(),la.cos()*lo.sin(),la.sin()]); u=torch.tensordot(M,v,1); l2,b2=torch.atan2(u[1],u[0]),torch.asin(u[2].clamp(-1,1)); m=base.r["land"][None,None]; m=torch.cat([m[...,-2:],m,m[...,:2]],-1)
    g=torch.stack([((l2/(2*pi)+.5)*w.w+2)/(w.w+4)*2-1,(.5-b2/pi)*2-1],-1); q=F.grid_sample(m,g[None],mode="bilinear",padding_mode="border",align_corners=False)[0,0]; w.r={"land":q,"lines":q,"lines110":q}; return w
def share(w):
    y0,y1=int((90-70)*10),int((90-35)*10); x0,x1=int(168*10),int(225*10); c=torch.cos(pi/2-(torch.arange(y0,y1,device=dev)+.5)*pi/w.h)[:,None]; return float((w.r["land"][y0:y1,x0:x1]*c).sum()/(c.sum()*(x1-x0)))
def window(w,Z,name="PANEL"):
    global W; W=w; out=np.full((3,2,2),-1.); cand=[[] for _ in range(15)]; P=[]
    Ts=[(down(Z[name+"|T"][t],n2,m2),down(Z[name+"|W"][t],n2,m2)*hh) for t in range(3) for hh in hw2]
    for step in range(60):
        wide=500*1.08**step
        if not 1500<=wide<=9000: continue
        s=wide/18; C=[(lo,la) for la in np.arange(r(35)+s/R/2*0,r(70),s/R) for lo in np.arange(r(-12),r(45),s/R/math.cos(la))]; C=torch.tensor(C,dtype=torch.float32,device=dev); A=torch.arange(-6,7,device=dev)*5*pi/180; lon,lat=C[:,0].repeat_interleave(13)[:,None],C[:,1].repeat_interleave(13)[:,None]; an=A.repeat(len(C))[:,None]
        m=w.blur(wide/m2,wide); x,y=turn(X2[None]*wide,Y2[None]*wide,an)
        for pi_,pr in enumerate(PROJ):
            if wide<2000 and pi_>1: continue
            L=torch.cat([w.sample(m,*place(pr,lon[i:i+8000],lat[i:i+8000],x[i:i+8000],y[i:i+8000]))[0] for i in range(0,len(x),8000)])
            for j,(T,Wt) in enumerate(Ts):
                q,mu,va=corr(L,T[None],Wt[None]); q=torch.where((va>.03)&(mu>.1)&(mu<.9),q.abs(),torch.full_like(q,-1.)); v,o=q.topk(min(48,len(q))); cand[j].append(torch.stack([v,lon[o,0],lat[o,0],(an[o,0]*180/pi/5).round(),torch.full_like(v,wide),torch.full_like(v,pi_)],1).cpu().numpy())
    fits_={}
    for j in range(15):
        t,h=divmod(j,5); c=np.concatenate(cand[j]); c=c[np.argsort(-c[:,0])][:150]; T=down(Z[name+"|T"][t],ny,nx); w0=down(Z[name+"|W"][t],ny,nx); Wf=w0*hw[h]; rb=[]
        c[:,3]=c[:,3]%100          # turns below zero kept as 94..99 for the shared code
        for e in distinct(c,12):
            p=torch.tensor([[e[1],e[2],math.log(e[4]),(e[3] if e[3]<50 else e[3]-100)*5*pi/180]+[0]*8],device=dev,dtype=torch.float32); s,p=optimise(p,PROJ[int(e[5])],0,T,Wf,0,False); rb.append((s,int(e[5]),p))
        rb.sort(key=lambda q:-q[0]); bb=[(*optimise(p,PROJ[k],0,T,Wf,0,True,16,256),k) for _,k,p in rb[:4]]; bb=sorted([(s,k,p) for s,p,k in bb],key=lambda q:-q[0])
        for kind,l in enumerate((rb,bb)):
            if not l: continue
            s,k,p=l[0]; fits_[t,h,kind]=(s,k,p.cpu().numpy())
            if h==0: out[t,kind,0]=s
            else:
                _,L=score(PROJ[k],0,p,T,Wf,0); sg=torch.sign(corr(L,T[None],Wf[None])[0]); o=float(corr(L,T[None],(w0*hw[OTHER[h]])[None])[0]*sg); out[t,kind,1]=(0 if out[t,kind,1]==-1 else out[t,kind,1])+max(o,-1)/4
    return out,fits_
def randrot(rng):
    q=np.linalg.qr(rng.normal(size=(3,3)))[0]; q*=np.sign(np.linalg.det(q)); return q
if __name__=="__main__":
    Z=np.load(TF); rng=np.random.default_rng(21); torch.manual_seed(2); E=World(WD+"/earth.npz"); s0=share(E); e,f=window(E,Z); print("Europe land share",round(s0,3)); print(e.round(3).tolist(),flush=True); res=[]; kind=[]; t0=time.time()
    c=lambda lo,la: np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]); mid=c(r(16.5),r(53)); base=[World(p) for p in sorted(glob.glob(WD+"/w*.npz"))]
    while len(res)<NI+NE:
        inv=len(res)<NI; b=base[rng.integers(len(base))] if inv else E; M=randrot(rng)
        if not inv and R*math.acos(np.clip(mid@(M@mid),-1,1))<3500: continue
        w=rotated(b,torch.tensor(M,dtype=torch.float32,device=dev))
        if abs(share(w)-s0)>.15: continue
        res.append(window(w,Z)[0]); kind.append(inv)
        if len(res)%20==0: print(len(res),f"{time.time()-t0:.0f} s",flush=True)
    N=np.array(res); K=np.array(kind); np.savez(OUT,europe=e,null=N,invented=K,**{"fit"+"_".join(map(str,k)):np.r_[v[0],v[1],v[2][0]] for k,v in f.items()})
    allv=np.concatenate([e[None],N]).reshape(len(N)+1,-1); rk=np.array([[(allv[:,j]>=allv[i,j]).mean() for j in range(12)] for i in range(len(allv))]); best=rk.min(1)
    for nm,m in (("invented",K),("real Earth elsewhere",~K),("both",K|~K)):
        q=N[m]; print(nm,len(q)); [print("  ","ABC"[t],("rigid","bent")[k],("whole","held out")[s],f"Europe {e[t,k,s]:.3f} median {np.median(q[:,t,k,s]):.3f} highest {q[:,t,k,s].max():.3f}, as good {np.mean(q[:,t,k,s]>=e[t,k,s]):.1%}") for t in range(3) for k in range(2) for s in range(2)]
        print("   best rank as good as Europe's:",f"{(1+np.sum(best[1:][m]<=best[0]))/(1+m.sum()):.3f}")
