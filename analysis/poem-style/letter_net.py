"""Trains the letter network of 2015 (2 layers of 128 LSTM cells) on verse and writes samples. Arguments: A or B, minutes. One core."""
import sys,os,time,json,random
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import torch,torch.nn as nn
from texts import *
which,mins=sys.argv[1],float(sys.argv[2]); torch.set_num_threads(1); torch.manual_seed(1); random.seed(1)
t='\n\n'.join('\n'.join(p) for n in (GENA if which=='A' else GENB) for p in poems(n))
from collections import Counter
keep={c for c,k in Counter(t).items() if k>20}; t=''.join(c for c in t if c in keep)
ch=sorted(set(t)); ix={c:i for i,c in enumerate(ch)}; d=torch.tensor([ix[c] for c in t]); V=len(ch)
B,T=50,50; hold=d[-len(d)//20:]; d=d[:-len(d)//20]; d=d[:len(d)//B*B].view(B,-1)
class N(nn.Module):
    def __init__(s):
        super().__init__(); s.l=nn.LSTM(V,128,2,batch_first=True); s.o=nn.Linear(128,V)
    def forward(s,x,h=None):
        y,h=s.l(nn.functional.one_hot(x,V).float(),h); return s.o(y),h
m=N(); opt=torch.optim.RMSprop(m.parameters(),lr=2e-3,alpha=.95); t0=time.time(); it=0; L=[]
def held_loss():
    with torch.no_grad():
        x=hold[:len(hold)//20*20].view(20,-1); y,_=m(x[:,:-1]); return nn.functional.cross_entropy(y.reshape(-1,V),x[:,1:].reshape(-1)).item()
ep=0
while time.time()-t0<mins*60:
    h=None
    for i in range(0,d.shape[1]-T-1,T):
        x,y=d[:,i:i+T],d[:,i+1:i+T+1]; o,h=m(x,h); h=tuple(z.detach() for z in h)
        l=nn.functional.cross_entropy(o.reshape(-1,V),y.reshape(-1)); opt.zero_grad(); l.backward()
        for p in m.parameters(): p.grad.clamp_(-5,5)
        opt.step(); it+=1
        if it%1000==0: print(which,it,round((time.time()-t0)/60,1),'min, loss',round(l.item(),3),flush=True)
        if time.time()-t0>mins*60: break
    ep+=1
    if ep>=8:
        for g in opt.param_groups: g['lr']*=.97
print('letters',len(t),'signs',V,'steps',it,'passes',ep,'held-out loss',round(held_loss(),3),'natural units per letter')
out={}
with torch.no_grad():
    for temp in (0.7,1.0):
        n=80; x=torch.full((n,1),ix['\n']); h=None; s=[[] for _ in range(n)]
        for _ in range(1500):
            o,h=m(x,h); x=torch.multinomial(torch.softmax(o[:,-1]/temp,-1),1)
            for j in range(n): s[j].append(ch[x[j,0]])
        out[str(temp)]=[''.join(z) for z in s]
json.dump(out,open(f'{OUT}/net_{which}.json','w'))
