"""The picture model. For every place of a row, given the pixels around it in the rows above and below (its own row is hidden), and the two videos before it with the number of empty places between,
the network states the probability of each colour. Rows are read as one endless line, so the cut between columns is unknown to it. It draws nothing; it only judges where a real colour is probable."""
import torch,torch.nn as nn,torch.nn.functional as F
R=6; M=12; KC=4; MX=8        # rows looked at above and below; columns beyond the ends; classes of gap 0,1,2,3+; parts of the mixture
class Net(nn.Module):
    def __init__(s,c=32,w=256,L=6,h=192):
        super().__init__(); s.a=nn.Conv2d(4,c,(1,3),padding=(0,1)); s.b=nn.Conv2d(c,c,(1,3),padding=(0,1)); s.c=nn.Conv1d(2*R*c,w,1)
        s.r=nn.ModuleList([nn.ModuleList([nn.Conv1d(w,w,5,padding=2*(1+i%3),dilation=1+i%3),nn.Conv1d(w,w,1),nn.GroupNorm(8,w)]) for i in range(L)]); s.o=nn.Conv1d(w,h,1)
        s.e=nn.Sequential(nn.Linear(8+KC,h),nn.GELU(),nn.Linear(h,h)); s.h=nn.Sequential(nn.GELU(),nn.Linear(h,h),nn.GELU(),nn.Linear(h,MX*10))
    def ctx(s,x):
        """x: B,4,2R rows,columns (colour -1..1 times held, held) -> B,columns,h"""
        z=F.gelu(s.a(x)); z=F.gelu(s.b(z))+z; z=s.c(z.flatten(1,2))
        for a,b,g in s.r: z=z+b(F.gelu(a(g(z))))
        return s.o(z[:,:,M:-M]).transpose(1,2)
    def left(s,y1,v1,y2,v2,k):
        """colours of the two videos before (0..255), whether known, gap class just before"""
        return s.e(torch.cat([(y1/127.5-1)*v1[...,None],v1[...,None],(y2/127.5-1)*v2[...,None],v2[...,None],F.one_hot(k,KC).to(y1.dtype)],-1))
    def params(s,h,l): return s.h(h+l)
class Net2(Net):
    """the same questions, a larger network: four layers that see rows and columns together before the rows are joined"""
    def __init__(s,c=48,w=384,L=9,h=256):
        super().__init__(c,w,L,h); s.a=nn.Conv2d(4,c,3,padding=1); s.b=nn.ModuleList([nn.Sequential(nn.GroupNorm(8,c),nn.Conv2d(c,2*c,3,padding=1),nn.GELU(),nn.Conv2d(2*c,c,1)) for _ in range(3)]); s.c=nn.Conv1d((2*R+1)*c,w,1)
    def ctx(s,x):
        z=s.a(torch.cat([x[:,:,:R],torch.zeros_like(x[:,:,:1]),x[:,:,R:]],2))
        for b in s.b: z=z+b(z)
        z=s.c(z.flatten(1,2))
        for a,b,g in s.r: z=z+b(F.gelu(a(g(z))))
        return s.o(z[:,:,M:-M]).transpose(1,2)
def make(d): n=Net2() if 'b.0.1.weight' in d else Net(); n.load_state_dict(d); return n
def logp(q,y):
    """log probability (nats) of colour y (0..255 whole numbers) under the mixture q"""
    q=q.float(); y=y.float()[...,None]; a,m,ls,co=q[...,:MX],q[...,MX:4*MX].unflatten(-1,(3,MX)),q[...,4*MX:7*MX].unflatten(-1,(3,MX)),torch.tanh(q[...,7*MX:]).unflatten(-1,(3,MX))
    u=y/127.5-1; mu=torch.stack([m[...,0,:],m[...,1,:]+co[...,0,:]*u[...,0,:],m[...,2,:]+co[...,1,:]*u[...,0,:]+co[...,2,:]*u[...,1,:]],-2); ls=ls.clamp(-6,3)-1
    i=torch.exp(-ls); d=u-mu; p=i*(d+1/255); n=i*(d-1/255); cp=torch.sigmoid(p); cn=torch.sigmoid(n)
    e=torch.where(y<.5,F.logsigmoid(p),torch.where(y>254.5,F.logsigmoid(-n),torch.log((cp-cn).clamp_min(1e-7)))); return torch.logsumexp(e.sum(-2)+F.log_softmax(a,-1),-1)
