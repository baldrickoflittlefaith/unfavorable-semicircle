"Refines the best placements of a scan and scores the other halves. usage: refine.py TARGETS.npz WORLD.npz SCAN.npz OUT.npz"
import sys, math, time, numpy as np, torch
from lib import *
tf,wf,sf,out=sys.argv[1:5]; ONLY=[int(x) for x in sys.argv[5:]]; Z=np.load(tf); S=np.load(sf); W=World(wf); torch.manual_seed(1)
PROJ=("equal-area","plate","mercator","conic","orthographic","polar N","polar S"); X,Y,ny,nx=cells(8); hw=weights(ny,nx); SX=(1,-1,-1,1); SY=(1,-1,1,-1)
OTHER={1:2,2:1,3:4,4:3}
def score(proj,flip,p,T,Wt,ch,guard=True):
    "p [n,12]: lon, lat, log width, turn, 8 bends; the world is blurred for the mean width of the batch"
    x,y=bend(X[None],Y[None],p[:,4:]); u,v=turn(x*SX[flip]*p[:,2:3].exp(),y*SY[flip]*p[:,2:3].exp(),p[:,3:4]); wide=float(p[:,2].mean().exp())
    L=W.sample(W.blur(wide/nx,wide),*place(proj,p[:,0:1],p[:,1:2],u,v))[ch]; r,mu,va=corr(L,T[None],Wt[None])
    ok=(va>(.03 if ch==0 else .0008))&((mu>.1)&(mu<.9) if ch==0 else mu>0); r=r.abs() if ch==0 else r
    return torch.where(ok|(not guard),r,torch.full_like(r,-1.)),L
LIM=torch.tensor([9,1.5,9,99]+[.15]*2+[.2]*6,device=dev)        # quadratic term .2 moves the panel's end by .2*.25 = 5% of the width
def climb(c,T,Wt,ch,bent):
    p=torch.tensor([[c[1],c[2],math.log(c[4]),(c[3]%100)*5*math.pi/180]+[0]*8],device=dev,dtype=torch.float32) if len(c)==6 else c[None].clone()
    return p
def optimise(p,proj,flip,T,Wt,ch,bent,gens=10,n=192):
    best=p.clone(); b=score(proj,flip,best,T,Wt,ch)[0][0]; w=float(p[0,2].exp()); g=1.
    for k in range(gens):
        cl=max(.15,math.cos(float(best[0,1]))); st=torch.tensor([w/18/R/cl*.6,w/18/R*.6,.04,.045]+([.05]*2+[.07]*6 if bent else [0]*8),device=dev)*g
        q=best+torch.randn(n,12,device=dev)*st*(torch.rand(n,12,device=dev)<(.5 if bent else .8)); q[:,4:]=torch.maximum(torch.minimum(q[:,4:],LIM[4:]),-LIM[4:]); q[:,1]=q[:,1].clamp(-1.5,1.5); q[:,2]=q[:,2].clamp(math.log(480),math.log(21000))
        r,_=score(proj,flip,q,T,Wt,ch); m,i=r.max(0)
        if m>b: b=m; best=q[i:i+1].clone()
        else: g*=.6
        if g<.03: break
    return float(b),best
def distinct(a,k):
    keep=[]
    for c in a:
        if c[0]<=-1: break
        if all(km(c[1],c[2],d[1],d[2])>.1*c[4] or abs(math.log(c[4]/d[4]))>.12 or abs(((c[3]%100)-(d[3]%100)+18)%36-18)>2 or c[3]//100!=d[3]//100 for d in keep): keep.append(c)
        if len(keep)==k: break
    return keep
t0=time.time(); rows=[]; keys=[]
for which in ("top","europe"):
    for i,key in enumerate(S["keys"]):
        n,t,h=str(key).rsplit("|",2); t,h=int(t),int(h)
        if (which=="europe" and h) or (ONLY and t not in ONLY): continue
        T=down(Z[n+"|T"][t],ny,nx); w0=down(Z[n+"|W"][t],ny,nx); ch=int(t==3)
        rb=[]
        for c in distinct(S[which][i],12):
            pr=PROJ[int(c[5])]; fl=int(c[3]//100); s,p=optimise(climb(c,T,w0,ch,0),pr,fl,T,w0*hw[h],ch,False); rb.append((s,int(c[5]),fl,p))
        rb.sort(key=lambda a:-a[0]); bb=[]
        for s,pi_,fl,p in rb[:4]:
            s2,p2=optimise(p,PROJ[pi_],fl,T,w0*hw[h],ch,True,16,256); bb.append((s2,pi_,fl,p2))
        bb.sort(key=lambda a:-a[0])
        for kind,l in (("rigid",rb),("bent",bb)):
            if not l: rows.append([-1]*17); keys.append(f"{which}|{n}|{t}|{h}|{kind}"); continue
            s,pi_,fl,p=l[0]; o=-9.
            if h in OTHER:
                # held out: signed by the fit half (land = red or sea = red must stay the same)
                _,L=score(PROJ[pi_],fl,p,T,w0*hw[h],ch); a=corr(L,T[None],(w0*hw[h])[None])[0]; q=corr(L,T[None],(w0*hw[OTHER[h]])[None])[0]; o=float(q*torch.sign(a)) if ch==0 else float(q)
            L=score(PROJ[pi_],fl,p,T,w0*hw[h],ch)[1]; sign=float(corr(L,T[None],(w0*hw[h])[None])[0])
            rows.append([s,o,pi_,fl,sign,*p[0].tolist()]); keys.append(f"{which}|{n}|{t}|{h}|{kind}")
np.savez(out,keys=np.array(keys),rows=np.array(rows)); print(len(keys),"fits",f"{time.time()-t0:.0f} s")
