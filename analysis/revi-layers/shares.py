"""Step 3. python -B shares.py WORK [NAME] : shares of the heights, kinds of step, the repeat, the fade."""
import sys,numpy as np; from scipy.signal import fftconvolve; from scipy.stats import spearmanr
W=sys.argv[1]+"/"; NM=sys.argv[2] if len(sys.argv)>2 else "revi"; SR=44100; x=np.fromfile(W+NM+".f32","f4"); N=len(x)
def states(x,h=.5,mn=6):
    """height at each sample with a dead band (0.35-0.65); rests shorter than mn samples count as passing through"""
    s=np.where(x>h,1,np.where(x<-h,-1,0)).astype(int); e=np.r_[0,np.nonzero(np.diff(s))[0]+1,len(s)]; return [(s[a],b-a,a) for a,b in zip(e,e[1:])]
def steps(x):
    R=states(x); L=[r for r in R if r[1]>=6]; M=[]
    for v,n,a in L:
        if M and M[-1][0]==v: M[-1][1]=a+n-M[-1][2]
        else: M.append([v,n,a])
    q=[m[0] for m in M]; z=np.array([m[1] for m in M if m[0]==0]); d=sum(abs(a-b)==2 for a,b in zip(q,q[1:])); on=back=0
    for a,b,c in zip(q,q[1:],q[2:]):
        if b==0: on+=a!=c; back+=a==c
    return len(q)-1,d,on,back,z
def line(x,nm):
    p=[np.mean(x<-.5),np.mean(np.abs(x)<=.5),np.mean(x>.5)]; n,d,on,b,z=steps(x)
    print("  %-28s p- %.3f p0 %.3f p+ %.3f; 2sqrt(p+p-) %.3f; steps %d, direct -1/+1 %.3f; after 0 goes on %.3f; rest at 0, median %.0f, tenth %.0f, nine tenths %.0f samples"%(nm,*p,2*np.sqrt(p[0]*p[2]),n,d/max(n,1),on/max(on+b,1),*np.percentile(z,(50,10,90))),flush=True)
if __name__=="__main__":
    print(NM); T=[(.1,6.6),(7.6,12.6),(14,18),(18.8,22.8),(23.8,28.1),(30.35,36.8),(38,40.9)] if NM=="revi" else [(0,N/SR)]
    for a,b in T: line(x[int(a*SR):int(b*SR)],"%.1f-%.1f s"%(a,b))
    n=SR//2; bad=q=0
    for i in range(0,N-n,n):
        y=x[i:i+n]
        if np.ptp(y)<1 or np.mean(np.abs(y)<.02)>.2: continue
        q+=1; bad+=np.mean(np.abs(y)<=.5)<2*np.sqrt(np.mean(y>.5)*np.mean(y<-.5))-.05
    print("  independent sum refused in %d of %d stretches of 0.5 s (mark 20%%)"%(bad,q))
if __name__=="__main__" and NM=="revi":
    a=x[int(.1*SR):int(5.1*SR)]; o=int(.1*SR); E=np.sqrt(fftconvolve(x**2,np.ones(len(a)),"valid").clip(1))
    for w,b in (("forwards",a),("backwards",a[::-1])):
        c=np.abs(fftconvolve(x,b[::-1],"valid"))/E/np.sqrt((b**2).sum()); c[max(0,o-2205):o+2205]=0; i=int(c.argmax()); print("REPEAT %s: likeness %.4f at %.5f s"%(w,c[i],i/SR)); D=i-o if w=="forwards" else D
    y1=x[int(.1*SR):N-D-100]; k=int(.1*SR)
    def far(s): j=np.nonzero(np.diff(s))[0]; m=np.zeros(len(s)+1); [m.__iadd__(0) for _ in ()]; q=np.zeros(len(s),bool); [q.__setitem__(slice(max(0,v-5),v+6),True) for v in j]; return ~q
    for off in (0,1000,-1000):
        y2=x[k+D+off:k+D+off+len(y1)]; n=min(len(y1),len(y2)); s=np.where(y1[:n]>.5,1,np.where(y1[:n]<-.5,-1,0)); t=np.where(y2[:n]>.5,1,np.where(y2[:n]<-.5,-1,0)); m=far(s)&far(t); print("  distance %d samples%+d: same height %.4f of %d; +1 against -1 %.4f; 0 against +-1 %.4f; likeness %.4f"%(D,off,np.mean(s[m]==t[m]),m.sum(),np.mean(s[m]*t[m]==-1),np.mean((s[m]==0)!=(t[m]==0)),np.corrcoef(y1[:n],y2[:n])[0,1]))
    print("SHARE OF 0 before the silence at 28.12 s:"); g=np.arange(18.6,28.0,.25); v=[np.mean(np.abs(x[int(t*SR):int((t+.25)*SR)])<=.5) for t in g]; print("  "+" ".join("%.1f:%.2f"%q for q in zip(g,v))); w=g>23.7; print("  rank correlation with time, 23.7 to 28.1 s: %.2f"%spearmanr(g[w],np.array(v)[w])[0])
