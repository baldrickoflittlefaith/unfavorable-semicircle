"""Search many images for a crop that looks like the target picture.
usage: match.py target_clean.png out.tsv dir [dir...]
Target is reduced to 50x50 ranks. Each image is tried plain and negative, in 4 rotations x 2 flips, with the
crop window from 35% to 100% of the short side (and two stretches). For the best windows the crop is
contrast-equalised, as the target was, and scored by rank correlation. Two scores are written:
 all  = rank correlation over the whole picture
 fine = correlation after removing broad gradients (needs the disc, dot and edge in the right places)"""
import sys, glob, numpy as np, cv2
cv2.setNumThreads(1)
S=50
def rank(a):  # equal values share their average rank, or flat black areas would turn into fake gradients
    _,i,n=np.unique(np.round(a.ravel(),3),return_inverse=True,return_counts=True); e=np.cumsum(n); return (((e-n+e-1)/2)[i.ravel()]/a.size).astype(np.float32).reshape(a.shape)
def hp(a): return a-cv2.GaussianBlur(a,(0,0),6)
def cc(a,b): a=a-a.mean(); b=b-b.mean(); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
t=cv2.imread(sys.argv[1],0).astype(np.float32); T=rank(cv2.resize(t,(S,S),interpolation=cv2.INTER_AREA)); TH=hp(T)
rows=[]
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d+'/[0-9]*')):
        im=cv2.imread(f,0)
        if im is None or min(im.shape)<60: continue
        best=(-9,)*7
        base=rank(im.astype(np.float32))
        for asp in (1,1.33,0.75):
          for frac in (1,.85,.7,.6,.5,.42,.35):
            h,w=base.shape; hh=h*asp; k=S/(frac*min(hh,w)); W_,H_=round(w*k),round(hh*k)
            if min(W_,H_)<S or max(W_,H_)>600: continue
            b=cv2.resize(base,(W_,H_),interpolation=cv2.INTER_AREA)
            for r in range(8):
                c=np.rot90(b,r%4); c=c[:,::-1] if r>3 else c; c=np.ascontiguousarray(c)
                m=cv2.matchTemplate(c,T,cv2.TM_CCOEFF_NORMED); mh=cv2.matchTemplate(hp(c),TH,cv2.TM_CCOEFF_NORMED)
                for sg in (1,-1):
                    for mm in (m,mh):
                        y,x=np.unravel_index(np.argmax(mm*sg),mm.shape); q=rank(c[y:y+S,x:x+S])*sg; a=cc(q,T); z=cc(hp(q),TH)
                        s=a+z
                        if s>best[0]: best=(s,a,z,asp,frac,r,sg)
        rows.append((f,)+best)
rows.sort(key=lambda r:-r[1])
open(sys.argv[2],'w').writelines('\t'.join([r[0]]+[f'{v:.3f}' for v in r[1:]])+'\n' for r in rows)
