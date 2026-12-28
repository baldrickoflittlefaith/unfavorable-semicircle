"""Draw the best crops found by match.py, equalised, beside the target. usage: show.py target_clean.png matches.tsv out.jpg [n]   (run from the folder match.py ran in)"""
import sys,numpy as np,cv2
S=50;K=4
def rank(a):  # equal values share their average rank, or flat black areas would turn into fake gradients
    _,i,n=np.unique(np.round(a.ravel(),3),return_inverse=True,return_counts=True); e=np.cumsum(n); return (((e-n+e-1)/2)[i.ravel()]/a.size).astype(np.float32).reshape(a.shape)
t=cv2.imread(sys.argv[1],0); T=rank(cv2.resize(t,(200,200),interpolation=cv2.INTER_AREA).astype(np.float32)); Ts=rank(cv2.resize(t,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32))
hp=lambda a:a-cv2.GaussianBlur(a,(0,0),6)
cells=[('BRILL target',T)]
for l in open(sys.argv[2]).read().splitlines()[:int(sys.argv[4]) if len(sys.argv)>4 else 19]:
    f,s,a,z,asp,fr,r,sg=l.split('\t'); asp,fr,sg=float(asp),float(fr),float(sg); r=int(float(r)); im=cv2.imread(f,0).astype(np.float32); base=rank(im)
    h,w=base.shape; k=S/(fr*min(h*asp,w)); lo=cv2.resize(base,(round(w*k),round(h*asp*k)),interpolation=cv2.INTER_AREA); hi=cv2.resize(base,(lo.shape[1]*K,lo.shape[0]*K),interpolation=cv2.INTER_AREA)
    def tr(c): c=np.rot90(c,r%4); return np.ascontiguousarray(c[:,::-1] if r>3 else c)
    lo,hi=tr(lo),tr(hi); m=cv2.matchTemplate(lo,Ts,5); mh=cv2.matchTemplate(hp(lo),hp(Ts),5); best=None
    for mm in (m,mh):
        y,x=np.unravel_index(np.argmax(mm*sg),mm.shape); q=rank(lo[y:y+S,x:x+S])*sg; sc=np.corrcoef(q.ravel(),Ts.ravel())[0,1]+np.corrcoef(hp(q).ravel(),hp(Ts).ravel())[0,1]
        if best is None or sc>best[0]: best=(sc,y,x)
    _,y,x=best; c=rank(hi[y*K:y*K+200,x*K:x*K+200]); cells.append((f'{f[-16:]} {float(a):.2f}/{float(z):.2f}',c if sg>0 else 1-c))
out=[]
for n,c in cells: b=np.full((218,204),0,np.uint8); b[:200,:200]=c*255; cv2.putText(b,n,(2,213),0,.4,255,1); out.append(b)
while len(out)%5: out.append(np.zeros((218,204),np.uint8))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(out[i:i+5]) for i in range(0,len(out),5)]))
