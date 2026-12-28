"""Cut the 12 sounds (and the MP4's copies of 1-3) out of LIMIT, 1 s spare each side. Usage: cut.py WORK"""
import numpy as np, sys
W=sys.argv[1]; FS=44100
T=[774.80,884.25,904.25,1051.10,1073.50,1251.40]; D=[15.35,15.10,18.15,15.35,17.10,15.65]; GAP=2317.2
w=np.memmap(W+'/webm.f32',np.float32,'r').reshape(-1,2); m=np.memmap(W+'/mp4.f32',np.float32,'r').reshape(-1,2); o={}
db=lambda v:10*np.log10((v**2).mean(0)+1e-20)
for i,(t,d) in enumerate(zip(T,D)):
    for n,x,s in [('a',w,t),('b',w,t+GAP),('m',m,t)]:
        if s>len(x)/FS: continue
        N=int((s+d+1)*FS)-int((s-1)*FS); q=np.array(x[int((s-1)*FS):][:N],float)
        q=np.pad(q,((0,N-len(q)),(0,0)))   # sound 24 runs to the end of the file
        o[f'{n}{i}']=q; nz=np.flatnonzero(np.abs(q).max(1)>1e-5)
        print(n,i+1,'start in file %.2f'%s,'level L,R dB',db(q).round(1),'peak',np.abs(q).max(0).round(3),'first/last non-silent sample',nz[0],nz[-1],'of',N)
np.savez(W+'/cuts.npz',**o); print('sound lengths in file',len(w)/FS,len(m)/FS)
