"""Step 1. LOOPS=workfolder python -B returns.py [list.tsv]    -> r/ID.npz: for each channel and range one row per kept pair: piece start s, delay s, likeness, second-highest value over the highest, backwards (1) or not"""
from lib import *; os.makedirs(W+"r",exist_ok=True); T0=time.time()
for k,dur,ch,d,f in meta(sys.argv[1] if len(sys.argv)>1 else "list.tsv"):
    if os.path.exists(W+"r/%s.npz"%k): continue
    out={}
    for c,x in channels(k,ch,d):
        for band in "ABC":
            lo,hi,dec,P,_,_,_=BAND[band]; sr=8000/dec
            if band=="C" and dur<80: continue
            if band=="B" and dur>15000:      # nothing to compare up there? see CHECKS.txt (iv)
                e=np.zeros(2)
                for a in np.linspace(0,len(x)-160000,40).astype(int): q=np.abs(np.fft.rfft(x[a:a+160000].astype("f4")))**2; e+=q[800:].sum(),q[19000:].sum()
                if e[1]<1e-4*e[0]: print("   range B left out:",k,c,"%.1e of the energy"%(e[1]/e[0]),flush=True); continue
            y=even(x,band); hop=P//2 if dur<600 else P; st=pieces(y,P,hop); n=len(st); R=[]; w=int(.02*sr) if band!="C" else int(.1*sr); mn=int(.25*sr)
            if n<2: out[c+band]=np.zeros((0,5),"f4"); continue
            for back in (0,1):
                S=st[::4] if back and dur>1800 else st
                for g in range(0,len(S),256):
                    q=S[g:g+256]; T=torch.tensor(np.stack([y[s:s+P] for s in q]),device=G); B={}
                    def fn(I,J,r):
                        dl=torch.tensor(J*P-q[I],device=G)[:,None]+torch.arange(P,device=G); r=r*(dl>=(mn if not back else -10**12)); v,m=r.abs().max(1); hit=v>.12 
                        s2=torch.zeros_like(v)
                        if hit.any(): h=hit.nonzero()[:,0]; z=r[h].abs(); near=(torch.arange(P,device=G)[None]-m[h,None]).abs()<=w; s2[h]=z.masked_fill(near,0).max(1)[0]
                        sg=torch.gather(r,1,m[:,None])[:,0].cpu().numpy(); m=m.cpu().numpy(); s2=(s2/v.clamp(min=1e-9)).cpu().numpy()
                        for a in range(len(I)): B.setdefault(I[a],[]).append((q[I[a]]/sr,(J[a]*P+m[a]-q[I[a]])/sr,sg[a],s2[a],back))
                    match(T,y,P,q,lambda I,J:(J+1)*P>q[I]+(mn if not back else 0),fn,bool(back),nb=48 if band=="B" else 160)
                    for i,v in B.items():
                        v.sort(key=lambda t:-abs(t[2])); keep=v[:6 if not back else 1]; near=[t for t in v if abs(t[2])>=.15]
                        if near and not back: keep+=sorted(near,key=lambda t:t[1])[:3]
                        R+=list(dict.fromkeys(keep))
            out[c+band]=np.array(R,"f8").reshape(-1,5)
    np.savez(W+"r/%s.npz"%k,**out); o=[]
    for q,R in out.items():
        if len(R): a=R[R[:,4]==0]; b=R[R[:,4]==1]; i=np.abs(a[:,2]).argmax() if len(a) else 0; o.append("%s %.2f@%.2f (%.2f) b%.2f"%(q,a[i,2],a[i,1],a[i,3],np.abs(b[:,2]).max() if len(b) else 0))
    print("%.0f"%(time.time()-T0),k,"%.0f"%dur,f.split("/")[-1][:28],"|"," ; ".join(o),flush=True)
