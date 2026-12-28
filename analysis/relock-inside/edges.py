"""Exact edges of RELOCK's cuts, by sample.  python -B edges.py RELOCK.webm   (also imported by the others)"""
import subprocess,sys,numpy as np
SR=44100; P=SR/61
def load(f,ss=None,t=None,ch=2):
    a=["ffmpeg","-nostdin","-v","error","-threads","1"]+(["-ss",str(ss)] if ss is not None else [])+(["-t",str(t)] if t else [])+["-i",f,"-map","0:a:0","-ac",str(ch),"-ar",str(SR),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,ch)
def profile(x,k0,k1,n=1446,org=0.):
    """middle loudness by phase, half samples"""
    i=np.arange(int(k0*P+org),min(int(k1*P+org),len(x))); b=(((i-org)/P%1)*n).astype(int); e=np.abs(x[i]); o=np.argsort(b,kind="stable"); c=np.searchsorted(b[o],np.arange(n+1))
    return np.array([np.median(e[o[c[j]:c[j+1]]]) for j in range(n)])
def edges(m):
    """start, end of the silence in samples (phase), from the middle loudness"""
    n=len(m); s=n/P; h=np.median(m)/2; q=np.convolve(np.r_[m[-3:],m,m[:3]],np.ones(5)/5,"valid")[1:-1]; low=q<h; j=np.flatnonzero(low); c=int(np.angle(np.exp(2j*np.pi*j/n).sum())/2/np.pi*n)%n
    a=c; 
    while low[(a-1)%n]: a-=1
    b=c
    while low[(b+1)%n]: b+=1
    return a/s,(b+1)/s,m[(c+np.arange(-10,11))%n].mean()/np.median(m)
if __name__=="__main__":
    x=load(sys.argv[1]); print("samples",len(x),"periods",len(x)/P,"largest",abs(x).max(0))
    for c in (0,1):
        A=[]
        for a in range(0,1650,150):
            m=profile(x[:,c],a*61,(a+150)*61); A.append(edges(m))
        A=np.array(A); print("side",c,"start",A[:,0].round(2).tolist(),"\n   end",A[:,1].round(2).tolist(),"\n   floor",A[:,2].round(3).tolist(),"\n   length",(A[:,1]-A[:,0]).mean().round(2),"spread",(A[:,1]-A[:,0]).std().round(2))
    m=profile(x[:,0],0,100650); s,e,_=edges(m); print("all, left:",round(s,2),round(e,2),"length",round(e-s,2),"= share",round((e-s)/P,4)); r=m/np.median(m)
    for nm,q in(("start",s),("end",e)): j=(int(q*2)+np.arange(-24,25,2))%1446; print(nm,"-12..12 samples:",r[j].round(2).tolist())
