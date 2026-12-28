"""Compare an edge-traced picture (BROTHER) with the edges of many images.
usage: edges.py target.rgb out.tsv dirs...    target: 512*512 rgb triples, one per pixel
Each image is resized to 512x512 (and also centre-cropped square); its edge map is compared in 8 orientations with the
target wrapped at 512 and 511, at every shift. Columns: file, best score, wrap, orientation, crop, dx, dy, best unshifted score"""
import sys,glob,numpy as np,cv2
cv2.setNumThreads(1); N=256
px=np.fromfile(sys.argv[1],np.uint8).reshape(-1,3).astype(np.float32).max(1)
def prep(e,s): e=cv2.resize(e,(N,N),interpolation=cv2.INTER_AREA); e=cv2.GaussianBlur(e,(0,0),s); e=e-cv2.GaussianBlur(e,(0,0),24); return (e-e.mean())/e.std()
T={}
for w in (512,511):
    n=len(px)//w; a=px[:n*w].reshape(n,w)[:512]; T[w]=np.conj(np.fft.rfft2(prep(np.minimum(a,np.percentile(a,97)),1.2)))
rows=[]
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d+'/[0-9]*')):
        im=cv2.imread(f,0)
        if im is None or min(im.shape)<200: continue
        best=(-9,); b0=-9; h,w=im.shape; m=min(h,w)
        for cr,q in (('full',im),('square',im[(h-m)//2:(h-m)//2+m,(w-m)//2:(w-m)//2+m])):
            if cr=='square' and h==w: continue
            q=cv2.resize(q,(512,512),interpolation=cv2.INTER_AREA).astype(np.float32); e=np.hypot(cv2.Sobel(q,5,1,0),cv2.Sobel(q,5,0,1)); e=prep(np.minimum(e,np.percentile(e,97)),1.2)
            for r in range(8):
                x=np.rot90(e,r%4); x=x[:,::-1] if r>3 else x; F=np.fft.rfft2(x)
                for k,t in T.items():
                    c=np.fft.irfft2(F*t,(N,N))/N/N; b0=max(b0,c[0,0]); i=c.argmax(); y,xx=divmod(int(i),N)
                    if c.flat[i]>best[0]: best=(c.flat[i],k,r,cr,xx*2,y*2)
        rows.append((f,)+best+(b0,))
rows.sort(key=lambda r:-r[1]); open(sys.argv[2],'w').writelines('\t'.join(f'{v:.3f}' if isinstance(v,(float,np.floating)) else str(v) for v in r)+'\n' for r in rows)
