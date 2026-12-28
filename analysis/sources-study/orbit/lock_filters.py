"""Could one ordinary paint-program filter turn a picture into LOCK? usage: lock_filters.py LOCK.png out.tsv dir [dir...]
Each picture is made 250x250 in two ways (squeezed, centre square), then one of 59 filters: none; swirl of 60..720 degrees both ways,
over the full or 0.7 radius; to polar and from polar (4 starts each); ripple/wave (4 wavelengths x 2 depths); sphere, bulge, pinch (6 strengths).
Then 24 turns x 2 mirrorings x 3 sizes and every shift within +-1/4 of the width, positive and negative, at 64x64.
score = correlation with LOCK + correlation after removing broad shading (sigma 6)."""
import sys,glob,os,numpy as np,cv2
cv2.setNumThreads(1); N=250;S=64;Q=16
t=cv2.imread(sys.argv[1]).astype(np.float32).max(2); T=cv2.resize(cv2.GaussianBlur(t,(0,0),4),(S,S),interpolation=cv2.INTER_AREA)**.6
hp=lambda a:a-cv2.GaussianBlur(a,(0,0),6); TH=hp(T)
y,x=np.mgrid[0:N,0:N].astype(np.float32); c=(N-1)/2; u,v=(x-c)/c,(y-c)/c; r=np.hypot(u,v)+1e-6; th=np.arctan2(v,u)
def mp(r2,t2): return ((r2*np.cos(t2))*c+c).astype(np.float32),((r2*np.sin(t2))*c+c).astype(np.float32)
M={'none':(x,y)}
for a in (60,120,180,270,360,540,720):
    for sg in (1,-1):
        for R in (1,.7): M[f'swirl{sg*a}/{R}']=mp(r,th+sg*np.radians(a)*np.clip(1-r/R,0,1)**2)
for k in range(4):
    p=k*np.pi/2; M[f'topolar{k}']=((((th+p)%(2*np.pi))/(2*np.pi)*(N-1)).astype(np.float32),(np.clip(r,0,1)*(N-1) if k%2==0 else (1-np.clip(r,0,1))*(N-1)).astype(np.float32))
    M[f'frompolar{k}']=mp(y/N if k%2==0 else 1-y/N,x/N*2*np.pi+p)
for w in (15,30,60,120):
    for d in (4,12): M[f'ripple{w}/{d}']=((x+d*np.sin(2*np.pi*y/w)).astype(np.float32),(y+d*np.sin(2*np.pi*x/w)).astype(np.float32)); M[f'ring{w}/{d}']=mp(r+d/c*np.sin(2*np.pi*r*c/w),th)
for g in (.4,.6,.8,1.3,1.8,2.5): M[f'sphere{g}']=mp(np.where(r<1,r**g,r),th)
def turned(im,a,fl,z):
    A=cv2.getRotationMatrix2D((c,c),a,z*S/N); A[:,2]+=S/2+Q-c; 
    if fl<0: im=im[:,::-1]
    return cv2.warpAffine(im,A,(S+2*Q,S+2*Q),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def cc(a,b): a=a-a.mean();b=b-b.mean();return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
rows=[]
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d+'/[0-9]*')):
        g=cv2.imread(f,0)
        if g is None or min(g.shape)<100: continue
        h,w=g.shape; m=min(h,w); best=(-9,)
        for cn,q in (('squeezed',g),('centre',g[(h-m)//2:(h+m)//2,(w-m)//2:(w+m)//2])):
            q=cv2.resize(q,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)
            for nm,(mx,my) in M.items():
                b=cv2.GaussianBlur(cv2.remap(q,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),(0,0),4)
                for z in (.75,1,1.3):
                    for a in range(0,360,15):
                        for fl in (1,-1):
                            e=turned(b,a,fl,z); mm=cv2.matchTemplate(e,T,cv2.TM_CCOEFF_NORMED)
                            for sg in (1,-1):
                                j=np.unravel_index(np.argmax(mm*sg),mm.shape); s1=mm[j]*sg
                                if s1<.35 or s1+.75<best[0]: continue
                                k=e[j[0]:j[0]+S,j[1]:j[1]+S]*sg; s=s1+cc(hp(k),TH)
                                if s>best[0]: best=(float(s),float(s1),float(s-s1),cn,nm,z,a,fl,sg)
        if len(best)>1: rows.append((f,)+best)
rows.sort(key=lambda r:-r[1]); print(len(rows),'pictures,',len(M),'filters')
open(sys.argv[2],'w').writelines('\t'.join([r[0]]+[f'{v:.3f}' if isinstance(v,float) else str(v) for v in r[1:]])+'\n' for r in rows)
