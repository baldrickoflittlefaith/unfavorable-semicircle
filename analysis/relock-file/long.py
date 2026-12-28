"""Long rows in spite of the jumps (CHECKS.txt). python -B long.py > long.txt"""
from lib import *
T=SR/2773.; WL,M,A,B=200,2400,60,2300; rng=np.random.default_rng(6)
def side(h,c,a,n):
    s=h[int(a*SR):int(a*SR)+int(n*T)+3,c]; return np.interp(np.arange(n)*T,np.arange(len(s)),s)
def score(x):
    acc=[]
    for s in range(0,len(x)-M-WL,WL//2):
        p=x[s:s+WL]; y=x[s:s+WL+M]; r=np.fft.irfft(np.fft.rfft(y,4096)*np.conj(np.fft.rfft(p,4096)))[:M+1]; cs=np.r_[0,np.cumsum(y**2)]; r=r/np.sqrt((cs[WL:WL+M+1]-cs[:M+1])*(p**2).sum()+1e-12); acc.append(np.lib.stride_tricks.sliding_window_view(np.pad(r,4,mode="edge"),9).max(1))
    q=np.convolve(np.mean(acc,0),np.ones(41)/41,"same")[A:B]; i=int(q.argmax()); return q[i]-np.median(q),A+i,q[i]
def shuf(x): b=x[:len(x)//200*200].reshape(-1,200); return b[rng.permutation(len(b))].ravel()
if __name__=="__main__":
    n=int(10*2773)+M+WL; top=0
    for nm,f,end in (("icon through the chain (control)","ctl-icon_h.npy",105),("RELOCK","h.npy",1240)):
        h=np.load(W+"/"+f,mmap_mode="r"); o=[];q=[]
        for a in range(0,end,10):
            for c in (0,1): x=side(h,c,a,n); o.append((a,"LR"[c])+score(x)); q.append(score(shuf(x))[0])
        print(nm,"windows",len(o),"shuffled: highest %.3f, median %.3f"%(max(q),np.median(q)),"passing",sum(v[2]>max(q) for v in o))
        for v in sorted(o,key=lambda v:-v[2])[:40]:
            if v[2]>max(q): print("   %d to %d s, %s: score %.3f, rows of %d steps (about %d file values), likeness %.2f"%(v[0],v[0]+10,v[1],v[2],v[3],round(v[3]*1.1),v[4]))
