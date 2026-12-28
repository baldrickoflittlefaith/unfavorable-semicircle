"""Is the long recording REDLOC's sound, slowed? python redloc.py > redloc.txt"""
from lib import *; rng=np.random.default_rng(3)
def dec(f,sr=8820): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
def even(y): y=irfft(flat(rfft(y),len(y)),len(y)); return env(y,.05*y.std())
x=recording("long"); X=even(resample(x,int(round(len(x)/8820*R)))); L=4*R; A=list(np.linspace(6,540,24)); PC=[X[int(a*R):int(a*R)+L]/np.linalg.norm(X[int(a*R):int(a*R)+L]) for a in A]
def scan(src,qs,off,slack):
    """for each speed: pieces' best score near the line, place, backwards best"""
    o=[]
    for q in qs:
        n=int(round(len(src)*q)); n5=next_fast_len(n); y=resample(np.pad(src,(0,int(round((n5-n)/q)))),int(round((len(src)+int(round((n5-n)/q)))*q*R/8820))); y=even(y); s=[];p=[];b=[]
        for a,c in zip(A,PC):
            i0=max(0,int((a+off-slack)*R)); w=y[i0:i0+L+int(2*slack*R)]
            if len(w)<L+10: s.append(0);p.append(0);b.append(0); continue
            m=next_fast_len(len(w)); e=np.cumsum(np.r_[0.,w**2]); e=np.sqrt(e[L:]-e[:-L]); W_=rfft(w,m); r=irfft(W_*rfft(c,m).conj(),m)[:len(e)]/e; k=int(np.abs(r).argmax()); s.append(float(r[k])); p.append((i0+k)/R-a); b.append(float(np.abs(irfft(W_*rfft(c[::-1],m).conj(),m)[:len(e)]/e).max()))
        o.append((q,np.array(s),np.array(p),np.array(b)))
    return o
if __name__=="__main__":
    for nm,f,q0 in (("REDLOC","one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm",2.05),("DELOCK","one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4",3.12)):
        s=dec(f); print(nm,"%.2f s; the long recording lasts %.2f s, ratio %.4f"%(len(s)/8820,len(x)/8820,len(x)/len(s)))
        o=scan(s,np.arange(.99,1.0101,.0005 if nm=="REDLOC" else .0005)*q0,0 if nm=="REDLOC" else 0,4); o.sort(key=lambda t:-np.median(np.abs(t[1]))); print("   best speeds: "+"; ".join("%.4f middle %.3f (backwards middle %.3f, highest %.3f)"%(q,np.median(np.abs(a)),np.median(b),b.max()) for q,a,p,b in o[:4])); q=o[0][0]
        o=scan(s,q*(1+np.arange(-8,9)*1e-4),0,4); o.sort(key=lambda t:-np.median(np.abs(t[1]))); q,a,p,b=o[0]; print("   finer: slowed %.5f times: middle %.3f, backwards highest %.3f; %d of 24 over three times that"%(q,np.median(np.abs(a)),b.max(),(np.abs(a)>3*b.max()).sum())); 
        for t,u,v,w in zip(A,a,p,b): print("      %.0f s: %+.3f, %+.4f s from the line; backwards %.3f"%(t,u,v,w))
