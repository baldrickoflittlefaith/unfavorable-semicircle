"""HARVEST as 5,000 points a second, 8 to a frame (1/625 s). Run in WORK, which holds h44.s16 (44,100 a second, mono).  python points.py : where the lone peaks sit in the frame, every 10 s; a line whenever that changes (0 and 4, then 3 and 7: one point earlier)."""
import numpy as np
x=np.memmap("h44.s16",np.int16,"r")
def vals(t,d,ph=2.47):
    a=int(round(t*5000)); k=np.arange(a,a+int(round(d*5000))); s=k*8.82+ph; i=s.astype(np.int64); w=s-i; lo=i[0]; y=np.asarray(x[lo:i[-1]+2],float); i-=lo; return y[i]*(1-w)+y[i+1]*w
def frames(t,d): V=((vals(t,d)/128+128)-5.5)/.96; return V[:len(V)//8*8].reshape(-1,8)
if __name__=="__main__":
    last=None; tot={}
    for t in range(0,34990,10):
        V=frames(t,10).ravel(); m=(abs(V[1:-1]-180)<16)&(V[:-2]<16)&(V[2:]<16); c=np.bincount((np.flatnonzero(m)+1)%8,minlength=8); s=[c[i]+c[i+4] for i in range(4)]; k=int(np.argmax(s))
        if sum(s)<150: continue
        tot[k]=tot.get(k,0)+1
        if k!=last: print("%d:%02d:%02d peaks at points %d and %d of 0..7"%(t//3600,t//60%60,t%60,k,k+4),c.tolist(),"share %.3f"%(max(s)/sum(s))); last=k
    print("10 s blocks with enough peaks, by place:",tot)
