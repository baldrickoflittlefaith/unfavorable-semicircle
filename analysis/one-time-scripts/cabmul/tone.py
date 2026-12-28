import numpy as np,sys,subprocess,glob
S,T=sys.argv[1:]; d=np.load(S+"/cab.npz"); s=np.load(S+"/cab_sym.npy"); n=d["n"]
for k in range(19):
    num=int(n[np.where(s[n]==k)[0][0]]); f=glob.glob(f"{T}/CAB series/*CAB {num} - *")[0]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","44100","-ac","2","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)[:,0]
    N=8192;w=np.hanning(N);r=[]
    for j in range(0,len(a)-N,11025):
        F=np.abs(np.fft.rfft(a[j:j+N]*w));fr=np.arange(len(F))*44100/N;m=(fr>4000)&(fr<13500);F=F*m
        i=F.argmax();med=np.median(F[m]); r.append(f"{fr[i]/1000:.2f}" if F[i]>25*med and F[i]>1 else "  . ")
    print(chr(65+k),"eeeedqcuesnnuscesoq?es"[0:0]," ".join(r))
