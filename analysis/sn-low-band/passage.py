"""The passages of ⊕BROTHER 5 and 4 with a mirror near 747 to 752. python -B passage.py"""
from lib import *; z=np.load(W/"H.npz"); T=5; N=T*SR; Q=1<<18; df=SR/Q; f=np.arange(Q//2+1)*df
g=np.interp(f,z["f"],np.convolve(abs(z["H"]),np.ones(9)/9,"same")); inv=1/np.maximum(g,10**(-25/20)); inv[(f<40)|(f>2300)]=0
def spec(x): return np.fft.rfft((x-x.mean())*np.hanning(len(x)),Q)*inv
def mirror(X):
    U=X/(abs(X)+1e-30); a=np.arange(int(3/df),int(170/df)); R=np.arange(int(300/df/2),int(4300/df/2)); return R*2*df,np.array([abs((U[r+a]*U[r-a]).mean()) for r in R])
def main():
    for k,c,a,b in ((5,1,60,110),(5,0,60,110),(4,1,38,53),(4,0,38,53),(5,1,10,40)):
        x=load(k)[c]
        for t in range(a,b-T+1,T):
            y=x[t*SR:t*SR+N].astype(float); X=spec(y); R,v=mirror(X); n=v.copy(); o=[]
            for _ in range(7): i=n.argmax(); o.append("%.1f:%.2f"%(R[i],n[i])); n[abs(R-R[i])<4]=0
            A=abs(X).copy(); l=[]
            for _ in range(6): i=A.argmax(); l.append("%.1f"%f[i]); A[abs(f-f[i])<8]=0
            print("%d %s %3d s"%(k,"LR"[c],t),"mirrors at R",*o,"| middle %.3f"%np.median(v),"| strongest lines Hz",*l,flush=True)
if __name__=="__main__": main()
