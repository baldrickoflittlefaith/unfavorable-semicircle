"""python3 -I match.py tab.npz npzdir docsdir : coarse likeness of the reconstructions to every picture in the wiki copy"""
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
from PIL import Image
T=load(sys.argv[1]); N=20
def vec(im):
    a=np.asarray(im.convert('L').resize((N,N),Image.BOX),float); return (a-a.mean())/(a.std()+1e-9)
D={}
for f in glob.glob(sys.argv[3]+'/*'):
    if f.lower().endswith(('.png','.jpg')) and not os.path.basename(f).startswith(('og_','Season','AllSeasons')):
        try: D[os.path.basename(f)]=vec(Image.open(f))
        except Exception: pass
print('pictures compared',len(D))
for s in (16,17,4,5,7):
    x=T['rgb'][T['season']==s].astype(float); g=np.load(f'{sys.argv[2]}/s{s}_W100.npz')['g0']; A=picture(x,g,100).astype(float); hole=(A==[255,0,255]).all(2); 
    for r in range(1,len(A)): A[r][hole[r]]=A[r-1][hole[r]]
    v=vec(Image.fromarray(A.astype(np.uint8))); R=[]
    for n,u in D.items():
        for nm,w in (('',u),('mirror',u[:,::-1]),('flip',u[::-1]),('turned',u[::-1,::-1])):
            r=max((v*np.roll(w,k,1)).mean() for k in range(N)); R.append((r,n,nm))
    R.sort(reverse=True); r=np.array([a[0] for a in R]); print(s,'median %.2f 99%% %.2f'%(np.median(r),np.quantile(r,.99)),[(round(float(a[0]),2),a[1],a[2]) for a in R[:4]])
