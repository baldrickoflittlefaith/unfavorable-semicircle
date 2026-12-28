"""Controls C1 to C3: three copies of a 6 s sound over (1) three different passages of another soundtrack, (2) noise coloured like B, (3) noise with a loop of 1.7 s in it; overloaded, slowed 51.4155 times, saved as Vorbis.
python -B control.py WORK > control.txt"""
import os,sys,subprocess,json,numpy as np; from scipy.fft import rfft,irfft
from filllib import fill,rate
W=sys.argv[1]+"/"; H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(os.path.dirname(H))+"/"; R=48000; Q=51.4155042; n=6*R; g=np.random.default_rng(23)
def snd(f,t,d): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t",str(d+1),"-i",P+f,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,"f4").astype(float)[:int(d*R)]
two=lambda x:np.where(x-np.median(x)>=0,1,-1)
a=two(snd("one-offs/second-channel/RETIO-80pIrtSdFsU.webm",60,6)); B=np.load(W+"B.npy")[:7776952]
F=np.abs(rfft(B[2000000:2000000+3*n].astype(float))); col=np.convolve(F,np.ones(200)/200,"same"); noise=lambda: irfft(rfft(g.normal(size=3*n))*col,3*n)
u=noise(); l=noise()[:int(1.7*R)]; hid=np.tile(l/l.std(),12)[:3*n]
CH={"C1 another soundtrack":two(snd("stabilitory-newing-BROTHER/⊕ BROTHER 12-zTUenulqeQ0.webm",20,18)),"C2 noise":two(u),"C3 noise with a loop":two(noise()/u.std()+hid)}
for nm,b in CH.items():
    s=np.tile(a,3)*.4785+b*.4785; m=int(len(s)*Q*44100/48000); m-=m%2; X=rfft(s); Y=np.zeros(m//2+1,complex); Y[:len(X)]=X; y=irfft(Y,m)*m/len(s); y=np.clip(y,-1,1)
    (y*32767).astype("i2").tofile(W+"ctl0.s16"); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","s16le","-ar","44100","-ac","1","-i",W+"ctl0.s16","-c:a","libvorbis","-b:a","63k",W+"ctl.ogg"],check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",W+"ctl.ogg","-f","s16le","-ac","1",W+"ctl.s16"],check=True)
    out=subprocess.run([sys.executable,"-B",H+"/values.py",sys.argv[1],"ctl"],capture_output=True,text=True).stdout.split("\n")[0]; v=np.fromfile(W+"ctlv.f4","f4"); C=json.load(open(W+"ctlclock.json"))
    k=int(round(C["phase"])); best=max(range(-3,4),key=lambda o:np.mean(np.round(v[1000+o:200000+o]/2)*2==(np.tile(a,3)+b)[1000:200000])); z=np.zeros(3*n); q=v[max(0,best):][:3*n]; z[max(0,-best):max(0,-best)+len(q)]=q[:3*n-max(0,-best)]; t=(2*np.clip(np.round(z/2),-1,1)).astype(int); Y3=t.reshape(3,n)
    c=[np.mean((Y3[i]!=Y3[j])[(np.abs(Y3[i])==2)&(np.abs(Y3[j])==2)]) for i,j in ((0,1),(0,2),(1,2))]
    ca=cb=1.
    for _ in range(3): A,fr,bad,_,_,_=fill(Y3,ca,cb); Bs=np.concatenate([y-A for y in Y3]); ca,cb=-np.log(rate(A)),-np.log(rate(Bs))
    Bs=np.clip(Bs,-1,1); lk=lambda x,y:np.mean(x*y)/np.sqrt(np.mean(x*x)*np.mean(y*y))
    print(nm,"|",out.split(";")[0],"\n   contradictions of the copies %.3f%%; common part: likeness with the true one %.3f, with the changing ones %+.3f; changing part: with the true one %.3f, with the common one %+.3f"%(100*max(c),lk(A,a),np.mean(A*b[:n]),lk(Bs,b),np.mean(Bs*np.tile(a,3))))
    # loops in the changing part
    x=Bs.astype(float); N=1<<21; X=rfft(x-x.mean(),N); p=np.abs(X)**2; h=800; cc=np.r_[0,np.cumsum(p)]; i=np.arange(len(p)); X/=np.sqrt((cc[np.minimum(i+h,len(p))]-cc[np.maximum(i-h,0)])/(2*h)+1e-9); f=i*R/N; X[(f<60)|(f>12000)]=0; r=irfft(np.abs(X)**2); r/=r[0]; w=r[int(.25*R):3*n]; j=np.argsort(w)[::-1]; print("   likeness with itself later: highest %.3f at %.4f s; the usual size of such values %.4f"%(w[j[0]],j[0]/R+.25,w.std()))
