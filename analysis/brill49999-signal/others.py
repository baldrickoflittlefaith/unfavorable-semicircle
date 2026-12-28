import numpy as np, subprocess, glob, os, sys
P=str(__import__("pathlib").Path(__file__).resolve().parents[2])+"/"; sr=44100; D=10; N=1<<20; w=np.hanning(D*sr); H=np.arange(1,13)
G=["one-offs/second-channel/*49999-D9*","one-offs/second-channel/*HARVEST*","one-offs/second-channel/*RAPID*","one-offs/second-channel/*FOLD*","one-offs/second-channel/LONE*","one-offs/second-channel/JALV*","one-offs/second-channel/RELOCK*","one-offs/*/*RUN*","one-offs/*/*DDR*","one-offs/*/*574016*","brine/BRINE [0-9]*webm"]
fs=[]
for g in G: fs+=sorted(glob.glob(P+g))
fs+=sorted(glob.glob(P+"**/*DUAL 0*",recursive=True))[:1]+sorted(glob.glob(P+"**/*MOTH 0*",recursive=True))[:1]+sorted(glob.glob(P+"one-offs/first-channel/*LOCK*"))[:1]
def comb(R,df,base):
    F=base*H; F=F[(F<1800)&(F>25)]
    if len(F)<3: return 0
    i=np.round(F/df).astype(int); return np.exp(np.log(np.maximum.reduce([R[i+d] for d in (-2,-1,0,1,2)])).mean())
for f in dict.fromkeys(fs):
    if not f.lower().endswith((".webm",".mp4",".mkv",".m4a",".opus")): continue
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout or 0); K=min(12,max(1,int(d/D))); T=np.linspace(0,max(d-D-.5,0),K) if "49999" not in f else np.array([2,112,120,362,368,866,911,1064,300,500,700,1100.]); hit={}
    for t in T:
        q=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-t",str(D),"-i",f,"-map","0:a:0","-ar",str(sr),"-ac","2","-f","f32le","-"],capture_output=True).stdout; x=np.frombuffer(q,"<f4").reshape(-1,2).astype(float)
        if len(x)<D*sr-3000: continue
        for c in (0,1):
            y=np.zeros(D*sr); m=min(len(x),D*sr); y[:m]=x[:m,c]
            if y.std()<1e-4: continue
            X=np.abs(np.fft.rfft((y-y.mean())*w,N))**2; k=80000; R=X[:k]/(np.repeat([np.median(X[max(0,i-400):i+400]) for i in range(0,k,200)],200)+1e-30); df=sr/N
            for r in (5000,2500,2400,1500):
                for n in (28,68):
                    s=comb(R,df,r/n); wr=max(comb(R,df,r/n*e) for e in (.957,.973,.9863,1.0137,1.029,1.041))
                    if s>15 and s>4*wr: hit.setdefault((r,n,"LR"[c]),[]).append((round(float(t)),int(s)))
    print(os.path.basename(f)[:40],"pieces",len(T),{k:v[:5] for k,v in hit.items() if len(v)>1} or "none",flush=True)
