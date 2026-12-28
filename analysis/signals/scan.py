#!/usr/bin/env python3
"""Standard-signal detectors. python3 -I scan.py LIST.tsv OUTDIR SECONDS_BUDGET [SHARD/OF]     LIST: duration, channels, path, ...
Streams each file at 8 kHz through ffmpeg in 60 s blocks, for L, R and L-R (R and L-R only when they differ), and writes one json per file with the best events per detector.
Frames: 40 ms Hann, 20 ms step, 7.8 Hz grid. 'share' = part of the 200-3800 Hz power.
 tone  steady pure tone: >=0.3 s, share>0.8, frequency steady to 12 Hz          dtmf  digit held >=60 ms: score = share in one row + one column tone, twist < 10 dB
 fsk   share in the band of a modem pair over 0.5 s with >=15 % near each tone     two   any two-tone keying, 1 s: share of the two best peaks x minus correlation of their levels
 sstv  2 s share in 1100-2300 Hz x fraction of the 1200 Hz-line regularity at a standard line period
 morse 12 s: on/off lengths that fit 1:3 (on) and 1:3:7 (off), on the strongest changing band and on the total level"""
import sys,os,json,time,subprocess,hashlib,numpy as np
R=8000;NF=320;HOP=160;Z=1024;BL=60*R
W=np.hanning(NF);FR=np.fft.rfftfreq(Z,1/R);INB=(FR>=200)&(FR<=3800);DF=FR[1]
ROW=[697,770,852,941];COL=[1209,1336,1477,1633]
PAIRS={"bell103o":(1070,1270,300),"bell103a":(2025,2225,300),"bell202":(1200,2200,1200),"v21c1":(980,1180,300),"v21c2":(1650,1850,300),"v23":(1300,2100,1200),"rtty170":(2125,2295,45),"rtty850":(2125,2975,45)}
LINES={"martin1":446.446,"martin2":226.798,"scottie1":428.22,"scottie2":277.692,"robot36":150,"robot72":300,"pd90":703.04,"pd120":508.48,"fax120lpm":500}
bw=lambda P,f,w:P[:,(FR>=f-w)&(FR<=f+w)].sum(1)
def runs(b):
    d=np.flatnonzero(np.diff(np.concatenate([[0],b.astype(int),[0]]))); return d[::2],d[1::2]
def morse(e):
    lo,hi=np.percentile(e,[15,85]); 
    if hi-lo<9: return 0,0
    b=e>(lo+hi)/2; b=b[np.argmax(b!=b[0]):]; 
    if len(b)<10: return 0,0
    ed=np.flatnonzero(np.diff(b.astype(int)))+1; L=np.diff(ed); 
    if len(L)<14: return 0,0
    on=L[0::2] if b[ed[0]] else L[1::2]; off=L[1::2] if b[ed[0]] else L[0::2]; best=(0,0)
    for u in np.arange(2,13,.5):
        q=lambda v,s:np.min([np.abs(v/u-k)/k for k in s],0)<.25
        k1=np.mean(np.abs(on/u-1)<.3);k3=np.mean(np.abs(on/u-3)<.75);o3=np.mean(off/u>2.2)
        if min(k1,k3)<.15 or not .1<o3<.8: continue
        s=(q(on,(1,3)).sum()+q(off,(1,3,7)).sum())/len(L)
        if s>best[0]: best=(float(s),float(u*20))
    return best
def block(x,t0,ev):
    n=(len(x)-NF)//HOP+1
    if n<20 or x.std()<2e-5: return
    X=np.lib.stride_tricks.sliding_window_view(x,NF)[::HOP]*W; P=np.abs(np.fft.rfft(X,Z))**2; T=P[:,INB].sum(1)+1e-9; quiet=P.sum(1)<1e-4*NF*0.02; P[quiet]=0; T=np.where(quiet,1e-9,T); T2=np.where(quiet,1e9,T)
    add=lambda k,s,t,*i: ev.setdefault(k,[]).append((round(float(s),3),round(t0+t*HOP/R,2),*i))
    Q=P*INB; pk=Q.argmax(1); w=6; cs=np.cumsum(np.pad(Q,((0,0),(w+1,w))),1); share=(cs[np.arange(n),np.minimum(pk+2*w+1,cs.shape[1]-1)]-cs[np.arange(n),pk])/T2
    ok=share>.8; a,b=runs(ok)
    for s,e in zip(a,b):
        if e-s<14: continue
        f=FR[pk[s:e]]; cut=np.concatenate([[0],np.flatnonzero(np.abs(np.diff(f))>12)+1,[e-s]])
        for u,v in zip(cut[:-1],cut[1:]):
            if v-u>=14:
                m=P[s+u:s+v].mean(0);k=int((m*INB).argmax()); l=np.log(m[k-1:k+2]+1e-20); f0=FR[k]+DF*.5*(l[0]-l[2])/(l[0]-2*l[1]+l[2]); add("tone",(v-u)*HOP/R,s+u,round(float(f0),1),round(float(share[s+u:s+v].mean()),3))
    r=np.stack([bw(P,f,40) for f in ROW],1);c=np.stack([bw(P,f,40) for f in COL],1); i,j=r.argmax(1),c.argmax(1); rm,cm=r.max(1),c.max(1); s=(rm+cm)/T2*(np.minimum(rm,cm)>.1*np.maximum(rm,cm)); d=i*4+j; same=(d[2:]==d[1:-1])&(d[1:-1]==d[:-2]); m3=np.minimum(np.minimum(s[2:],s[1:-1]),s[:-2])*same
    for k in np.argsort(-m3)[:3]: add("dtmf",m3[k],k)
    g=m3>.75; ev["dtmf_n"]=ev.get("dtmf_n",0)+len(runs(g)[0])
    K=np.ones(25)/25; mv=lambda v:np.convolve(v,K,"valid"); Tm=mv(np.where(quiet,0,T))+1e-9+1e-3*T.max()
    for nm,(m,sp,bd) in PAIRS.items():
        e=min(bd,300)*.5+30; band=mv(P[:,(FR>=m-e)&(FR<=sp+e)].sum(1)); h=(sp-m)*.35 if bd<1200 else 250; A,B=mv(bw(P,m,h)),mv(bw(P,sp,h)); s=band/Tm*(np.minimum(A,B)>.15*band); k=int(s.argmax()); add("fsk_"+nm,s[k],k)
    for k in range(0,n-50,25):
        q=Q[k:k+50]; m=q.mean(0); tot=m.sum()+1e-9
        if tot<1e-3*T.max(): continue
        a1=int(m.argmax()); m2=m.copy(); m2[max(0,a1-10):a1+11]=0; a2=int(m2.argmax()); u=q[:,max(0,a1-4):a1+5].sum(1);v=q[:,max(0,a2-4):a2+5].sum(1)
        if v.mean()<.15*u.mean() or u.std()==0 or v.std()==0: continue
        s=(u.mean()+v.mean())/tot*max(0,-np.corrcoef(u,v)[0,1])
        if s>.3: add("two",s,k,round(float(FR[min(a1,a2)])),round(float(FR[max(a1,a2)])))
    # sstv: 5 ms level at 1200 Hz
    m=np.arange(len(x)); y=x*np.exp(-2j*np.pi*1200/R*m); y=np.abs(y[:len(y)//40*40].reshape(-1,40).sum(1))**2; z=(x[:len(y)*40]**2).reshape(-1,40).sum(1)*40+1e-6*NF; r12=y/z
    for q in range(0,len(r12)-1000,1000):
        v=r12[q:q+1000]; fs=slice(q//4,min(n,q//4+250)); sh=P[fs][:,(FR>=1100)&(FR<=2300)].sum()/(T2[fs].sum()); v=v-v.mean(); ac=np.fft.irfft(np.abs(np.fft.rfft(v,4096))**2)[:1000]; ac=ac/(ac[0]+1e-9)
        s,l=max((float(ac[max(0,round(p/5)-1):round(p/5)+2].max()),k) for k,p in LINES.items()); add("sstv",sh*max(0,s),q//4,l)
    dB=10*np.log10(P[:,:512].reshape(n,64,8).sum(2)+1e-7); tot=10*np.log10(P.sum(1)+1e-7)
    for k in range(0,n-600,300):
        z=dB[k:k+600]; j=int((z.std(0)*(z.max(0)>z.max()-15)).argmax())
        for nm,e in(("band",z[:,j]),("total",tot[k:k+600])):
            s,u=morse(e)
            if s>.5: add("morse",s,k,nm,int(j*62.5),round(u))
def trim(ev):
    for k,v in list(ev.items()):
        if isinstance(v,list): v.sort(key=lambda t:-t[0]); ev[k+"_n"]=ev.get(k+"_n",len(v)); ev[k]=v[:40 if k=="tone" else 12]
if __name__=="__main__":
    t_end=time.time()+float(sys.argv[3]); a,b=map(int,(sys.argv[4] if len(sys.argv)>4 else "0/1").split("/")); os.makedirs(sys.argv[2],exist_ok=True)
    for i,l in enumerate(open(sys.argv[1])):
        if i%b!=a: continue
        f=l.rstrip("\n").split("\t")[2]; o=sys.argv[2]+"/"+hashlib.md5(f.encode()).hexdigest()[:10]
        if os.path.exists(o+".json"): continue
        st=json.load(open(o+".part")) if os.path.exists(o+".part") else {"file":f,"pos":0,"ev":{},"active":0}
        p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(st["pos"]),"-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","f32le","-"],stdout=subprocess.PIPE); done=False
        while time.time()<t_end:
            d=p.stdout.read(BL*8); x=np.frombuffer(d[:len(d)//8*8],np.float32).reshape(-1,2).astype(float)
            ch={"L":x[:,0]}
            if len(x) and np.abs(x[:,0]-x[:,1]).max()>2e-3: ch["R"]=x[:,1]; ch["D"]=x[:,0]-x[:,1]
            for c,y in ch.items(): 
                if len(y): block(y,st["pos"],st["ev"].setdefault(c,{}))
            if len(x) and x.std()>1e-4: st["active"]+=len(x)/R
            st["pos"]+=len(x)//R
            if len(x)<BL: done=True;break
            if st["pos"]%1800==0: [trim(e) for e in st["ev"].values()]
        p.kill()
        [trim(e) for e in st["ev"].values()]; json.dump(st,open(o+(".json" if done else ".part"),"w"))
        if not done: print("stopped at",f.rsplit("/",1)[1],st["pos"]);break
        if os.path.exists(o+".part"): os.remove(o+".part")
    else: print("shard done")
