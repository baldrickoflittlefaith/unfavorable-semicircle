"Europe seen at a slant. usage: tilt.py SHAPES.npz WORLDFOLDER OUTFOLDER controls|europe|windows [N_invented N_earth]"
import sys, math, glob, json, os, time, numpy as np, torch
A=sys.argv; sys.argv=["x",A[1],A[2],"-","0","0"]; from europe_null import rotated, randrot, corr, cells, down, weights, World, dev, R, pi, km
sys.argv=A; r=math.radians; MID=(r(5),r(47)); OTHER={1:2,2:1,3:4,4:3}
def view(p,X,Y,flat):
    "p [n,7]: lon, lat, log width, direction of view (from north, clockwise), tilt, turn of the picture, log distance in widths; X, Y panel cells in widths. Returns lon, lat, miss"
    lo,la,wd,az,ti,ro,H=p[:,:1],p[:,1:2],p[:,2:3].exp(),p[:,3:4],p[:,4:5],p[:,5:6],p[:,6:7].exp()
    x,y=(X*torch.cos(ro)-Y*torch.sin(ro))*wd,(X*torch.sin(ro)+Y*torch.cos(ro))*wd; H=H*wd; ct,st=torch.cos(ti),torch.sin(ti)
    # local axes: a = to the right, f = forward along the ground, u = up. Camera at -H sin(tilt) f + H cos(tilt) u; the panel point is x a + y (cos f + sin u)
    cf,cu=-H*st,H*ct; dx,df,du=x,y*ct-cf,y*st-cu
    if flat: k=-cu/du; bad=(du>-1e-3*H)|(k>30); k=torch.where(bad,torch.ones_like(k),k); a,f,u=k*dx,cf+k*df,torch.zeros_like(dx)
    else:
        q=dx*dx+df*df+du*du; b=cf*df+(cu+R)*du; c=cf*cf+(cu+R)**2-R*R; D=b*b-q*c; bad=(D<0)|(b>0); k=(-b-D.clamp(min=0).sqrt())/q; a,f,u=k*dx,cf+k*df,cu+k*du
    e,n=a*torch.cos(az)+f*torch.sin(az),-a*torch.sin(az)+f*torch.cos(az); s,c=torch.sin(la),torch.cos(la)
    if flat: la2=torch.atan(torch.sinh(torch.asinh(s/c)+n/R/c)); lo2=lo+e/R/c; bad=bad|(la2.abs()>1.48)|((lo2-lo).abs()>pi); return lo2,la2,bad
    U=(R+u)/R; n,e=n/R,e/R; z=U*s+n*c; h=U*c-n*s; return lo+torch.atan2(e,h),torch.asin(z.clamp(-1,1)),bad
X,Y,ny,nx=cells(8); X2,Y2,n2,m2=cells(16); hw=weights(ny,nx)[:5]; hw2=weights(n2,m2)[:5]
def rate(w,p,T,Wt,flat,XY=(X,Y),n=nx):
    wide=float(p[:,2].mean().exp()); L=w.sample(w.blur(wide/n,wide),*view(p,XY[0][None],XY[1][None],flat))[0]; q,mu,va=corr(L,T[None],Wt[None])
    far=torch.arccos((torch.sin(p[:,1])*math.sin(MID[1])+torch.cos(p[:,1])*math.cos(MID[1])*torch.cos(p[:,0]-MID[0])).clamp(-1,1))*R
    ok=(va>.03)&(mu>.1)&(mu<.9)&(far<1200)&(p[:,2]>math.log(1500))&(p[:,2]<math.log(9000)); return torch.where(ok,q.abs(),torch.full_like(q,-1.)),L
def climb(w,p,T,Wt,flat,gens=16,n=192):
    best=p[None].clone(); b=rate(w,best,T,Wt,flat)[0][0]; g=1.
    for _ in range(gens):
        wd=float(best[0,2].exp()); st=torch.tensor([wd/18/R/math.cos(float(best[0,1]))*.8,wd/18/R*.8,.05,.1,.12,.06,.25],device=dev)*g
        q=best+torch.randn(n,7,device=dev)*st*(torch.rand(n,7,device=dev)<.6); q[:,4]=q[:,4].abs().clamp(max=r(70)); q[:,5]=q[:,5].clamp(-r(30),r(30)); q[:,6]=q[:,6].clamp(math.log(.7),math.log(8))
        v=rate(w,q,T,Wt,flat)[0]; m,i=v.max(0)
        if m>b: b=m; best=q[i:i+1].clone()
        else: g*=.65
        if g<.04: break
    return float(b),best[0]
def starts(w,T2,W2):
    "coarse search, the same grid for every window; keeps 64 of each width and surface for every weight set"
    keep=[[] for _ in W2]; total=0; A2=torch.stack([(T2-(T2*q).sum()/q.sum())*q/q.sum()/(((T2-(T2*q).sum()/q.sum())**2*q).sum()/q.sum()).sqrt() for q in W2],1); Q=torch.stack([q/q.sum() for q in W2],1)
    V=[(a,t,o,d) for t,na in ((0,24),(25,24),(45,24),(62,24)) for a in np.arange(na)*2*pi/na for o in ((0,) if t==0 else (-20,0,20)) for d in ((3,) if t==0 else (1,3.5))]
    V=torch.tensor([(a,r(t),r(o),math.log(d)) for a,t,o,d in V],dtype=torch.float32,device=dev)
    for wide in 1500*1.11**np.arange(18):
        if wide>9000: break
        s=wide/14; C=[(lo,la) for la in np.arange(MID[1]-1200/R,MID[1]+1200/R+1e-6,s/R) for lo in np.arange(MID[0]-1200/R/math.cos(la),MID[0]+1200/R/math.cos(la)+1e-6,s/R/math.cos(la)) if km(lo,la,*MID)<1200]
        C=torch.tensor(C,dtype=torch.float32,device=dev); P=torch.cat([C.repeat_interleave(len(V),0),torch.full((len(C)*len(V),1),math.log(wide),device=dev),V.repeat(len(C),1)],1); m=w.blur(wide/m2,wide)
        for flat in (0,1):
            for j in range(len(W2)): keep[j].append([])
            for i in range(0,len(P),4000):
                q=P[i:i+4000]; L=w.sample(m,*view(q,X2[None],Y2[None],flat))[0]; mu=L@Q; va=(L*L)@Q-mu*mu; v=((L@A2)/va.clamp(min=1e-4).sqrt()).abs(); v=torch.where((va>.03)&(mu>.1)&(mu<.9),v,torch.full_like(v,-1.)); total+=len(q); t,o=v.topk(min(64,len(q)),0)
                for j in range(len(W2)): keep[j][-1].append(torch.cat([t[:,j:j+1],torch.full_like(t[:,j:j+1],flat),q[o[:,j]]],1))
            for j in range(len(W2)): z=torch.cat(keep[j][-1]); keep[j][-1]=z[z[:,0].topk(min(64,len(z)))[1]]
    return [torch.cat(k) for k in keep],total
def pick(c,k=14):
    c=c[c[:,0].argsort(descending=True)].cpu().numpy(); o=[]
    for a in c:
        if all(a[1]!=b[1] or km(a[2],a[3],b[2],b[3])>.1*math.exp(a[4]) or abs(a[4]-b[4])>.15 or abs((a[5]-b[5]+pi)%(2*pi)-pi)>.4 or abs(a[6]-b[6])>.3 for b in o): o.append(a)
        if len(o)==k: break
    return o
def study(w,T0,W0):
    T=down(T0,ny,nx); w0=down(W0,ny,nx); K,total=starts(w,down(T0,n2,m2),[down(W0,n2,m2)*h for h in hw2]); held=[]; fit=None; halves=[]
    for h in range(5):
        P=pick(K[h])
        for rep in range(1 if h==0 else 2):
            b=max(((*climb(w,torch.tensor(a[2:],device=dev),T,w0*hw[h],int(a[1])),int(a[1])) for a in P),key=lambda q:q[0],default=None)
            if b is None: held.append(0.); continue
            if h==0: fit=b
            else:
                L=rate(w,b[1][None],T,w0*hw[h],b[2])[1]; sg=torch.sign(corr(L,T[None],(w0*hw[h])[None])[0]); held.append(float(corr(L,T[None],(w0*hw[OTHER[h]])[None])[0]*sg)); halves.append((h,b))
    L=rate(w,fit[1][None],T,w0,fit[2])[1]; return fit[0],float(np.mean(held)),fit,float(corr(L,T[None],w0[None])[0]),held,total,halves
def disc(w):
    la=(pi/2-(torch.arange(w.h,device=dev)+.5)*pi/w.h)[:,None]; lo=((torch.arange(w.w,device=dev)+.5)*2*pi/w.w-pi)[None]; m=(torch.sin(la)*math.sin(MID[1])+torch.cos(la)*math.cos(MID[1])*torch.cos(lo-MID[0]))>math.cos(1800/R); c=torch.cos(la)*m; return float((w.r["land"]*c).sum()/c.sum())
def words(f): p=f[1].tolist(); return f"middle {math.degrees(p[1]):.1f} N {math.degrees(p[0]):.1f} E, {math.exp(p[2]):.0f} km wide, looking towards {math.degrees(p[3])%360:.0f} degrees, tilt {math.degrees(p[4]):.0f}, picture turned {math.degrees(p[5]):.0f}, distance {math.exp(p[6]):.1f} widths, {'table' if f[2] else 'globe'}"
if __name__=="__main__":
    D,mode=A[3],A[4]; Z=np.load(A[1]); T0,W0=Z["PANEL|T"][0],Z["PANEL|W"][0]; torch.manual_seed(5); t0=time.time(); E=World(A[2]+"/earth.npz")
    if mode=="europe":
        s=study(E,T0,W0); print("GPU %.2f GB"%(torch.cuda.max_memory_allocated()/1e9)); print("Europe: whole %.3f, held out %.3f"%s[:2],[round(v,2) for v in s[4]],"sign",round(s[3],3)); print(words(s[2]),"| placings",s[5],"| land share",round(disc(E),3),f"{time.time()-t0:.0f} s"); [print("  half",h,round(b[0],3),words(b)) for h,b in s[6]]
        json.dump(dict(whole=s[0],held=s[1],flat=s[2][2],p=s[2][1].tolist()),open(D+"/europe-tilt.json","w"))
    if mode=="controls":
        import shapes as S
        P=S.P["PANEL"]; red=(P[...,0]>64)&(P[...,1]<64)&(P[...,2]<64); X1,Y1,n1,m1=cells(1); rng=np.random.default_rng(41); got=[]
        for k in range(10):
            while True:
                lo,la=MID[0]+rng.uniform(-1,1)*600/R/math.cos(MID[1]),MID[1]+rng.uniform(-1,1)*600/R
                if km(lo,la,*MID)<600: break
            p=torch.tensor([[lo,la,math.log(rng.uniform(1500,3500)),rng.uniform(0,2*pi),r(rng.uniform(20,65)),r(rng.uniform(-20,20)),math.log(rng.uniform(1,4))]],device=dev,dtype=torch.float32); fl=k%2; wd=float(p[0,2].exp())
            L=E.sample(E.blur(12.,wd),*view(p,X1[None],Y1[None],fl))[0].view(n1,m1).cpu().numpy(); d=rng.random((n1,m1)); m=np.where(L>.5,d<.1,d<.0013); q=P.copy(); q[red]=0; q[m&(q.max(-1)<=64)]=(128,0,0); t=S.targets(q,True)[0][0]
            s=study(E,t[0].astype(np.float32),t[1].astype(np.float32)); a,b,_1=view(p,X[None],Y[None],fl); c,e,_2=view(s[2][1][None],X[None],Y[None],s[2][2]); g=~(_1|_2).cpu().numpy(); err=float(np.median(km(*(v.cpu().numpy()[g] for v in (a,b,c,e)))))/wd
            got.append((s[0],s[1],err<.1)); print(f"ours {k}: land {np.mean(L>.5):.2f}; whole {s[0]:.3f}, held out {s[1]:.3f}, off by {err:.1%} of the width, {'found' if err<.1 else 'NOT found'} | true: {words((0,p[0],fl))}",flush=True)
        print("found",sum(g[2] for g in got),"of 10; lowest whole %.3f, lowest held out %.3f"%(min(g[0] for g in got),min(g[1] for g in got)),f"{time.time()-t0:.0f} s")
    if mode=="windows":
        NI,NE=int(A[5]),int(A[6]); rng=np.random.default_rng(22); s0=disc(E); base=[World(p) for p in sorted(glob.glob(A[2]+"/w*.npz"))]; res=[]; c=np.array([math.cos(MID[1])*math.cos(MID[0]),math.cos(MID[1])*math.sin(MID[0]),math.sin(MID[1])]); f=D+"/tilt-windows.txt"
        while len(res)<NI+NE:
            inv=len(res)<NI; b=base[rng.integers(len(base))] if inv else E; M=randrot(rng)
            if not inv and R*math.acos(np.clip(c@(M@c),-1,1))<3500: continue
            w=rotated(b,torch.tensor(M,dtype=torch.float32,device=dev))
            if abs(disc(w)-s0)>.15: continue
            s=study(w,T0,W0); res.append(s[:2]); print("invented" if inv else "earth",round(s[0],4),round(s[1],4),flush=True)
        print(f"{time.time()-t0:.0f} s, GPU {torch.cuda.max_memory_allocated()/1e9:.2f} GB")
