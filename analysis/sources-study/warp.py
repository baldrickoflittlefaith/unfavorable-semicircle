"""How well can a picture be bent into LOCK?
usage: warp.py target.png out.tsv [-save dir] images or dirs...
Same freedom for every source: 24 turns x 2 mirrorings x 3 sizes x 9 positions to start, plain or negative, then a
smooth warp (affine, then cubic polynomial, 20 numbers) fitted by Gauss-Newton to the correlation.
Columns: file, full-warp score, same without broad shading, affine-only score, start turn, mirror, size, sign."""
import sys,glob,os,numpy as np,cv2
cv2.setNumThreads(1)
S=80; H=128
a=sys.argv[3:]; save=None
if a[0]=='-save': save=a[1]; a=a[2:]
t=cv2.imread(sys.argv[1]).astype(np.float32).max(2)
def cc(x,y): x=x-x.mean();y=y-y.mean();return float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-9))
def hp(x): return x-cv2.GaussianBlur(x,(0,0),S/9)
T=cv2.resize(cv2.GaussianBlur(t,(0,0),t.shape[0]/S),(S,S),interpolation=cv2.INTER_AREA)**.6; T=(T-T.mean())/T.std()
yy,xx=np.mgrid[0:S,0:S].astype(np.float32); u=(xx-S/2)/(S/2); v=(yy-S/2)/(S/2)
B3=np.stack([np.ones_like(u),u,v,u*u,u*v,v*v,u**3,u*u*v,u*v*v,v**3]).reshape(10,-1)
def coords(c):
    m=c@B3; return ((m[0]+1)*H/2).reshape(S,S).astype(np.float32),((m[1]+1)*H/2).reshape(S,S).astype(np.float32)
def look(I,c,border=cv2.BORDER_REPLICATE): return cv2.remap(I,*coords(c),1,borderMode=border)
def fit(I,gx,gy,c,nb,it):
    best=(-9,c,None); reg=S*S
    for k in range(it):
        w=look(I,c); s=cc(w,T)
        if s>best[0]: best=(s,c.copy(),w)
        if k==it-1: break
        wx=look(gx,c,cv2.BORDER_CONSTANT).ravel()*H/2; wy=look(gy,c,cv2.BORDER_CONSTANT).ravel()*H/2
        sd=w.std()+1e-6; r=(T-(w-w.mean())/sd).ravel()
        J=np.concatenate([wx*B3[:nb],wy*B3[:nb]])/sd; J=J-J.mean(1,keepdims=True)
        bend=np.tile((np.arange(nb)>2)*reg*.02,2); A=J@J.T+np.diag(bend+reg*1e-3)
        d=np.linalg.solve(A,J@r-bend*c[:,:nb].ravel()).reshape(2,nb); d*=min(1,.15/(np.abs(d).max()+1e-9)); c=c.copy(); c[:,:nb]+=d
    return best
files=[]
for x in a: files+=sorted(glob.glob(x+'/[0-9]*')) if os.path.isdir(x) else [x]
rows=[]
for f in files:
    im=cv2.imread(f,0)
    if im is None or min(im.shape)<100: continue
    h,w=im.shape; k=H/max(h,w); q=cv2.resize(im,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA); hh,ww=q.shape
    I0=cv2.copyMakeBorder(q,(H-hh)//2,H-hh-(H-hh)//2,(H-ww)//2,H-ww-(H-ww)//2,cv2.BORDER_REPLICATE).astype(np.float32); I0=cv2.GaussianBlur(I0,(0,0),1.6)
    top=None
    for sg in (1,-1):
        I=((I0 if sg>0 else 255-I0)/255)**.8; gx=cv2.Sobel(I,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(I,cv2.CV_32F,0,1,ksize=3)/8; st=[]
        for r in range(24):
          for fl in (1,-1):
            for z in (.6,.85,1.15):
              for ox in (-.25,0,.25):
                for oy in (-.25,0,.25):
                    th=r*np.pi/12; c=np.zeros((2,10)); M=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])*z; M[:,0]*=fl; c[:,1:3]=M; c[:,0]=[ox,oy]
                    st.append((cc(look(I,c),T),r,fl,z,c))
        st.sort(key=lambda s:-s[0])
        af=[(fit(I,gx,gy,s[-1],3,12),s) for s in st[:30]]; af.sort(key=lambda x:-x[0][0])
        for b,s in af[:8]:
            g=fit(I,gx,gy,b[1],10,30)
            if top is None or g[0]>top[0][0]: top=(g,b,s,sg)
    g,b,s,sg=top; rows.append((f,g[0],cc(hp(g[2]),hp(T)),b[0],s[1]*15,s[2],s[3],sg))
    if save:
        n=lambda x:np.clip((x-x.min())/(np.ptp(x)+1e-6)*255,0,255).astype(np.uint8)
        cv2.imwrite(os.path.join(save,'-'.join(f.split('/')[-2:])+'.png'),cv2.resize(np.hstack([cv2.resize(n(I0),(S,S)),n(b[2]),n(g[2]),n(T)]),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC))
rows.sort(key=lambda r:-r[1])
open(sys.argv[2],'w').writelines('\t'.join([r[0]]+[f'{v:.3f}' for v in r[1:]])+'\n' for r in rows)
