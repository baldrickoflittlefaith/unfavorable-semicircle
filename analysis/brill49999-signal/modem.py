import numpy as np, subprocess, sys
from scipy import signal
S=__import__("os").environ["B49999"]+"/"; sr=44100; fs=9600; rng=np.random.default_rng(1)
a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]
def lo(x): y=signal.resample_poly(np.asarray(x,float),32,147); y=signal.sosfiltfilt(signal.butter(4,150,"high",fs=fs,output="sos"),y); return y/y.std()
def rrc(b,sps,sp=8):
    t=np.arange(-sp*sps,sp*sps+1)/sps; h=np.zeros(len(t))
    for i,u in enumerate(t):
        if abs(u)<1e-9: h[i]=1-b+4*b/np.pi
        elif abs(abs(4*b*u)-1)<1e-6: h[i]=b/np.sqrt(2)*((1+2/np.pi)*np.sin(np.pi/4/b)+(1-2/np.pi)*np.cos(np.pi/4/b))
        else: h[i]=(np.sin(np.pi*u*(1-b))+4*b*u*np.cos(np.pi*u*(1+b)))/(np.pi*u*(1-(4*b*u)**2))
    return h/np.sqrt((h*h).sum())
def psk(fc,bd,M,d,ph=0.,amp=None):
    sps=48000//bd; n=int(d*bd); s=np.exp(2j*np.pi*(rng.integers(0,M,n)+.5)/M)
    if amp: s=s*np.where(rng.random(n)<.5,1,amp)
    u=np.zeros(n*sps,complex); u[::sps]=s; b=np.convolve(u,rrc(.25,sps),"same"); y=(b*np.exp(2j*np.pi*fc*np.arange(len(b))/48000+1j*ph)).real; return signal.resample_poly(y,147,160)
def vorbis(y):
    y=.2*y/y.std(); q=subprocess.run("ffmpeg -v error -f f32le -ar 44100 -ac 2 -i - -c:a libvorbis -b:a 112k -f ogg - | ffmpeg -v error -i - -f f32le -ac 1 -",shell=True,input=np.c_[y,y].astype("<f4").tobytes(),capture_output=True).stdout; return np.frombuffer(q,"<f4").astype(float)
def evm(x,fc,bd):
    sps=fs//bd; t=np.arange(len(x))/fs; b=x*np.exp(-2j*np.pi*fc*t); b=np.convolve(b,rrc(.25,sps),"same")
    best=9.
    e=np.array([ (np.abs(b[k::sps])**2).std()/(np.abs(b[k::sps])**2).mean() for k in range(sps)]); k=int(e.argmin()); h=max(sps//2,1); z=b[k%h::h][:2*min(3000,len(b)//sps)]; z=z/np.sqrt((abs(z)**2).mean())
    w=np.zeros(21,complex); w[10]=1; out=[]
    c=0 if k<h or sps<2 else 1
    for rep in range(3):
        out=[]
        for i in range(10+c,len(z)-11,2 if sps>1 else 1):
            v=z[i-10:i+11]; y=w@v; out.append(y); g=min(abs(y),3.); w-=.02*(g*g-1)*y/max(abs(y),1e-6)*g*v.conj()/(1+(abs(v)**2).sum())
    y=np.array(out); y=y/np.sqrt((abs(y)**2).mean()); r=[]
    for M in (2,4,8):
        # phase and small frequency by the M-th power, in blocks of 100
        yy=y.copy(); F=np.fft.fft(yy**M,8*len(yy)); f=np.fft.fftfreq(8*len(yy)); F[np.abs(f)>.03]=0; f0=f[np.abs(F).argmax()]/M; yy=yy*np.exp(-2j*np.pi*f0*np.arange(len(yy))); m=len(yy)//50*50; yy=yy[:m].reshape(-1,50); p=np.unwrap(np.angle((yy**M).mean(1)))/M; yy=(yy*np.exp(-1j*p)[:,None]).ravel(); q=np.exp(2j*np.pi*np.round(np.angle(yy)*M/2/np.pi)/M); A=(yy.conj()*q).real.mean(); r.append(np.sqrt((abs(yy-A*q)**2).mean()))
    return r
def noise(x): X=np.fft.rfft(x); return np.fft.irfft(np.abs(X)*np.exp(2j*np.pi*rng.random(len(X))),len(x))
SET=[(fc,bd) for bd in (600,1200,1600,2400) for fc in (1200,1650,1700,1800,2100,2400) if not(bd==2400 and fc<1650)]
def ratio(x,st=SET): n=noise(x); return {s:np.array(evm(x,*s))/np.array(evm(n,*s)) for s in st}
def fsk(x,f0,f1,bd):
    t=np.arange(len(x))/fs; n=fs/bd; k=np.ones(max(int(n),1)); p=[np.abs(np.convolve(x*np.exp(-2j*np.pi*f*t),k,"same"))**2 for f in (f0,f1)]; best=0
    for j in np.arange(0,n,n/8):
        i=(j+np.arange(int(len(x)/n)-1)*n).astype(int); u,v=p[0][i],p[1][i]; q=np.maximum(u,v)/(u+v+1e-9); s=u+v; best=max(best,(s*(q>.8)).sum()/s.sum())
    return best
FS={"V.21 low 980/1180, 300":(980,1180,300),"V.21 high 1650/1850, 300":(1650,1850,300),"Bell 103 1070/1270, 300":(1070,1270,300),"Bell 103 2025/2225, 300":(2025,2225,300),"V.23 1300/2100, 1200":(1300,2100,1200),"Bell 202, AX.25 1200/2200, 1200":(1200,2200,1200),"tape 1200/2400, 300":(1200,2400,300),"MPT 1327 1200/1800, 1200":(1200,1800,1200)}
def mkfsk(f0,f1,bd,d):
    n=int(sr/bd*1); b=rng.integers(0,2,int(d*bd)+1); i=(np.arange(int(d*sr))*bd/sr).astype(int); return np.sin(2*np.pi*np.cumsum(np.where(b[i],f1,f0))/sr)
if __name__=="__main__":
    d=6; T=[6,34,48,62,80,116,152,190,245,290,320,345,390,426,480,520,700,770,905,1115]
    for nm,(fc,bd,M,amp) in {"V.22, 1200 Hz 600 Bd 4 phases":(1200,600,4,None),"V.27ter, 1800 Hz 1600 Bd 8 phases":(1800,1600,8,None),"V.29-like, 1700 Hz 2400 Bd 8 phases 2 heights":(1700,2400,8,1.8)}.items():
        y=vorbis(psk(fc,bd,M,d)); print("OURS",nm,"alone: ratio 2/4/8 points",np.round(ratio(lo(y),[(fc,bd)])[(fc,bd)],2),flush=True)
        for db in (10,0,-10):
            o=[]
            for t in (62,152,426,700):
                x=np.array(a[int(t*sr):int((t+d)*sr)],float); s=psk(fc,bd,M,d); n=min(len(x),len(s)); s=s[:n]*x[:n].std()/s.std()*0; s=psk(fc,bd,M,d)[:n]; xb=signal.sosfiltfilt(signal.butter(4,[300,3000],"band",fs=sr,output="sos"),x[:n]); m=vorbis(x[:n]+s/s.std()*xb.std()*10**(db/20)); o.append(ratio(lo(m),[(fc,bd)])[(fc,bd)].min())
            print("   mixed into the right side at %+d dB (300-3000 Hz): best ratio in 4 stretches"%db,np.round(o,2),flush=True)
    C={}
    for t in T:
        r=ratio(lo(np.array(a[t*sr:(t+d)*sr])));
        for s,v in r.items(): C.setdefault(s,[]).append(v.min())
    for s,v in sorted(C.items(),key=lambda z:np.median(z[1])): print("RIGHT SIDE",s,"median ratio %.2f lowest %.2f under 0.6 in %d of %d"%(np.median(v),min(v),sum(q<.6 for q in v),len(v)))

    for nm,p in FS.items():
        o=lo(vorbis(mkfsk(*p,d))); mix=[]
        for db in (0,-10):
            q=[]
            for t in (62,152,426,700):
                x=np.array(a[int(t*sr):int((t+d)*sr)],float); xb=signal.sosfiltfilt(signal.butter(4,[300,3000],"band",fs=sr,output="sos"),x); m=lo(vorbis(x+mkfsk(*p,d)*1.414*xb.std()*10**(db/20))); q.append(fsk(m,*p)/fsk(noise(m),*p))
            mix.append(np.round(q,2))
        r=[]
        for t in T: x=lo(np.array(a[t*sr:(t+d)*sr])); r.append(fsk(x,*p)/fsk(noise(x),*p))
        print("FSK",nm,"ours alone %.2f of noise; mixed 0 dB %s, -10 dB %s; RIGHT SIDE median %.2f highest %.2f"%(fsk(o,*p)/fsk(noise(o),*p),mix[0],mix[1],np.median(r),max(r)),flush=True)
