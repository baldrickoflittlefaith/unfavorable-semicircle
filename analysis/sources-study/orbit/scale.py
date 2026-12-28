"""Was the picture enlarged 1.10x (from 906 px) or 2.21x (from 453 px)? Strength of the brightness-step rhythm at each source's own pixel period,
as a multiple of the background. Enlarging 906 to 1000 without smoothing leaves a beat every 10.67 px; 453 to 1000 must also show 2.21 px.
For comparison the same picture is shrunk to 906 / 453 and enlarged again without smoothing. usage: scale.py target.jpg"""
import sys,cv2,numpy as np
f=np.fft.rfftfreq(1<<16); P=17.655
def m(im):
    im=im.astype(np.float32); sat=im.max(2)-im.min(2); g=np.median(im,2); o=[]
    for ax in (0,1):
        G,K=(g,sat<25) if ax==0 else (g.T,(sat<25).T); w=K[:,1:]&K[:,:-1]; s=np.where(w,abs(np.diff(G,axis=1))>4,0).sum(0)/np.maximum(w.sum(0),1)
        s=s-np.convolve(s,np.ones(31)/31,'same'); s[:16]=0; s[-16:]=0; F=np.abs(np.fft.rfft(s,1<<16)); b=np.median(F)
        o.append('  '.join(f'{n}: {F[abs(f-v)<.0015].max()/b:5.1f}' for n,v in (('10.67 px',1-16/P),('2.21 px',8/P),('4.41 px',4/P),('17.66 px',1/P))))
    return o
t=cv2.imread(sys.argv[1])
for n,im in (('BRILL',t),('via 906',cv2.resize(cv2.resize(t,(906,906),interpolation=cv2.INTER_AREA),(1000,1000),interpolation=cv2.INTER_NEAREST)),('via 453',cv2.resize(cv2.resize(t,(453,453),interpolation=cv2.INTER_AREA),(1000,1000),interpolation=cv2.INTER_NEAREST))):
    for ax,r in zip('xy',m(im)): print(f'{n:8s} {ax}  {r}')
