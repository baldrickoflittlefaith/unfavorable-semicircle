"""Is the second word of CLEAN's right channel "gold" or "hold"? One round is 21 characters of 147 samples, so its
sound has 10 overtones and a mean, and nothing else below 150 Hz. The 10th (142.9 Hz) is weakened by an unknown
amount, so it is left free; the mean, a common gain and overtones 1 to 9 are compared with each word.
Every letter a to z is tried in the place in question. Use: python3 hold_gold.py FILE..."""
import subprocess,sys,numpy as np
P=3087
def load(p):
    return 128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
for p in sys.argv[1:]:
    x=load(p); st=lambda w:np.repeat([ord(c) for c in w],147).astype(float)
    print(p.split("/")[-1]); allr=[]
    for part in range(8):
        # long stretches that do not cross a break: 2029 characters each, take rounds 5..90 after a break
        t0=int(44100*0.68)+int(2029*147*(5+16*part)); best=None
        # find where the loop is undisturbed: 80 rounds with the least spread
        c=[]
        for s in range(0,2029*147,147*21*4):
            q=x[t0+s:t0+s+P*80]; 
            if len(q)<P*80: break
            q=q.reshape(80,P); c.append((q.std(0).mean(),s))
        if not c: break
        sd,s=min(c); a=x[t0+s:t0+s+P*80].reshape(80,P).mean(0); F=np.fft.rfft(a)/P
        k=np.arange(1,10); res={}
        for ch in "abcdefghijklmnopqrstuvwxyz":
            v=np.array([ord(z) for z in "stabilitory..."+ch+"old..."],float); G=np.fft.fft(v)/21
            b=(9,)
            for sh in np.arange(0,P,3):      # place in the round
                g=G[k]*np.exp(-2j*np.pi*k*sh/P); m=np.sqrt(2*(np.abs(F[k]-g)**2).sum()+ (F[0].real-G[0].real)**2)
                if m<b[0]: b=(m,sh)
            res[ch]=b[0]
        o=sorted(res,key=res.get)[:4]; allr.append(res); print("  part %d spread %.2f "%(part,sd),"  ".join("%sold %.3f"%(z,res[z]) for z in o))
    m={z:np.mean([r[z] for r in allr]) for z in allr[0]}; print("  mean:","  ".join("%sold %.3f"%(z,m[z]) for z in sorted(m,key=m.get)[:4]))
