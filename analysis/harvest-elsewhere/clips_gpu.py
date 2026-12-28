"""clips.py on the graphics card (torch, under 2 GB). python clips_gpu.py LIST [check] > clips.txt    "check": 12 clips at every 10th speed, here and by the code of clips.py on the processor, largest difference."""
from lib import *; from speed import SP; import torch,time; torch.set_num_threads(1); torch.cuda.set_per_process_memory_fraction(.11); D=torch.device("cuda"); T0=time.time(); CH=len(sys.argv)>2
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; C={0:[],1:[]}; few=0; n=0
for r in L:
    if not 4<=float(r[1])<60: continue
    n+=1; z=np.load(W+"f/%s.npz"%r[0])
    for low,key in ((0,"mid"),(1,"low")):
        for c in range(int(z["use"])):
            F=feat(z[key][c]) if len(z[key][c])>=8 else None
            if F is None or not F.any(): continue
            u=(F*F).sum(1)
            if u.sum()**2/max((u*u).sum(),1e-9)/len(F)<.25: few+=1; continue
            C[low].append((r[4].split("/")[-1][:30],"LR"[c],F/np.sqrt((F*F).sum())))
print("%d soundtracks of 4 to 60 s; sides and ranges used %d, too empty %d"%(n,len(C[0])+len(C[1]),few)); best={}; worst=0.; cmpd=0
if CH: C={k:v[::max(1,len(v)//6)][:6] for k,v in C.items()}
HW=torch.tensor(H0,device=D)
def resample_g(X,nx,num):
    k=min(nx,num)//2+1; Y=torch.zeros(num//2+1,dtype=X.dtype,device=D); Y[:k]=X[:k]
    if min(nx,num)%2==0: Y[min(nx,num)//2]*=2 if num<nx else .5 if num>nx else 1
    return (torch.fft.irfft(Y,num)*(num/nx)).float()
def power_g(x,rate,low):
    hop=rate/12; m=int((len(x)-NF)/hop)+1; m=m//3*3
    if m<12: return np.zeros((0,NB),np.float32)
    lo,hi=[torch.tensor(v,device=D) for v in (BL if low else BM)]; st=torch.tensor((np.arange(m)*hop).astype(int),device=D); o=torch.arange(NF,device=D); E=[]
    for a in range(0,m,1500): c=torch.nn.functional.pad((torch.fft.rfft(x[st[a:a+1500,None]+o]*HW).abs()**2).double(),(1,0)).cumsum(1); E.append(((c[:,hi]-c[:,lo])/(hi-lo)).float().cpu())
    return torch.cat(E).numpy().reshape(-1,3,NB).mean(1)
def match_g(G,T):
    m=next_fast_len(len(G)+240,True); FG=torch.fft.rfft(torch.tensor(G,device=D),m,dim=0); c2=np.cumsum(np.r_[0.,(G*G).sum(1).astype(float)]); out=[]
    for a in range(0,len(T),8):
        g=T[a:a+8]; A=torch.tensor(np.stack([np.pad(q,((0,240-len(q)),(0,0))) for t in g for q in (t[2],t[2][::-1])]),device=D); s=torch.fft.irfft(torch.einsum("fb,pfb->pf",FG,torch.fft.rfft(A,m,dim=1).conj()),m,dim=1)
        for j,t in enumerate(g):
            l=len(t[2]); e=c2[l:]-c2[:-l]; w=torch.tensor(np.sqrt(l/240)/np.sqrt(np.maximum(e,.3*l*NB*.5)),device=D)
            for d in (0,1): v,k=(s[2*j+d,:len(e)]*w).max(0); out.append((t,d,float(v),int(k),l))
    return out
def match_c(G,T):     # the loop of clips.py, unchanged
    m=next_fast_len(len(G)+240,True); FG=rfft(G,m,axis=0); c2=np.cumsum(np.r_[0.,(G*G).sum(1).astype(float)]); out=[]
    for t in T:
        l=len(t[2]); e=c2[l:]-c2[:-l]; w=np.sqrt(l/240)/np.sqrt(np.maximum(e,.3*l*NB*.5))
        for d in (0,1): s=irfft((FG*rfft(t[2][::-1] if d else t[2],m,axis=0).conj()).sum(1),m)[:len(e)]*w; k=int(s.argmax()); out.append((t,d,float(s[k]),k,l))
    return out
for nm in ("long","early","late"):
    x=recording(nm); FX=torch.fft.rfft(torch.tensor(x,device=D))
    for low in (0,1):
        rate=2000 if low else 8000
        for q in SP[::10] if CH else SP:
            if (q>1.2) if low else (q<.4): continue
            num=next_fast_len(int(len(x)/8820/q*rate))
            if num<NF*3: continue
            G=feat(power_g(resample_g(FX,len(x),num),rate,bool(low)))
            if G is None: continue
            T=[t for t in C[low] if len(t[2])<=len(G)]
            if not T: continue
            r=match_g(G,T)
            if CH and (num<8e6):
                for a,b in zip(r,match_c(feat(power(resample(x,num).astype(np.float32),rate,bool(low))),T)): worst=max(worst,abs(a[2]-b[2])); cmpd+=1
            for t,d,v,k,l in r:
                if v>best.get((t[0],t[1],low,d),(0,))[0]: best[t[0],t[1],low,d]=(v,nm,round(k/4*q,1),round(1/q,3),l/4)
    print(nm,"%.0f s"%(time.time()-T0),file=sys.stderr,flush=True)
if CH: print("check: %d scores compared, largest difference %.5f; card memory at most %.2f GB"%(cmpd,worst,torch.cuda.max_memory_reserved()/1e9))
for d in (0,1): v=sorted(((b,k) for k,b in best.items() if k[3]==d),reverse=True); print({0:"forwards",1:"backwards"}[d],len(v),"; middle %.3f; best "%v[len(v)//2][0][0]+"; ".join("%.3f %s %s: %s at %.1f s, clip is the recording at %.2f times its speed, %.0f s"%(b[0],k[0],k[1],b[1],b[2],1/b[3],b[4]) for b,k in v[:6]))
