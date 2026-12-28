"""1b, test of the whole path on our own pictures. python3 -B colour2.py FORM2.npy TMP     Trained on 10 of our scenes, tested on 8 others. "FF FF 00.." and "FF 00 00.." are both tried, and reading at the wrong place too."""
from colour import *
import pickle
def blocks(s,k,j=0,W=24):
    s=np.pad(s,(W,W+32)); n=k*8192; return np.lib.stride_tricks.sliding_window_view(s,W+16+W)[np.arange(n)*16+j]
def empty():
    b=np.zeros(8*4000,np.uint8).reshape(-1,8); b[:,4:]=255; g=np.random.default_rng(1); s=treat(np.r_[g.integers(0,256,40000).astype(np.uint8),b.ravel(),g.integers(0,256,40000).astype(np.uint8)]); return np.median(s[40000+800:40000+31200].reshape(-1,8),0)
def area(P): return P.reshape(8,8,16,8,3).mean((1,3))        # areas of 8 x 8 blocks
def scores(P,Q):
    a,b=area(P).reshape(-1,3),area(Q).reshape(-1,3); d=lambda v:np.stack([v[:,0]-v[:,2],v[:,1]-(v[:,0]+v[:,2])/2],1); return [r(a[:,i],b[:,i]) for i in range(3)]+[r(d(a)[:,i],d(b)[:,i]) for i in (0,1)]
def fit(sets,k,lam=3e3):
    XX=0;XY=0
    for s,o in sets: A=blocks(s,k); A=np.c_[A,np.ones(len(A))]; y=o.rgb[:k].reshape(-1,3); XX=XX+A.T@A; XY=XY+A.T@y
    return np.linalg.solve(XX+lam/100*np.eye(len(XX)),XY)
def read(s,k,W,j=0): A=blocks(s,k,j); return (np.c_[A,np.ones(len(A))]@W).reshape(k,64,128,3)
if __name__=="__main__":
    em=empty(); best=max((r(np.roll(em,j),e),j) for j in range(8)); print("our empty DXT1 blocks against FORM 2's: %.3f, block begins at place %d of 8; next places"%best,[round(r(np.roll(em,(best[1]+d)%8),e),2) for d in (-1,1)])
    for al in ("FF FF 00..","FF 00 00.."):
        tr=[make(100+i,al,6) for i in range(10)]; W=fit([(treat(o.b),o) for o in tr],6); pickle.dump(W,open(T+"/W_%s.pkl"%al.replace(" ","").replace(".",""),"wb")); out=[];luck=[];wrong=[]; one=[]
        for i in range(8):
            o=make(200+i,al,24); s=treat(o.b); P=read(s,24,W); tv=o.rgb.mean(0); out.append(scores(P.mean(0),tv)); luck.append(scores(P.mean(0)[::-1],tv)); wrong.append(scores(read(s,24,W,1).mean(0),tv)); 
            if i<4: sheet([("true",(np.kron(tv,np.ones((3,3,1)))*255).astype(np.uint8)),("read back",(np.kron(np.clip(P.mean(0),0,1),np.ones((3,3,1)))*255).astype(np.uint8))],2,T+"/own_colour_%s_%d.png"%(al[:5].replace(" ",""),i))
        print("opaque as",al,"areas of 8 x 8 blocks, r with the truth: red, green, blue, red-blue, green-rest"); print("  each test scene\n",np.array(out)); print("  median",np.median(out,0),"lowest",np.min(out,0),"| upside down",np.median(luck,0),"| read one sample too late",np.median(wrong,0),flush=True)
