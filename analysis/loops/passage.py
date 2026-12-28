"""Steps 3a and 3b: a passage against every soundtrack as a wave.  LOOPS=workfolder python -B passage.py PASSAGE.f32(44.1 kHz, one channel) LIST OUT.tsv [steps, e.g. A1,B1,SA1,SB1,A2,fine]
Row: soundtrack, channel, step, slowed by, piece start in the passage s, backwards, likeness, place s."""
from lib import *; from scipy.signal import resample; T0=time.time()
BAND["S"]=(.6,54,64,32768,.07,35.,1<<24)     # for a passage slowed 70.56 times
fine=[1.52*1.0002**i for i in range(16)]+[2.049*1.0002**i for i in range(7)]; Q=[2,2.205,4.41,70.56]; allsteps=[("A1","A",1,0),("B1","B",1,0),("SA1","A",1,1),("SB1","B",1,1)]+[("Aq","A",v,0) for q in Q for v in ((q,1/q) if q<70 else (1/q,))]+[("Sq","S",70.56,0)]+[("fine","A",v,0) for q in fine for v in (q,1/q)]
want=sys.argv[4].split(",") if len(sys.argv)>4 else None; steps=[s for s in allsteps if not want or s[0] in want]
m=np.fromfile(sys.argv[1],"f4"); m=m-m.mean(); TT={}; dur=len(m)/44100
for nm,band,q,sg in steps:
    # slowed 70 times: made directly at the low rate, the evening is the same
    y=resample(m,int(round(dur*q*8000))).astype("f4") if q<10 else resample(m,int(round(dur*q*500))).astype("f4")
    if q>=10:
        lo,hi,_,P,hf,ht,_=BAND["S"]; X=np.fft.rfft(y); z=np.fft.irfft(X[:len(y)//4//2+1],len(y)//4)/4      # 125 points a second
        F=torch.fft.rfft(torch.tensor(z.astype("f4"),device=G)); f0=125/len(z); a=torch.sqrt(rmean(F.abs()**2,max(2,int(hf/f0))))+1e-20; F=F/a; F=F*(4/F.abs().clamp(min=1e-9)).clamp(max=1); fr=torch.arange(len(F),device=G)*f0; F[(fr<lo)|(fr>hi)]=0; z=torch.fft.irfft(F,len(z)); e=torch.sqrt(rmean(z*z,int(ht/2*125))); y=(z/(e+.1*z.std())).cpu().numpy()
    else:
        y=even(y,band,bool(sg)); P=BAND[band][3]
        if len(y)<P: y=np.r_[y,np.zeros(P-len(y),"f4")]
    hop=P*(4 if nm=="fine" and len(y)>24*P else 1); st=np.arange(0,max(1,len(y)-P+1),hop); TT[nm,q]=(band,sg,P,st,np.stack([y[s:s+P] for s in st]))
del m; print("pieces",sum(len(v[3]) for v in TT.values()),"%.0f s"%(time.time()-T0),flush=True); done=set()
if os.path.exists(sys.argv[3]): done={l.split("\t")[0] for l in open(sys.argv[3]) if l.startswith("#")}
o=open(sys.argv[3],"a")
for k,sec,ch,d,f in meta(sys.argv[2]):
    if "#"+k in done: continue
    top=[]
    for c,x in channels(k,ch,d):
        key=None
        for (nm,q),(band,sg,P,st,A) in sorted(TT.items(),key=lambda t:(t[1][0],t[1][1])):
            if band=="S" and sec<300: continue
            if key!=(band,sg): y=even(x,band,bool(sg)); key=(band,sg)
            sr=8000/BAND[band][2]
            if np.count_nonzero(y)<.25*min(P,len(y)): continue
            for back in (0,1):
                if back and nm=="fine": st,A=st[::2],A[::2]
                bv=np.zeros(len(st)); bs=np.zeros(len(st)); bp=np.zeros(len(st))
                def fn(I,J,r):
                    v,j=r.abs().max(1); s=torch.gather(r,1,j[:,None])[:,0].cpu().numpy(); v=v.cpu().numpy(); j=j.cpu().numpy(); u=np.argsort(v); u=u[v[u]>bv[I[u]]]
                    for a in u: bv[I[a]]=v[a]; bs[I[a]]=s[a]; bp[I[a]]=J[a]*P+j[a]
                for g in range(0,len(st),128): match(torch.tensor(A[g:g+128],device=G),y,P,None,lambda I,J:np.ones(len(I),bool),lambda I,J,r,g=g:fn(I+g,J,r),bool(back),nb={"A":160,"B":48,"S":64}[band])
                for a in range(len(st)): o.write("%s\t%s\t%s\t%.5f\t%.3f\t%d\t%.4f\t%.4f\n"%(k,c,nm,q,st[a]/sr/q,back,bs[a],bp[a]/sr))
                top.append((bv.max(),nm,round(q,4),c,"fb"[back]))
    o.write("#%s\n"%k); o.flush(); top.sort(reverse=True); print("%.0f"%(time.time()-T0),k,"%.0f"%sec,f.split("/")[-1][:28],["%.3f %s %s %s %s"%t for t in top[:3]],flush=True)
