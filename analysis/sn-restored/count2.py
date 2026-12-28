"""The step of the count, with repeats laid to a tenth of a sample, and lists made by us for comparison. python -B count2.py"""
from count_fit import *; from sample import lay, peaks
F=375.84; L=int(.9*FS)
def shift(x,d): X=sf.rfft(x); return sf.irfft(X*np.exp(2j*np.pi*np.arange(len(X))/len(x)*d).astype(np.complex64),len(x))
def cut(x,places,y,rounds=3):
    "average of x at the places, each laid to a tenth of a sample on y"
    S=[x[i-50:i+L+50] for i in places if i>=50 and i+L+50<=len(x)]
    for _ in range(rounds):
        out=[]
        for s in S: c=[(float(np.dot(q:=shift(s,d)[50:-50],y))/np.sqrt(q@q),d) for d in np.arange(-3,3.01,.1)]; d=max(c)[1]; q=shift(s,d)[50:-50]; out.append(q*(q@y)/(q@q))
        y=np.mean(out,0)
    return y,np.array(out)
def step(y,ph=5,r0=100,r1=191):
    n=int(.89*F); A=read(y,FS,32*F,0,n*32,2300).reshape(n,32); j=[(ph+4+k)%32 for k in range(9)]+[(ph+20+k)%32 for k in range(9)]; a=A[:,ph]-np.median(A[:,j],1); i=np.arange(r0,r1); s,c=np.polyfit(i,a[r0:r1],1); w=np.arange(180,205); J=w[int(np.argmin(np.diff(a[180:205])))]+.5; zero=-c/s; jump=a[int(J-3.5):int(J+.5)].mean()-a[int(J+.5):int(J+3.5)].mean(); return 128/(J-zero),256*s/(jump+3.5*s),J,zero
if __name__=="__main__":
    R={k:np.load(W/f"rest-{k}.npy")[1] for k in (5,4)}; y=np.load(W/"sample.npy"); al={}; 
    for k in (5,4): p=[i for i,v in peaks(lay(y,R[k]),.6,L//2)]; al[k]=cut(R[k],p,y); print("⊕BROTHER",k,"R:",len(al[k][1]),"repeats; step without a scale %.3f, by the jump %.3f; jump after row %.1f, zero at row %.1f"%step(al[k][0]),flush=True)
    Q=np.concatenate([al[5][1],al[4][1]]); b=np.array([step(Q[rng.integers(0,len(Q),len(Q))].mean(0))[:2] for _ in range(200)]); m=Q.mean(0); np.save(W/"sample2.npy",m); print("all: %.3f, %.3f; repeats drawn anew 200 times, middle 95%%: %s"%(*step(m)[:2],np.round(np.percentile(b,(2.5,97.5),axis=0).T,3).tolist()))
    x=decode(path(5))[1].astype(np.float32); f,g=gain(); amp=m.std()*0
    P=[int(t*FS) for t in np.arange(4.0,58,.93)][:58]; rate=8*F
    for st in (1.,.9,1.12):
        n0=128-round(98.5*st); v=np.zeros((334,8)); v[94:200,0]=sg(np.round(n0+st*np.arange(106))); u=np.repeat(v.ravel(),1); N=1<<18; t=np.arange(int(.89*SR)); s=np.zeros(N,np.float32)
        q=t/SR*rate; k0=q.astype(int); fr=q-k0; uu=np.r_[u,np.zeros(20)]; s[:len(t)]=uu[k0]*(1-fr)+uu[k0+1]*fr; s=shape(s,lambda z:np.interp(z,f,g),SR)[:len(t)+2000]                                                 # joined by lines, as a sampler does
        low_=restore(resample_poly(s,1,8).astype(np.float32)); s*=np.abs(m[int(.45*FS):int(.52*FS)]).max()/np.abs(low_).max(); z=x.copy(); off=rng.uniform(0,8,len(P))
        for p,o in zip(P,off): a=int(p*8+o); z[a:a+len(s)]+=s
        b=subprocess.run(["ffmpeg","-nostdin","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libvorbis","-q:a","4","-f","ogg","-"],input=z.tobytes(),capture_output=True).stdout
        d=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i","-","-ar",str(SR),"-ac","1","-f","f32le","-"],input=b,capture_output=True).stdout,"<f4"); r=restore(resample_poly(d,1,8).astype(np.float32)); c,o=cut(r,P,low_[:L]*1.); e=[]
        for ph in range(0,32):
            try: e.append((float(np.corrcoef(read(c,FS,32*F,0,100*32,2300).reshape(100,32)[:,0],np.arange(100))[0,1]),ph))
            except Exception: pass
        A=read(c,FS,32*F,0,334*32-32,2300).reshape(-1,32); ph=int(np.argmax(A[110:190].mean(0))); w=np.array([step(o[rng.integers(0,len(o),len(o))].mean(0),ph)[:2] for _ in range(100)]); print("ours, step %.2f: read as %.3f, %.3f; middle 95%% %s (place %d)"%(st,*step(c,ph)[:2],np.round(np.percentile(w,(2.5,97.5),axis=0).T,3).tolist(),ph),flush=True)
