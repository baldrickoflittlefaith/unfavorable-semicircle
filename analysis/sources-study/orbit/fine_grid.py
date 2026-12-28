"""Fine periods (1-40 px) in the unfiltered picture: horizontal and vertical steps, folded on the 17.65 px grid.
usage: fine_grid.py picture [period]"""
import sys,numpy as np,cv2
im=cv2.imread(sys.argv[1]).astype(np.float32); P=float(sys.argv[2]) if len(sys.argv)>2 else 17.65
print('shape',im.shape)
sat=im.max(2)-im.min(2); g=np.median(im,2); ok=sat<25
f=np.fft.rfftfreq(1<<16)
for ax in 'xy':
    G,K=(g,ok) if ax=='x' else (g.T,ok.T)
    d=np.abs(np.diff(G,axis=1)); w=K[:,1:]&K[:,:-1]
    for nm,v in (('any step',(d>4)),('small step',(d>4)&(d<25)),('big step',(d>=25))):
        s=np.where(w,v,0).sum(0)/np.maximum(w.sum(0),1); s=s-np.convolve(s,np.ones(31)/31,'same'); s[:16]=0; s[-16:]=0
        F=np.abs(np.fft.rfft(s,1<<16))/np.sqrt((s**2).sum()*len(s)); o=[];
        for i in np.argsort(-F):
            if f[i]>.02 and all(abs(f[i]-f[j])>.002 for j in o): o.append(i)
            if len(o)>9: break
        print(ax,nm,'bg %.3f'%np.median(F),[f'{1/f[i]:.3f}(k={f[i]*P:.2f}):{F[i]:.2f}' for i in o])
