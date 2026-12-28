"""Does CLEAN's looping right channel spell the claimed 21 characters?   python3 -I clean_words.py VIDEO
Measures the exact length of the loop from its strongest harmonics, keeps the ten harmonics that 21 characters can have, and compares the values at every possible starting instant
with the claimed text, and with 3,000 shuffles of the same characters given the same freedom."""
import sys,subprocess,numpy as np
T="...stabilitory...gold"; t=np.array([ord(c) for c in T],float); SR=44100; P=3087
b=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-map","a:0","-ar",str(SR),"-f","f32le","-ac","2","-af","pan=stereo|c0=c0|c1=c1","-"],capture_output=True).stdout
x=np.frombuffer(b,"<f4").reshape(-1,2)[:,1].astype(float)*128+128
print("loudness of each minute (spread in bytes):",[round(float(x[i:i+SR*60].std()),1) for i in range(0,len(x)-SR*30,SR*60)])
rng=np.random.default_rng(1); S=np.array([rng.permutation(t) for _ in range(3000)])
def period(k,N=SR*30):
    """length of the loop: the comb of ten harmonics that holds the most energy in 30 seconds"""
    s=(x[k:k+N]-x[k:k+N].mean())*np.hanning(N); F=np.abs(np.fft.rfft(s,4*N))**2; best=max((sum(F[int(round(h*4*N/q))] for h in range(1,11)),q) for q in np.arange(3060,3115,.05)); return best[1],best[0]/F.sum()*4*1.5
def curve(at):
    k=int(len(x)*at); q,_=period(k); N=int(round(q*100)); n=np.arange(N); w=np.hanning(N); w/=w.sum(); s=x[k:k+N]
    C=np.array([(s*w*np.exp(-2j*np.pi*h*n/q)).sum() for h in range(11)]); P=int(round(q)); ph=np.arange(P); V=np.zeros((P,21)); H=np.arange(1,11)
    for j in range(21): V[:,j]=C[0].real+2*np.real(np.exp(2j*np.pi*np.outer(ph+j*q/21,H)/q)@C[1:])
    print(f"at {at:.2f}: loop {q:.2f} samples = {21*SR/q:.3f} characters a second; harmonics",np.round(np.abs(C[1:]),1).tolist()); return V
for at in (.1,.5,.85):
    V=curve(at); e=np.sqrt(((V-t)**2).mean(1)); i=int(e.argmin()); v=V[i]
    sh=np.array([np.sqrt(((V[::21]-s)**2).mean(1)).min() for s in S])
    print(f"at {at:.2f}: typical miss {e[i]:.2f} | shuffles: best {sh.min():.2f}, middle {np.median(sh):.2f}")
    print("   ",np.round(v,1).tolist()); print("    reads","".join(chr(int(round(q))) for q in v),"| claimed",T)
