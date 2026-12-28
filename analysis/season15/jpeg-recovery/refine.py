from common import *
import sys
from PIL import Image
BH=2.0;lib=C.CDLL('./ref.so')
def run(ks,K=16,verbose=1):
    k=ks[0];E,R=LAY[k];V=TAB[k];x=sum(clip(q) for q in ks)/len(ks);z=V[0];x=x-z;V=V-z
    P=np.ascontiguousarray(np.load(A+'files/jpeg/%s_refine.npy'%k).astype('u1'))
    nb=6144;y=x[R:R+nb].copy()
    pre=x[R-K:R+nb+K].copy()
    for it in range(8):
        v=V[bits2bytes(P)];h=fitfir(v,y,K);r=y-np.convolve(v,h,'same');sg=r[K:-K].std()
        lo=np.zeros(P.size)
        T0=[4,3,2,1.5,1,1,1,1][it]
        lib.anneal(r.ctypes.data_as(D),nb,h.ctypes.data_as(D),K,V.copy().ctypes.data_as(D),P.ctypes.data_as(B),128,128,3,C.c_double(sg*1.25),C.c_double(BH),C.c_double(BH),C.c_double(8.),C.c_double(.3),150,C.c_double(T0),C.c_double(.2),None,lo.ctypes.data_as(D))
        if verbose and it==7:print(ks,it,'rms %.4f -> %.4f'%(sg,r[K:-K].std()),'set',P.mean((0,1)).round(4),'toggles h %d v %d'%((P[:,1:,0]!=P[:,:-1,0]).sum(),(P[1:,:,0]!=P[:-1,:,0]).sum()),'h0 %.3f'%h[K],'low-margin bits(<3): %d'%(lo<3).sum(),flush=True)
    fl=np.zeros(P.size);r=y-np.convolve(V[bits2bytes(P)],h,'same')
    lib.anneal(r.ctypes.data_as(D),nb,h.ctypes.data_as(D),K,V.copy().ctypes.data_as(D),P.copy().ctypes.data_as(B),128,128,3,C.c_double(sg*1.25),C.c_double(0),C.c_double(0),C.c_double(0),C.c_double(0),0,C.c_double(1),C.c_double(1),None,fl.ctypes.data_as(D))
    fl=fl.reshape(P.shape)[:,:,0];print('data margin of brightness bits, percentiles 1 5 25 50:',np.percentile(fl,[1,5,25,50]).round(1),'overruled',(fl<0).sum())
    return P,lo.reshape(P.shape),h,sg,fl
if __name__=='__main__':
    im=[]
    for ks in(['caf5ccfe'],['caf5ccfe','b99377a0'],['d7eb3980'],['06c77a84']):
        P,lo,h,sg,fl=run(ks);np.savez('ref_%s%d.npz'%(ks[0],len(ks)),P=P,lo=lo,h=h,sg=sg,fl=fl)
        im.append(np.pad(P[:,:,0]*255,((0,0),(0,3)),constant_values=128))
    im=np.concatenate([i for i in im if i is not None],1).astype('u1');Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save('ref.png')
