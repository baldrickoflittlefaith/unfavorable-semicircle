"""RELOCK's sound measured again with separate code.  From the project folder: python -B analysis/relock-page/v2/sound.py > .../sound.txt
1 silence  2 does the sound go on across a cut?  3 the steady tone across a cut  4 breaks, foretold and run on  5 length without silences"""
import subprocess, glob, numpy as np
SR=44100; P=SR/61; rng=np.random.default_rng(1)
f=glob.glob("one-offs/second-channel/RELOCK*.webm")[0]
R=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,"<i2").reshape(-1,2)
print("samples",len(R),"= %.2f s"%(len(R)/SR)); K=int(len(R)/P)-1
# 1 the place of the cut: median loudness at each sample of the period, first 100,000 periods in steps
st=np.round(np.arange(0,K,7)*P).astype(int); prof=np.median(np.abs(R[st[:,None]+np.arange(723)].astype(np.int32)).max(2),0); lo=np.flatnonzero(prof<prof.max()/2); print("silent part of the period: samples %d to %d, %d samples = %.2f ms, %.3f of the period"%(lo[0],lo[-1],len(lo),len(lo)/SR*1000,len(lo)/P)); S,E=lo[0],lo[-1]+1; G=E-S
a=np.round(np.arange(K)*P+E).astype(int)   # first sounding sample of period i; the sounding piece is a .. a+602
lev=np.stack([np.sqrt((R[i+20:i+580].astype(float)**2).mean(0)).max()/32768 for i in a]); dead=lev<.026
print("periods",K,"silent",dead.sum(),"kept",(~dead).sum(),"-> without silences %.1f s"%((~dead).sum()*(P-G)/SR))
h=np.histogram(lev,np.arange(0,.06,.004))[0]; print("periods by loudness, steps of 0.004:",h.tolist())
# 2 a straight-line forecast, learned INSIDE the sounding pieces only, of the 3 values that lie g samples after the last of 14 values (5 apart).
#   Edge values within 8 of the cut are left out, so 'inserted' = a distance of 17, 'replaced' = 17+G.  Learned for many distances; the one that forecasts best across the cuts is the elapsed time.
B=5*np.arange(14)[::-1]; T=np.array([0,4,8]); gs=[17+d for d in (0,8,16,24,32,48,64,96,G-16,G,G+16,G+40,G+80)]
def learn(x,ks,g):
    X=[];Y=[]
    for o in range(10,590-65-g-8,37): b=a[ks]+o; X.append(x[b[:,None]+B]); Y.append(x[(b+65+g)[:,None]+T])
    X=np.concatenate(X);Y=np.concatenate(Y); X=np.c_[X,np.ones(len(X))]; W=np.linalg.solve(X.T@X+1e-6*np.trace(X.T@X)*np.eye(15),X.T@Y); return W,np.median(np.abs(Y-X@W))
def part(c,k0,k1):
    ks=np.arange(k0,k1); ks=ks[~dead[ks]]; x=R[:,c].astype(np.float64); q=ks[1:][np.diff(ks)==1]; end=a[q-1]+int(P-G); b=x[(end-9-65)[:,None]+B]; y=x[(a[q]+8)[:,None]+T]; b=np.c_[b,np.ones(len(b))]
    z=y.std(); r=[];w=[]
    for g in gs: W,i=learn(x,ks,g); r.append(np.median(np.abs(y-b@W))/z); w.append(i/z)
    # what replaced sound would give to the forecast for 'inserted': the same forecast, tried inside the pieces on values G samples later
    W,_=learn(x,ks,17); o=np.arange(10,590-65-17-G-8,37); X=np.concatenate([x[(a[ks]+j)[:,None]+B] for j in o]); Y=np.concatenate([x[(a[ks]+j+65+17+G)[:,None]+T] for j in o]); rep=np.median(np.abs(Y-np.c_[X,np.ones(len(X))]@W))/z
    return len(q),r,w,rep
print("\n2 forecast across the cuts: median miss, in units of the spread of the values. Extra distances tried:",[g-17 for g in gs])
for c in (0,1):
    for t in list(range(0,900,150))+list(range(900,1050,30))+list(range(1050,1650,150)):
        n,r,w,rep=part(c,int(t*61)+1,min(int((t+(30 if 900<=t<1050 else 150))*61),K-1)); i=int(np.argmin(r))
        print("%s %4d s cuts %5d | best extra distance %3d | miss at 0: %.3f (inside the pieces %.3f; if %d samples were lost %.3f) | miss at %d: %.3f (inside %.3f) | all %s"%("LR"[c],t,n,gs[i]-17,r[0],w[0],G,rep,G,r[9],w[9],np.round(r,3).tolist()),flush=True)
# 3 the tone near 694 Hz
print("\n3 the tone near 694 Hz: how far, in samples of its 63.5, it falls behind the clock across one cut. inserted ->",G,"modulo the cycle; replaced -> 0, which is the same as one whole cycle")
seg=np.cumsum(~dead)*(P-G)/SR; n=580; t=np.arange(n)
for c in (0,1):
    for u,v in ((584,593),(650,661),(675,687),(1141,1149)):
        ks=np.flatnonzero((seg>=u)&(seg<v)&~dead); x=R[a[ks][:,None]+10+t,c]*1.; x-=x.mean(1,keepdims=True); fr=np.arange(680,712,.5); f0=fr[(np.abs((x*np.hanning(n))@np.exp(-2j*np.pi*np.outer(t,fr)/SR))**2).sum(0).argmax()]
        h1=np.hanning(n//2); e=np.exp(-2j*np.pi*f0*t/SR); z1=(x[:,:n//2]*e[:n//2])@h1; z2=(x[:,n//2:]*e[n//2:])@h1; f1=f0+np.angle((z2*z1.conj()).sum())/(2*np.pi*(n//2))*SR   # frequency from inside the pieces alone
        e=np.exp(-2j*np.pi*f1*t/SR); z=(x*e)@np.hanning(n); m=SR/f1; o=[]
        for stp,name in ((1,"cut"),(2,"silent period")):
            j=np.flatnonzero(np.diff(ks)==stp); d=a[ks[j+1]]-a[ks[j]]; w=z[j+1]*z[j].conj()*np.exp(-2j*np.pi*f1*d/SR); mean=lambda w:(-np.angle(w.sum())/2/np.pi*m)%m
            bt=np.array([mean(w[rng.integers(0,len(w),len(w))]) for _ in range(500)]); mm=mean(w); er=np.std((bt-mm+m/2)%m-m/2); ex=(G if stp==1 else G+P)%m; o.append("%s n %d: %.1f +- %.1f, inserted %.1f, replaced 0 or %.1f"%(name,len(j),mm,er,ex,m))
        print("LR"[c],"%d-%d s, %.2f Hz | "%(u,v,f1)+" | ".join(o),flush=True)
