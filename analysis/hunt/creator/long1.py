import numpy as np,glob,os
P='PROJECT_FOLDER/viewer/composites/one-offs/'
D={os.path.basename(p)[:-4]:np.fromfile(p,np.uint8).reshape(-1,3) for p in glob.glob(P+'*.rgb')}
for n,a in sorted(D.items(),key=lambda x:-len(x[1])):
    N=len(a); y=a.astype(float); hold=(np.diff(a.astype(int),axis=0)==0).all(1).mean() if N>1 else 0
    u=len(np.unique(a.astype(int)@[65536,256,1])); y=y-y.mean(0); s=''
    if y.std()>0:
        d=np.diff(y,axis=0); d=d-d.mean(0); L=1<<int(np.ceil(np.log2(2*N))); F=np.abs(np.fft.rfft(d,L,axis=0))**2
        ac=np.fft.irfft(F,L,axis=0)[:min(N//3,3000)].sum(1); ac/=ac[0]; z=ac*np.sqrt(N)   # increments: white noise gives ~N(0,1) per channel, up to sqrt3 if channels move together
        k=np.argsort(-z[8:])[:5]+8; s=' '.join(f'{i}:{z[i]:.0f}' for i in k)
    print(f'{n:18s} N={N} sq={N**.5:.2f} colours={u} held={hold:.2f} mean={a.mean(0).round(0)} sd={y.std():.1f} lag-z {s}')
def pair(a,b):
    A,B=D[a].astype(int),D[b].astype(int); m=min(len(A),len(B)); 
    if len(A)==len(B):
        d=A-B; print(a,b,'same',(d==0).all(1).mean(),'max|d|',np.abs(d).max(),'mean',d.mean(0),'sd',d.std(0))
pair('lock','relock');pair('holdout','reset-strange-yd');pair('sqen','resqen')
