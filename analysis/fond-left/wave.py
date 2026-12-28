import subprocess,numpy as np,sys,glob
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A="archive-org/unfavorablesemicircle_201912/youtube2/"
def rd(f,a,t): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(t),"-i",f,"-map","0:a","-f","f32le","-ac","2","-ar","44100","-"],capture_output=True).stdout,"f4").reshape(-1,2)
x=rd(A+"FOND 0-3a9LSIXuKNc.webm",300,60)[:,0]
print("histogram",np.histogram(x,np.linspace(-1.2,1.2,13))[0]/len(x))
ac=np.fft.irfft(np.abs(np.fft.rfft(x-x.mean(),2*len(x)))**2)[:len(x)]; ac/=ac[0]; top=[k for k in np.argsort(-np.abs(ac[200:]))[:400]+200]; seen=[]
for k in top:
    if all(abs(k-j)>50 for j in seen): seen.append(k)
print("strongest repeats (lag, r)",[(int(k),round(float(ac[k]),3)) for k in seen[:6]])
whole=rd(A+"FOND 0-3a9LSIXuKNc.webm",0,1700)[::4,0]
for n in ("FEND 0","FEND 12","FEND 2"):
    f=glob.glob(A+n+"-*.webm")[0]
    for c in (0,1):
        y=rd(f,400,30)[::4,c]; y=y-y.mean()
        if y.std()<1e-4: print(n,"LR"[c],"silent"); continue
        N=2**int(np.ceil(np.log2(len(whole)+len(y)))); r=np.fft.irfft(np.fft.rfft(whole,N)*np.conj(np.fft.rfft(y,N)),N); r/=np.linalg.norm(y)*whole.std()*len(y)**.5; k=np.abs(r).argmax(); print(n,"LR"[c],"best likeness %.3f at %.1f s"%(r[k],k/11025))
fig,a=plt.subplots(3,1,figsize=(14,9)); a[0].plot(x[:44100//4]); a[1].plot(x[:3000]); 
P=np.abs(np.fft.rfft(x[:2**21]))**2; F=np.fft.rfftfreq(2**21,1/44100); e=np.geomspace(1,22050,300); a[2].semilogx(e[:-1],[10*np.log10(P[(F>=l)&(F<h)].mean()+1e-9) for l,h in zip(e,e[1:])]); plt.savefig(sys.argv[1])
