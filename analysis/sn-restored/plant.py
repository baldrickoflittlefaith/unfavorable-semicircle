"""120 references put by us through the filter into the eight soundtracks. python -B plant.py"""
from lib import *; import random
K=pickle.load(open(W/"refs.pkl","rb")); random.seed(7); f,g=gain(); S=[]; seg={}
for q in range(120):
    while 1:
        i=random.randrange(len(K)); st=random.randrange(-96,49)/4; k=random.choice(EIGHT); c=random.randrange(2); a=random.uniform(2,175); sp=2**(st/12)*(1.132 if K[i]["k"]=="RATE" else 1); x=K[i]["x"]
        if len(x)/SR/sp>.22: break
    n=int(.24*SR); t=np.arange(n)*sp; F=np.fft.rfft(x,65536); F[int(2300/sp/SR*65536):]=0; u=np.fft.irfft(F,65536*4)*4; v=np.interp(t*4,np.arange(len(u)),u); v[len(x):]=0; v=shape(np.pad(v,2000),lambda z:np.interp(z,f,g),SR)[2000:-2000]; S.append((i,st,k,c,a,v/v.std()))
out=[]
for lev in (6,0,-6):
    for j,(i,st,k,c,a,v) in enumerate(S):
        y=resample_poly(low(k)[c][int((a-1)*FS):int((a+1.4)*FS)],8,1).astype(np.float32); o=SR; r=y[o:o+len(v)].std()+1e-4; y[o:o+len(v)]+=v*r*10**(lev/20); m=abs(y).max(); y=y/max(1,m)
        b=subprocess.run(["ffmpeg","-nostdin","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libvorbis","-q:a","4","-f","ogg","-"],input=y.tobytes(),capture_output=True).stdout
        d=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i","-","-ar",str(SR),"-ac","1","-f","f32le","-"],input=b,capture_output=True).stdout,"<f4"); out.append(dict(cls="plant",group=str(j),k=k,side="LR"[c],a=1.01,d=.2,L=.2,x=restore(resample_poly(d,1,8).astype(np.float32)),lev=lev,ref=i,st=st))
pickle.dump(dict(S=out),open(W/"plants.pkl","wb")); print(len(out))
