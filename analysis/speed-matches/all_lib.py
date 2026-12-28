"""Shared by all_*.py. torch, numpy. SPEED = work folder with list.tsv, ch.tsv, w/ID.f16 (made by all_prep.py)."""
import os,sys,time,numpy as np,torch
W=os.environ["SPEED"]+"/"; G=torch.device(os.environ.get("DEV","cuda")); torch.set_num_threads(2); NB=40; T0=time.time()
if G.type=="cuda": torch.cuda.set_per_process_memory_fraction(.29); torch.backends.cuda.cufft_plan_cache[0].max_size=8
QS=np.exp(np.arange(0,151)*.02)
# pass: rows a second, looks a row, window in s of the fast copy, edges of the 40 pitches, rows of a piece, shortest piece, block, half width of the average (rows), half width of the evening
CFG={"fine":(16,2,.256,np.geomspace(125,3800,81),0,0,0,24,480),"mid":(4,3,.512,250*2**(np.arange(NB+1)/12),240,80,2048,6,480),"low":(4,3,2.048,np.geomspace(16,256,NB+1),240,80,2048,6,480),"short":(20,2,.128,250*2**(np.arange(NB+1)/12),100,40,1024,30,600)}
RATE={}
def meta():
    c={l.split("\t")[0]:l.rstrip("\n").split("\t") for l in open(W+"ch.tsv")}; o=[]
    for l in open(W+"list.tsv"):
        r=l.rstrip("\n").split("\t")
        if r[0] in c: RATE[r[0]]=int(c[r[0]][4]); o.append((r[0],float(c[r[0]][1]),int(c[r[0]][2]),float(c[r[0]][3]),r[4]))
    return o
def channels(k,ch,d):
    p=W+"w/%s.f16"%k
    if not os.path.getsize(p): return
    x=np.memmap(p,"f2","r")
    if ch==1: yield "M",x; return
    if d<=.002: yield "M",x[::2]; return
    yield "L",x[::2]; yield "R",x[1::2]; yield "D",x[::2]-x[1::2]
def decimate(x,d):
    """x: half precision on the card. Every d-th point after a low-pass."""
    if d==1: return x.float()
    k=8*d; t=torch.arange(-k,k+1,device=G).float(); h=torch.sinc(t*.92/d)*torch.hann_window(2*k+3,periodic=False,device=G)[1:-1]; h/=h.sum(); n=(len(x)+d-1)//d; o=torch.zeros(n,device=G); step=(1<<24)//d*d
    for a in range(0,len(x),step):
        lo=a-k; hi=min(a+step,len(x))+k; s=x[max(lo,0):min(hi,len(x))].float(); s=torch.nn.functional.pad(s,(max(0,-lo),max(0,hi-len(x)))); y=torch.nn.functional.conv1d(s[None,None],h[None,None],stride=d)[0,0]; m=min(len(y),n-a//d); o[a//d:a//d+m]=y[:m]
    return o
def power(y,rate,q,cfg):
    """y at `rate` points a second, to be sped up q times: rows x 40 of power"""
    rs,lk,win,ed,*_=CFG[cfg]; nf=int(round(win*q*rate/2))*2; hop=rate*q/(rs*lk); m=int((len(y)-nf)/hop)+1; m=m//lk*lk
    if m<lk*8: return None
    f=np.fft.rfftfreq(nf,q/rate); f=np.arange(nf//2+1)*rate*q/nf; lo=np.searchsorted(f,ed[:-1]); hi=np.maximum(np.searchsorted(f,ed[1:]),lo+1); lo=np.minimum(lo,nf//2); hi=np.minimum(hi,nf//2+1); w=torch.hann_window(nf,device=G); i=torch.arange(nf,device=G); st=torch.tensor((np.arange(m)*hop).astype(np.int64),device=G); E=[]
    lo_=torch.tensor(lo,device=G); hi_=torch.tensor(hi,device=G); B=max(lk,(1<<24)//nf)
    for a in range(0,m,B):
        P=torch.fft.rfft(y[st[a:a+B,None]+i]*w).abs().square_(); c=torch.nn.functional.pad(P.double().cumsum(1),(1,0)); E.append(((c[:,hi_]-c[:,lo_])/(hi_-lo_)).float())
    return torch.cat(E).reshape(-1,lk,len(ed)-1).mean(1)*(4096/nf)
def rm(a,h):
    c=torch.nn.functional.pad(a.double().cumsum(0),(0,0)*(a.dim()-1)+(1,0)); i=torch.arange(len(a),device=G); lo=(i-h).clamp(min=0); hi=(i+h+1).clamp(max=len(a)); return ((c[hi]-c[lo])/(2*h+1)).float()
def feat(E,cfg):
    h,H=CFG[cfg][7:9]; on=(E.mean(1)>1e-4).float()[:,None]; Y=torch.log(E+1e-7); k=rm(on,h).clamp(min=1e-3); Y=(Y-rm(Y*on,h)/k)*on; Y=Y-Y.mean(1,keepdim=True); s=torch.sqrt(rm(Y*Y,H)/rm(on,H).clamp(min=1e-3)); return (Y/(s+.03)).clamp(-3,3)*on
