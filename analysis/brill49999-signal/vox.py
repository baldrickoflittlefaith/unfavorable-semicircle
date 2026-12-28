import numpy as np, subprocess, glob, os, sys
S=__import__("os").environ["B49999"]+"/"; P=str(__import__("pathlib").Path(__file__).resolve().parents[2])+"/"; sr=44100
ST=np.array([16*1.1**i for i in range(49)]).astype(int); AD=[-1,-1,-1,-1,2,4,6,8]
def oki(b):
    n=np.empty(2*len(b),"u1"); n[::2]=b>>4; n[1::2]=b&15; p=0; i=0; o=np.empty(len(n))
    for k,c in enumerate(n):
        s=ST[i]; d=s>>3
        if c&1: d+=s>>2
        if c&2: d+=s>>1
        if c&4: d+=s
        p=max(-2048,min(2047,p-d if c&8 else p+d)); i=max(0,min(48,i+AD[c&7])); o[k]=p/2048
    return o
def up(v,gain=.25):
    n=len(v); m=int(n*sr/5000); F=np.fft.rfft(v); G=np.zeros(m//2+1,complex); G[:len(F)]=F; y=np.fft.irfft(G,m)*m/n; y=y*gain/max(np.abs(y).max(),1e-9); return y
def vorbis(y):
    a=np.c_[y,y].astype("<f4").tobytes(); q=subprocess.run("ffmpeg -v error -f f32le -ar 44100 -ac 2 -i - -c:a libvorbis -b:a 112k -f ogg - | ffmpeg -v error -i - -f f32le -ac 1 -",shell=True,input=a,capture_output=True).stdout; return np.frombuffer(q,"<f4").astype(float)
def slope(y):
    n=4096; k=len(y)//2048-1; X=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y-y.mean(),n)[::2048]*np.hanning(n)))**2; p=X.mean(0); f=np.fft.rfftfreq(n,1/sr)
    from scipy.ndimage import median_filter
    p=np.minimum(p,4*median_filter(p,31)); L=lambda a,b:10*np.log10(p[(f>=a)&(f<b)].mean()); return L(1400,2200)-L(200,1000)
def load(path,t,d,ch=1):
    q=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-t",str(d),"-i",path,"-map","0:a:0","-ar","44100","-ac","2","-f","f32le","-"],capture_output=True).stdout; return np.frombuffer(q,"<f4").reshape(-1,2)[:,ch].astype(float)
if __name__=="__main__":
    a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]
    print("layer A:",["%.1f"%slope(np.array(a[int(t*sr):int((t+13)*sr)],float)) for t in (14,132,805,1047)])
    b=sorted(glob.glob(P+"brine/*0*.webm")+glob.glob(P+"brine/*"))[0]; print("BRINE file",os.path.basename(b),"%.1f"%slope(load(b,75,13)),"%.1f"%slope(load(b,10,13)))
    h=glob.glob(P+"one-offs/second-channel/*HARVEST*")[0]; print("HARVEST",["%.1f"%slope(load(h,t,13)) for t in (2000,6000,12000,16000,20000)])
    fs=glob.glob(S+"../lockico/hs/9786.exe")+glob.glob(S+"../lockright/work/DOOM3.exe")+sorted([p for p in glob.glob("/usr/lib/lib*.so.*") if os.access(p,os.R_OK)],key=lambda p:-os.path.getsize(p))[2:40:8]+[P+"wiki/pages/sound/handshake.md",P+"sources/community-wiki/docs/BRILL49999_composite.png",P+"viewer/composites/one-offs/brill-49999-long.rgb",P+"analysis/season15/ue4/vocab.pkl",S+"a.f32"]
    rng=np.random.default_rng(0); B=[];V=[]
    for q in fs:
        d=np.memmap(q,"u1",mode="r"); n=min(len(d),65000)
        for frac in (.15,.6,.85):
            i=int((len(d)-n)*frac); u=np.array(d[i:i+n]); s1=slope(vorbis(up(u.astype(float)/128-1))); s2=slope(vorbis(up(oki(u[:n//2])))); B.append(s1);V.append(s2)
            print("ours %-28s at %.2f bytes %.1f VOX %.1f"%(os.path.basename(q)[:28],frac,s1,s2),flush=True)
    print("bytes range",round(min(B),1),round(max(B),1),"VOX range",round(min(V),1),round(max(V),1))
