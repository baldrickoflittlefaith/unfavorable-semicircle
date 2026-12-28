"""Points (viii), (ix), (x). python -B own_test.py WORK   (after channels.py). OWN TEST files are made in WORK and are not evidence."""
import sys,os,subprocess,numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","overloaded-layers")); from hlib import H,rng
W=sys.argv[1]+"/"; SR=44100; a,L,R=np.fromfile(W+"aligned.f32","f4").reshape(3,-1); n=len(a)
ff=lambda *q: subprocess.run(["ffmpeg","-v","error","-nostdin","-y",*q],check=True)
gate=lambda v: np.sign(v)*(np.convolve(np.abs(v),np.ones(441)/441,"same")>.05); l,r=gate(L).astype("f4")*.95,gate(R).astype("f4")*.95
np.stack([l,r],1).tofile(W+"own.f32"); src=["-f","f32le","-ar","44100","-ac","2","-i",W+"own.f32"]
ff(*src,"-af","pan=mono|c0=0.5*c0+0.5*c1","-c:a","aac","-b:a","32k",W+"own_mono.m4a"); ff(*src,"-c:a","aac","-b:a","96k",W+"own_s1.m4a"); ff("-i",W+"own_s1.m4a","-c:a","aac","-b:a","96k",W+"own_s2.m4a")
def rd(f,c): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",W+f,"-ac",str(c),"-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,c)
m=rd("own_mono.m4a",1)[:n,0]; s=rd("own_s2.m4a",2)[:n]; k=min(len(m),len(s)); m,s=m[:k],s[:k]; M=s.mean(1)
c=[np.corrcoef(m[i:i+SR],M[i:i+SR])[0,1] for i in range(0,k-SR,SR) if m[i:i+SR].std()>.1]; print("OWN TEST: likeness of the folded file with the mean of the stereo file: middle %.4f, lowest %.4f (REVI 0.930, 0.787)"%(np.median(c),min(c)))
def passes(x,q): v=[H(x[i:i+2*SR])[0] for i in range(0,len(x)-2*SR+1,2*SR) if rng(x[i:i+2*SR])>.005]; return "%d of %d"%(sum(z==q for z in v),len(v))
print("  rule H: own mono, three heights in %s stretches; own stereo, two heights: left %s, right %s"%(passes(m,3),passes(s[:,0],2),passes(s[:,1],2)))
ff(*src,"-c:a","aac","-b:a","64k",W+"own_t1.m4a"); ff("-i",W+"own_t1.m4a","-c:a","aac","-b:a","96k",W+"own_t2.m4a"); t=rd("own_t2.m4a",2)[:k]; c=[np.corrcoef(m[i:i+SR],t[i:i+SR].mean(1))[0,1] for i in range(0,k-SR,SR) if m[i:i+SR].std()>.1]; print("  further setting, stereo 64 then 96 kbit/s: likeness middle %.4f, lowest %.4f; two heights: left %s, right %s"%(np.median(c),min(c),passes(t[:,0],2),passes(t[:,1],2)))
def spec(x,w=16384,hop=4410):
    f=np.fft.rfftfreq(w,1/SR); e=60*2**(np.arange(74)/12); b=np.searchsorted(f,e); x=np.pad(x,(w//2,w//2)); P=np.array([np.abs(np.fft.rfft(x[i:i+w]*np.hanning(w)))**2 for i in range(0,len(x)-w,hop)]); return np.log(np.array([P[:,p:max(q,p+1)].mean(1) for p,q in zip(b,b[1:])]).T+1e-3)
def flat(S): S=S-S.mean(1,keepdims=True); return S-S.mean(0)
sl,sr=spec(L),spec(R); A,B=flat(sl[1:281]),flat(sr[1:281]); q=[np.corrcoef(A.ravel(),np.roll(B,j,0).ravel())[0,1] for j in range(280)]; far=q[10:140]+q[140:271]; print("ONE STEREO RECORDING? spectrograms of left and right: in place %.3f; best place %d steps; highest when moved 1 to 14 s %.3f"%(q[0],int(np.argmax(q)),max(far)))
for nm,S in (("left",sl),("right",sr)):
    p=flat(S[304:408]); z=[np.corrcoef(p.ravel(),flat(S[i:i+104]).ravel())[0,1] for i in range(0,177)]; i=int(np.argmax(z)); print("SAME PIECE AGAIN? %s, 30.4-40.8 s: best place %.1f s (%.3f), next over 1 s away %.3f; distance %.1f s"%(nm,i/10,z[i],max(v for j,v in enumerate(z) if abs(j-i)>10),30.4-i/10))
