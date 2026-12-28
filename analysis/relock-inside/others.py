"""Step 4: a steady switch in other soundtracks.  python -B others.py > others.tsv     from the project folder; rules in CHECKS.txt"""
import sys,subprocess,numpy as np
def test(x,SR=11025,ret=False):
    """x: one side. Pieces of 20 s: steadiest rate 2 to 400 a second of the loudness, folded at it"""
    h=SR//1000; e=np.abs(x[:len(x)//h*h].reshape(-1,h)).mean(1); er=SR/h; n=int(20*er); R=[]
    for a in range(0,len(e)-n+1,n):
        v=e[a:a+n]
        if np.median(v)<1e-3: continue
        F=np.abs(np.fft.rfft((v-v.mean())*np.hanning(n),1<<19)); f=np.arange(len(F))*er/(1<<19); s=np.where((f>=2)&(f<=400),F,0); r=f[s.argmax()]; best=(1.,0,0); C=[]
        for _ in range(8): j=s.argmax(); C.append(f[j]); s[max(0,j-60):j+61]=0
        for q in C+[c/2 for c in C]+[c/3 for c in C]:     # the strongest line first; the others only if it shows no switch
            if best[1]>=.05: break
            if q<2: continue
            xs=np.abs(x[a*h:(a+n)*h]); ph=(np.arange(len(xs))*q/SR%1); nb=min(48,int(SR/q/2)); 
            if nb<8: continue
            b=(ph*nb).astype(int); o=np.argsort(b,kind="stable"); c=np.searchsorted(b[o],np.arange(nb+1)); m=np.array([np.median(xs[o[c[i]:c[i+1]]]) for i in range(nb)]); m/=np.median(m)+1e-9; sh=(m<.25).mean()
            if sh>best[1]: best=(m.min(),sh,q)
        R.append((r,)+best)
    return np.array(R)
if __name__=="__main__":
    for l in open("analysis/side-difference/list.tsv"):
        r=l.rstrip("\n").split("\t"); d=float(r[1]); ss=max(0,d/2-300); x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(ss),"-t","600","-i",r[4],"-map","0:a:0","-af","pan=mono|c0=c0","-ar","11025","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4")
        R=test(x) if len(x)>11025*21 else np.zeros((0,4))
        if not len(R): print(r[4].split("/")[-1],"%.0f"%d,0,sep="\t",flush=True); continue
        g=R[R[:,2]>=.05]; q=np.median(g[:,3]) if len(g) else 0; same=(np.abs(g[:,3]/q-1)<.001).sum() if len(g) else 0
        print(r[4].split("/")[-1],"%.0f"%d,len(R),len(g),same,"%.3f"%q,"%.3f"%(np.median(g[:,2]) if len(g) else 0),"SWITCH" if len(R)>=3 and same>=len(R)/2 else "",sep="\t",flush=True)
