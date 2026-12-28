"""Refine the block grid and spread the colour of the contour lines into a hue map.
usage: brill_hue.py june_22_brill_composite.jpg outdir"""
import sys, numpy as np, cv2
im=cv2.imread(sys.argv[1]).astype(np.float32); out=sys.argv[2]
sat=im.max(2)-im.min(2); s=(sat>45).astype(np.uint8)
def runs(L,axis):
    k=np.ones((1,L),np.uint8) if axis=='y' else np.ones((L,1),np.uint8)
    m=cv2.morphologyEx(s,cv2.MORPH_OPEN,k)
    return m.sum(1 if axis=='y' else 0).astype(float)
for ax in 'xy':
    h=runs(15,ax); hp=h-np.convolve(h,np.ones(7)/7,'same'); hp=np.clip(hp,0,np.percentile(hp,98))
    top=np.sort(np.argsort(-h)[:70]); print(ax,'strong lines',top.tolist())
    best=[]
    for p in np.arange(16,19,0.005):
        for ph in np.arange(0,p,0.25):
            idx=np.round(np.arange(ph,999.4,p)).astype(int); best.append((hp[idx].mean(),p,ph,len(idx)))
    best.sort(reverse=True)
    for b in best[:6]: print(ax,'period %.3f phase %.2f score %.1f n %d'%(b[1],b[2],b[0],b[3]))
    print(ax,'mean',hp.mean())
# hue map
w=np.clip((sat-40)/100,0,1)[...,None]
mean=im.mean(2,keepdims=True); mx=im.max(2,keepdims=True); mn=im.min(2,keepdims=True)
c=(im-mn)/np.maximum(mx-mn,1)
acc=np.zeros_like(im); ww=np.zeros(im.shape[:2]+(1,),np.float32)
for sg in (3,7,15,30):
    a=cv2.GaussianBlur(c*w,(0,0),sg); b=cv2.GaussianBlur(w,(0,0),sg)[...,None]; f=0.05**(np.log2(sg)); acc+=a*f; ww+=b*f
cv2.imwrite(out+'/hue.png',np.clip(acc/ww*255,0,255).astype(np.uint8))
