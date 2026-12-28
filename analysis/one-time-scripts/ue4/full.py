import sys,glob,numpy as np,pickle
import clips as C
y=(np.load('0ab3.npy')-128);n=int(38150-1606)//441*100//1;m=np.nonzero(abs(y)>3)[0]
end=int((38150-1606)/8.82*2);y=y[:end]
for f in glob.glob('dl/bef/*'):
    b=np.fromfile(f,'u1').astype('f8')-128
    if len(b)<3000:continue
    for off,W in((0,1200),(2300,1500),(5000,2500)):
        t=y[off:off+W]
        if len(b)<W:continue
        r=C.ncc(b,t);i=int(r.argmax());print(f[-40:-32],len(b),'clip',off,W,'-> file offset',i-off,'r=%.3f'%r[i])
print('clip bytes',end)
