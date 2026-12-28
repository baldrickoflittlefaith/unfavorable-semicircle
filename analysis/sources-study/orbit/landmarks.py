"""Look for the BRILL layout: a bright disc (124 px of 1000) and, 802 px away at the right angle, a small dark dot (33x26) in a bright area.
usage: landmarks.py brill_clean.png out.tsv dir [dir...]      images are files named [0-9]*
Pictures are turned to brightness ranks. Tried in 8 orientations x 2 polarities x 14 crop sizes (30-100% of the short side), every position.
disc = inside minus ring around it; dot = ring around it minus inside; both 0..1. score = the smaller one. The dot may be 2.5% off its place.
Also written: the best disc or dot found without the other (free), to see what the pairing costs."""
import sys,glob,numpy as np,cv2
cv2.setNumThreads(1)
def rank(a):
    v,i,n=np.unique(a.ravel(),return_inverse=True,return_counts=True); e=np.cumsum(n); return (((e-n+e-1)/2)[i.ravel()]/a.size).astype(np.float32).reshape(a.shape)
def ell(rx,ry):
    n=int(np.ceil(max(rx,ry)))+1; y,x=np.mgrid[-n:n+1,-n:n+1]; return ((x/rx)**2+(y/ry)**2<=1).astype(np.float32)
def pads(k,m): p=(m.shape[0]-k.shape[0])//2; return np.pad(k,p)
def ringdiff(im,rx,ry,out):
    big=ell(rx*out,ry*out); core=pads(ell(rx*.85,ry*.85),big); hole=pads(ell(rx*1.25,ry*1.25),big); ring=big-hole
    f=lambda k:cv2.filter2D(im,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
    return f(core)-f(ring)
F=np.geomspace(.3,1,14)
def score(g):
    best=(-1,)*9; R=rank(cv2.GaussianBlur(g,(0,0),.7)); free=[-1,-1]
    h,w=R.shape
    for fr in F:
        k=300/(fr*min(h,w)); b=cv2.resize(R,(max(300,round(w*k)),max(300,round(h*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR); u=.3
        A=ringdiff(b,62*u,62*u,1.7); 
        for tr in (0,1):                                  # the dot is wider than high; turned a quarter it is higher than wide
            B=-ringdiff(b,(13 if tr else 16.5)*u,(16.5 if tr else 13)*u,2.2)
            for sg in (1,-1):
                a,d=A*sg,cv2.dilate(B*sg,np.ones((15,15)))
                if fr==F[-1]: pass
                free[0]=max(free[0],float(a.max())); free[1]=max(free[1],float(d.max()))
                for fx in (1,-1):
                  for fy in (1,-1):
                    # picture coordinates: disc (557,98), dot (820,855); mirrored and/or transposed
                    X=lambda x,y:((x if fx>0 else 1000-x),(y if fy>0 else 1000-y))
                    (x1,y1),(x2,y2)=X(557,98),X(820,855)
                    if tr: x1,y1,x2,y2=y1,x1,y2,x2
                    x1,y1,x2,y2=[int(round(v*u)) for v in (x1,y1,x2,y2)]
                    H,W=b.shape; ny,nx=H-300+1,W-300+1
                    s=np.minimum(a[y1:y1+ny,x1:x1+nx],d[y2:y2+ny,x2:x2+nx]); j=np.unravel_index(np.argmax(s),s.shape)
                    if s[j]>best[0]: best=(float(s[j]),float(a[y1+j[0],x1+j[1]]),float(d[y2+j[0],x2+j[1]]),fr,tr,fx,fy,sg,round(j[1]/k),round(j[0]/k))
    return best+tuple(free)
if __name__=='__main__':
    rows=[('TARGET',)+score(cv2.imread(sys.argv[1],0))]
    for d in sys.argv[3:]:
        for f in sorted(glob.glob(d+'/[0-9]*')):
            g=cv2.imread(f,0)
            if g is None or min(g.shape)<60: continue
            k=360/min(g.shape)
            if k<1: g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
            rows.append((f,)+score(g))
    rows=rows[:1]+sorted(rows[1:],key=lambda r:-r[1])
    open(sys.argv[2],'w').writelines('\t'.join([r[0]]+[f'{v:.3f}' for v in r[1:]])+'\n' for r in rows)
