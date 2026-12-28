"""Second check, written apart from check.py: 574016, ROOT and JALVINSACH. No fitting: the picture is read row by row as it stands.
The mean of each colour over whole rows is compared with the same share of the video, so lost frames hardly matter."""
import numpy as np
from PIL import Image
import glob
Image.MAX_IMAGE_PIXELS=None
def f(p): return np.fromfile(p,np.uint8).reshape(-1,3).astype(float)
for name,pic,rgb in (('574016','574016_composite.full.png','574016'),('ROOT','ROOT-alpha.full.png','root'),('JALVINSACH','JALVINSACH_composite.png','jalvinsach'),('control: SLIM','SLIM_composite.png','slim'),('control: BREADTH','BREADTH_composite.png','breadth')):
    g=glob.glob('sources/community-wiki/docs/**/'+pic,recursive=True) or glob.glob('sources/**/'+pic.replace('.png','.full.png'),recursive=True); v=glob.glob('viewer/composites/**/%s*.rgb'%rgb,recursive=True)
    if not g or not v: print(name,'missing',g,v); continue
    a=np.asarray(Image.open(g[0]).convert('RGB')).astype(float).reshape(-1,3); b=np.concatenate([f(x) for x in sorted(v)])
    n=min(200,len(a)//10); A=np.array([x.mean(0) for x in np.array_split(a,n)]); B=np.array([x.mean(0) for x in np.array_split(b,n)])
    A-=A.mean(1,keepdims=True); B-=B.mean(1,keepdims=True)
    c=lambda x,y: np.corrcoef(x.ravel(),y.ravel())[0,1]
    print('%-18s %d strips, files %d: as shown %.3f, red and blue exchanged %.3f'%(name,n,len(v),c(A,B),c(A[:,::-1],B)))
# JALVINSACH's rows drift where frames were left out. Its first 400 pixels, before the first loss, are compared one by one, at every small shift.
a=np.asarray(Image.open('sources/community-wiki/docs/JALVINSACH_composite.png').convert('RGB')).astype(float).reshape(-1,3)[:400]; b=f(glob.glob('viewer/composites/**/jalvinsach*.rgb',recursive=True)[0])
for n,x in (('as shown',a),('red and blue exchanged',a[:,::-1])):
    d=[np.abs(x-b[s:s+400]).mean() for s in range(600)]; print('JALVINSACH, first 400 pixels, %s: mean difference %.2f of 255 at frame %d; typical place %.1f'%(n,min(d),int(np.argmin(d)),np.median(d)))
