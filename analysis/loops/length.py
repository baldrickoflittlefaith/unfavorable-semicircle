"""Step 2: exact delay at the file's own rate.  LOOPS=workfolder python -B length.py CASES > lengths.txt     CASES: ID, channel (L R M D), length s, from s, to s, tolerance s (one loop per line; the loop runs from 'from' to 'to')
Every 3 s piece (up to 40, evenly placed) against the place one, two, ... turns later; peak of the evened correlation, parabola between samples; straight line through delay against number of turns."""
import os,sys,subprocess,json,numpy as np; from scipy.fft import rfft,irfft; W=os.environ["LOOPS"]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; F={}
for f in ("list.tsv","ctl.tsv"):
    for l in open(W+f): r=l.rstrip("\n").split("\t"); F[r[0]]=r[4]
def load(k,c,a,b):
    f=F[k]; f=f if f[0]=="/" else P+f; q=json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=sample_rate,channels","-of","json",f],capture_output=True).stdout)["streams"][0]; sr=int(q["sample_rate"]); ch=int(q["channels"])
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-af","atrim=start=%f:end=%f"%(a,b),"-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,ch); return sr,(x[:,0] if c in "LM" else x[:,1] if c=="R" else x[:,0]-x[:,1])
def even(X,sr,n):
    f=np.arange(len(X))*sr/n; h=max(2,int(20*n/sr)); a=np.abs(X)**2; c=np.r_[0,np.cumsum(a)]; i=np.arange(len(a)); lo=np.maximum(i-h,0); hi=np.minimum(i+h+1,len(a)); m=(c[hi]-c[lo])/(hi-lo); w=m/(m+1e-4*m.max()); X=X/np.sqrt(m+1e-30)*w; X[(f<30)|(f>16000)]=0; return X
def lag(x,sr,p,D,w,M):
    """x[p:p+M] against x near p+D: delay, likeness (plain)"""
    a=x[p:p+M]; q=p+int(round(D)); w=min(w,M//4); b=x[q:q+M]
    if len(b)<M or a.std()<1e-5 or b.std()<1e-5: return None
    A,B=rfft(a*np.hanning(M),2*M),rfft(b*np.hanning(M),2*M); r=irfft(even(B,sr,2*M)*np.conj(even(A,sr,2*M))); z=np.r_[r[-w:],r[:w+1]]; k=int(z.argmax())
    if k in (0,2*w): return None
    y=z[k-1:k+2]; d=q-p+k-w+(y[0]-y[2])/(2*(y[0]-2*y[1]+y[2])); s=q+k-w; b=x[s:s+M]
    return (d,float(np.corrcoef(a[:len(b)],b)[0,1])) if s>=0 and len(b)>M//2 else None
if __name__=="__main__":
    for l in open(sys.argv[1]):
        if l[0]=="#" or not l.strip(): continue
        k,c,T,a,b,tol=l.split("\t")[:6]; T,a,b,tol=map(float,(T,a,b,tol)); sr,x=load(k,c,a,b); M=min(1<<17,int(max(T,.4)*sr)); n=len(x); t=[]; nm=F[k].split("/")[-1][:26]
        turns=(n-M)/(T*sr); K=[1,2,3,4,6,8,12,16,24,32,48,64,96,128]; est=T*sr; w=int(tol*sr)
        for m in K:
            if m>turns: break
            g=[lag(x,sr,p,m*est,max(w,20),M) for p in np.linspace(0,n-M-m*est-w-2,min(40,max(3,int((n-M-m*est)/M*2)))).astype(int) if p>=0]; g=[u for u in g if u]
            if not g: break
            d=np.array([u[0] for u in g]); r=np.array([u[1] for u in g]); o=r>=.5*np.percentile(r,90); md=np.median(d[o]); ok=o&(np.abs(d-md)<max(2,.0005*sr)); sp=np.std(d[ok])/np.sqrt(max(1,ok.sum())); t.append((m,md,max(sp,.01),np.median(r[ok]) if ok.any() else 0,ok.sum(),len(g)))
            if (ok.sum()<.4*len(g) or ok.sum()<3) and m>1: t.pop(); break
            if not ok.any(): t.pop(); break
            est=md/m
        if not t: print(nm,c,T,"nothing"); continue
        q=np.array(t); L=(q[:,0]*q[:,1]/q[:,2]**2).sum()/(q[:,0]**2/q[:,2]**2).sum(); e=1/np.sqrt((q[:,0]**2/q[:,2]**2).sum()); res=np.abs(q[:,1]-q[:,0]*L).max(); e=max(e,.01/q[-1,0]); o=[]
        for R in (44100,48000,22050,11025,8000): v=L*R/sr; ev=e*R/sr; o.append("%d: %.3f%s"%(R,v,"*" if abs(v-round(v))<3*ev+1e-3 and ev<.05 else ""))
        print("%s\t%s\t%d Hz\tlength %.7f s +- %.7f = %.4f +- %.4f samples\tturns apart 1..%d, worst off the line %.3f\tlikeness %.3f\tplaces agreeing %s\t%s"%(nm,c,sr,L/sr,e/sr,L,e,q[-1,0],res,q[0,3]," ".join("%d/%d"%(u[4],u[5]) for u in t)," ".join(o)),flush=True)
