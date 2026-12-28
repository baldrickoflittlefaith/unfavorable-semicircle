"""Trains the picture model. train.py MINUTES OUT [START]. Public-domain pictures (training part only) and drawings; none from this project. Degraded in the same ways as the known cases."""
import sys,os,time,numpy as np; sys.path.insert(0,'analysis/straighten2')
from cases import pd12m,T2
from net import *
from PIL import Image
D='cuda'; torch.manual_seed(1); rng=np.random.default_rng(1); torch.set_float32_matmul_precision('high')
def bank(fs): return [torch.from_numpy(np.asarray(Image.open(f).convert('RGB')).copy()).permute(2,0,1) for f in fs]
more=[T2+'/pics2/'+f for f in sorted(os.listdir(T2+'/pics2'))]; dr=[T2+'/drawn/'+f for f in sorted(os.listdir(T2+'/drawn'))]; PH=[v.to(D) for v in bank(pd12m('train')+more)]; DR=[v.to(D) for v in bank(dr)]; VA=[v.to(D) for v in bank(pd12m('design'))]; print(len(PH),'pictures,',len(DR),'drawings',flush=True)
H=2*R+4         # rows cut out; the judged row is number R+1
def strip(src,W,r):
    """H+1 rows of a picture W wide, cut at a random scale, as BOX, nearest or smooth reduction"""
    im=src[r.integers(len(src))]; _,h,w=im.shape; w0=int(np.clip(w*r.uniform(.45,1),32,w)); s=w0/W; h0=int((H+1)*s)+2
    if h0>=h: h0=h-1; 
    a=r.integers(0,w-w0+1); b=r.integers(0,h-h0+1); c=im[:,b:b+h0,a:a+w0][None].float(); u=r.random()
    o=F.interpolate(c,(H+1,W),mode='area') if u<.6 else F.interpolate(c,(H+1,W),mode='nearest') if u<.8 else F.interpolate(c,(H+1,W),mode='bilinear',antialias=True)
    o=o.flip(3) if r.random()<.5 else o; return o.flip(2)[0] if r.random()<.35 else o[0]
def colours(x):
    """x: B,3,H,W. random contrast, saturation, inversion, channel order, noise; clipped, whole numbers"""
    B=len(x); u=lambda a,b:torch.empty(B,1,1,1,device=D).uniform_(a,b); on=lambda p:(torch.rand(B,1,1,1,device=D)<p).float()
    g=x.mean(1,keepdim=True); x=g+(x-g)*torch.exp(on(.6)*u(-1.5,1.3)); m=x.mean((1,2,3),keepdim=True); x=m+(x-m)*torch.exp(on(.6)*u(-.7,1.3))+on(.5)*u(-60,60); v=on(.4); x=v*(255-x)+(1-v)*x
    p=torch.stack([torch.randperm(3,device=D) for _ in range(B)]); x=torch.gather(x,1,p[:,:,None,None].expand_as(x)); t=on(.3)*torch.empty(B,3,1,1,device=D).uniform_(-60,60); x=x+t
    return (x+torch.randn_like(x)*on(.7)*torch.exp(u(-1,2.7))).clamp(0,255).round()
def batch(B,W,src,r):
    x=colours(torch.stack([strip(src(r),W,r) for _ in range(B)])); L=(H+1)*W; x=x.flatten(2); ph=torch.randint(0,W,(B,),device=D)      # line, begun at a random column
    ix=(torch.arange(H*W,device=D)[None]+ph[:,None]); x=torch.gather(x,2,ix[:,None].expand(-1,3,-1)); N=H*W
    base=torch.where(torch.rand(B,1,device=D)<.5,torch.rand(B,1,device=D)*.6,torch.rand(B,1,device=D)*.15); f=F.interpolate(torch.randn(B,1,H//2+2,device=D),N,mode='linear')[:,0]*torch.rand(B,1,device=D); od=base/(1-base)*torch.exp(f)*torch.rand(B,1,device=D).mul(0).add(1); held=torch.rand(B,N,device=D)>od/(1+od)
    # order: some videos come late by a delay, all by a little; the k-th held place gets the k-th video in time
    s=torch.arange(N,device=D)[None].float().expand(B,-1)*(1); cnt=held.float().cumsum(1); q=torch.rand(B,1,device=D)**2*.55; q=q*(torch.rand(B,1,device=D)>.15); sc=torch.exp(torch.empty(B,1,device=D).uniform_(-.7,2)); late=(torch.rand(B,N,device=D)<q)*sc*torch.empty(B,N,device=D).exponential_(1.)
    t=cnt+late+(q>0)*.35*torch.rand(B,1,device=D)*torch.randn(B,N,device=D); t=torch.where(held,t,torch.full_like(t,1e9)); o=torch.argsort(t,1); pl=torch.argsort(torch.where(held,s,s+1e9),1)      # o: videos in time order; pl: held places in order
    y=torch.gather(x,2,o[:,None].expand(-1,3,-1)); c=torch.zeros_like(x); c.scatter_(2,pl[:,None].expand(-1,3,-1),y); m=held.float()           # colour at each held place
    hid=(torch.rand(B,N,device=D)<.25*torch.rand(B,1,device=D)*(torch.rand(B,1,device=D)<.4)); m=m*(~hid); c=c*m[:,None]
    # the judged row and what stands around it
    r0=R+1; pos=torch.arange(-M,W+M,device=D); rows=[k for k in range(-R,R+1) if k]; I=torch.stack([r0*W+k*W+pos for k in rows]); cx=c[:,:,I]/127.5-1; mx=m[:,I]
    up=torch.randint(0,R+1,(B,),device=D); up=torch.where(torch.rand(B,device=D)<.7,R,up); dn=torch.randint(0,R+1,(B,),device=D); w=torch.rand(B,device=D); dn=torch.where(w<.5,0,torch.where(w<.85,R,dn))
    k=torch.tensor(rows,device=D); see=torch.where(k[None]<0,-k[None]<=up[:,None],k[None]<=dn[:,None]).float()[:,:,None]; own=(I>=r0*W)&(I<r0*W+W); mx=mx*see*(~own)[None]     # beyond the ends lie parts of this very row: hidden
    X=torch.cat([cx*mx[:,None],mx[:,None]],1)
    # the videos before, in this row
    p=r0*W+torch.arange(W,device=D); run=torch.arange(N,device=D)[None].expand(B,-1).float(); last=torch.cummax(torch.where(held,run,torch.full_like(run,-1)),1)[0].long(); l1=last[:,p-1].clamp_min(0); l2=last.gather(1,(l1-1).clamp_min(0)).clamp_min(0); g=lambda l:(torch.gather(c,2,l[:,None].expand(-1,3,-1)).transpose(1,2),torch.gather(m,1,l)); y1,v1=g(l1); y2,v2=g(l2); kk=(p[None]-l1-1).clamp(0,KC-1)
    return X,y1,v1,y2,v2,kk,c[:,:,p].transpose(1,2),m[:,p]
def loss(net,b):
    X,y1,v1,y2,v2,k,y,m=b; h=net.ctx(X); q=net.params(h,net.left(y1,v1,y2,v2,k)); return -(logp(q,y)*m).sum()/m.sum()
if __name__=='__main__':
    mins,out=float(sys.argv[1]),sys.argv[2]; K_=Net2 if 'big' in out else Net; net=K_().to(D); ema=K_().to(D)
    if len(sys.argv)>3: net.load_state_dict(torch.load(sys.argv[3])['ema'])
    ema.load_state_dict(net.state_dict()); opt=torch.optim.AdamW(net.parameters(),1e-3,weight_decay=.02,betas=(.9,.98)); src=lambda r:PH if r.random()<.75 else DR; print(sum(p.numel() for p in net.parameters())/1e6,'M weights')
    vr=np.random.default_rng(5); torch.manual_seed(5); V=[batch(32,W,lambda r:VA,vr) for W in (60,80,100,100)]; torch.manual_seed(2); t0=time.time(); n=0; a=[]
    while (t:=(time.time()-t0)/60)<mins:
        lr=1e-3*min(1,n/300)*(.5+.5*np.cos(np.pi*min(1,t/mins)))+1e-6
        for g in opt.param_groups: g['lr']=lr
        try:
            b=batch(48,int(rng.integers(25,150)),src,rng)
            with torch.autocast('cuda',dtype=torch.bfloat16): l=loss(net,b)
            opt.zero_grad(set_to_none=True); l.backward(); nn.utils.clip_grad_norm_(net.parameters(),1.); opt.step()
        except torch.OutOfMemoryError: b=l=None; opt.zero_grad(set_to_none=True); torch.cuda.empty_cache(); t0+=10; time.sleep(10); continue       # the card is shared: wait, the pause is not counted
        a.append(l.detach()); n+=1; d=min(.999,n/(n+100))
        with torch.no_grad(): torch._foreach_lerp_(list(ema.parameters()),list(net.parameters()),1-d)
        if n%500==0:
          try:
            with torch.no_grad(),torch.autocast('cuda',dtype=torch.bfloat16): v=[loss(ema,b).item() for b in V]
            print(f'{t:.1f} min, step {n}: training {torch.stack(a).mean():.3f}, design pictures {np.mean(v):.3f} nats a pixel; {torch.cuda.max_memory_allocated()/1e9:.1f} GB',flush=True); a=[]; torch.save({'net':net.state_dict(),'ema':ema.state_dict(),'step':n},out)
          except torch.OutOfMemoryError: torch.cuda.empty_cache()
