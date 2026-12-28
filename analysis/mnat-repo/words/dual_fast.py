"""Is DUAL's machine noise the sentence, played fast? The blur is learned ONLY from the 16 steps between the held letters
(no fast part used), then the sentence is sent through it and laid on the noise. Mark, set before the run: the sentence misses by
less than a quarter of the noise's own spread and by less than half of the best of 2,000 other orders of its letters and gaps,
each tried at all 21 places. Use: python3 dual_fast.py FILE"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30)); c=56.6926; un=.00265; R=1000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",sys.argv[1],"-t","2300","-vn","-af","pan=mono|c0=c0","-ar",str(R),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float)
w=np.hanning(52)[1:-1]; w/=w.sum(); x=np.convolve(x,w,"same")/un
L=[31,35,33,34,35,35,38,38,29,40,27,35,39,35,40]; W="THEREISALWAYSMORE"; per=2919*c
a=int(163.5*R)-int(40*R); r=np.arange(int(130*R),int(140*R)); y=x[r]+50; y2=np.convolve(y,np.ones(5)/5,"same")
# edge T|H: last fall through the middle of 84 and 72 (-44, -56) within the first held letters
z=x[int(131*R):int(136.5*R)]; TH=int(131*R)+[i for i in range(1000,len(z)-1500) if z[i]>-50>=z[i+1] and abs(z[i-900:i-300]+44).max()<.6 and abs(z[i+300:i+900]+56).max()<.6][0]
A=np.mean([x[int(TH+k*per)-int(1500*c):int(TH+k*per)+int(560*c)] for k in range(8,13)],0); D=c/8; n=int(len(A)/D); y=A[(np.arange(n)*D).astype(int)]; k0=1500*8
hold=np.array([ord(z) for z in "".join(a*k for a,k in zip(W[:16],[29]+L))],float)-128
s=np.repeat(hold,8); st=k0-29*8; tp=np.arange(-40,41,2); sel=np.arange(st+60,st+len(s)-60)
M=np.stack([s[sel-st-k] for k in tp],1); G=M.T@M; h=np.linalg.solve(G+1e-4*np.trace(G)/len(tp)*np.eye(len(tp)),M.T@y[sel]); print("held part: miss %.2f steps; sum of the blur %.3f"%(np.sqrt(np.mean((y[sel]-M@h)**2)),h.sum()))
e=k0-(29+2)*8-21*8*3; f=y[e-21*8*60:e].reshape(60,168).mean(0); K=np.zeros(168)
for k,q in zip(tp,h): K[k%168]+=q
FK=np.fft.fft(K); FF=np.fft.fft(f)
def miss(t,anyplace=True):
    v=np.repeat([float(ord(z)-128) for z in t],8); m=np.real(np.fft.ifft(np.fft.fft(v)*FK)); return min((np.sqrt(np.mean((f-np.roll(m,j*8))**2)),j) for j in range(21))
S="THERE IS ALWAYS MORE "; print("spread of the noise %.2f steps; the sentence misses by %.2f at place %d"%(f.std(),*miss(S)))
rng=np.random.default_rng(1); q=sorted((miss("".join(rng.permutation(list(S))))[0]) for _ in range(2000)); print("2,000 other orders: best %.2f, middle %.2f"%(q[0],q[1000])); print("words in another order:",[(t,round(float(miss(t)[0]),2)) for t in ("THERE ALWAYS IS MORE ","MORE IS ALWAYS THERE ","ALWAYS THERE IS MORE ","THERE IS MORE ALWAYS ")]); print("backwards %.2f"%miss(S[::-1])[0])
