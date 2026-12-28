"""engine_exact.py : the network as frozen (half precision), compiled (half precision) and in full precision, on real windows of a scrambled copy: log probabilities of the true colors. Which of the two is nearer to full precision?"""
from lists import *; import engine,place
torch.cuda.set_per_process_memory_fraction(1.0*2**30/torch.cuda.get_device_properties(0).total_memory); f='analysis/straighten2/weights/net.pt'; old=getnet(f); new=getnet(f); lo=place.logp; engine.install(new); ln=place.logp; full=getnet(f).float()
O={'frozen':[],'compiled':[]}
with torch.no_grad():
    for nm in ('pieces-3','moved-2','cycle-1'):
        for W in (68,100,132):
            x,_,_=make(nm); m=len(x)//W; q=torch.as_tensor(x[:m*W],device=D).reshape(m,W,3)/127.5-1; q=torch.cat([q,torch.ones(m,W,1,device=D)],2); C=torch.cat([torch.zeros(1,(R+1)*W,4,device=D),q.reshape(1,-1,4),torch.zeros(1,(R+2)*W,4,device=D)],1)
            X=torch.cat([window(C,r,W) for r in range(1,min(m,33))]); X[:,:,R:]*=(torch.arange(len(X),device=D)%2)[:,None,None,None]      # half with the rows below, half without
            y=(q[1:len(X)+1,:,:3]+1)*127.5; y=y.round(); z=torch.zeros_like(y); v=torch.ones(y.shape[:2],device=D); k=torch.zeros(y.shape[:2],dtype=torch.long,device=D); y1=torch.roll(y,1,1); y2=torch.roll(y,2,1)
            r_=logp(full.h(full.ctx(X)+full.left(y1,v,y2,v,k)),y).double()
            with torch.autocast('cuda',dtype=torch.bfloat16): a=lo(old.params(old.ctx(X),old.left(y1,v,y2,v,k)),y).double(); b=ln(new.params(new.ctx(X),new.left(y1,v,y2,v,k)),y).double()
            O['frozen'].append((a-r_).flatten()); O['compiled'].append((b-r_).flatten())
for n,d in O.items(): d=torch.cat(d); print(f'{n}: {len(d)} colors, against full precision: mean {d.mean():+.5f}, spread {d.std():.5f}, largest {d.abs().max():.3f} nats')
