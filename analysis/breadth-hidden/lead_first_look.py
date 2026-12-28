import sys, numpy as np; sys.path[:0]=['analysis/breadth-mixed','analysis/breadth-point']
from PIL import Image
from list import entry
S=sys.argv[1]   # folder that holds bm/rule.npz
z=np.load(S+"/bm/rule.npz"); fr,h,H,m=z["fr"],z["h"],z["H"],z["m"]; en=entry(414,fr)-6
C=np.array([[230,40,40],[230,220,40],[40,210,60],[40,210,220],[60,80,240],[220,60,220],[150,150,150]],np.uint8)
g=np.zeros((1376*214,3),np.uint8); ok=(H>=0)&(en>=0)&(en<len(g)); g[en[ok]]=C[H[ok]]; print(ok.sum())
im=g.reshape(214,1376,3); Image.fromarray(im).save(S+"/hues1376.png"); Image.fromarray(im[:, :688]).resize((1376,428),0).save(S+"/hues-l.png")
# loose: any reading with error <8
g[:]=0; ok=(m<8)&(en>=0)&(en<len(g)); g[en[ok]]=C[h[ok]]; Image.fromarray(g.reshape(214,1376,3)).save(S+"/huesloose.png")
from scipy.ndimage import gaussian_filter as gf
n=1376*213; ok=(H>=0)&(en>=0)&(en<n)
def lay(v,sel,w,sg):
    a=np.zeros(n);b=np.zeros(n);k=ok&sel;a[en[k]]=v[k];b[en[k]]=1;q=n//w; a,b=(gf(t[:q*w].reshape(q,w),sg) for t in (a,b)); return a/np.maximum(b,1e-6)
for w,name in ((1376,"a"),(1300,"control")):
    x=lay(np.cos(h*np.pi/3),h<6,w,(1.2,2.5));y=lay(np.sin(h*np.pi/3),h<6,w,(1.2,2.5)); un=lay((h==6).astype(float),h<9,w,(1.2,2.5))
    rgb=np.stack([128+120*(x*np.cos(t)+y*np.sin(t)) for t in (0,2*np.pi/3,4*np.pi/3)],-1).clip(0,255).astype(np.uint8)
    u=np.repeat((un*255)[...,None],3,-1).clip(0,255).astype(np.uint8)
    im=Image.fromarray(np.concatenate([rgb,np.zeros((6,w,3),np.uint8),u])); im.resize((im.width,im.height*2)).save(f"{S}/smooth-{name}.png")
