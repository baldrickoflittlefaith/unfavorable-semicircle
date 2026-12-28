# find and read the raw-bit scans in 425f50ca and a77b5c54
from common import *
from PIL import Image
lib=C.CDLL('./ref.so');h0=np.load('ref_d7eb39801.npz')['h']
def ncc(x,t):
    n=len(t);t=t-t.mean();X=np.lib.stride_tricks.sliding_window_view(x,n);X=X-X.mean(1,keepdims=True);return X@t/np.sqrt((X**2).sum(1)*(t@t)+1e-12)
T=[255,0xDA,0,12,3,1,0,2,0,3,0,0,0,0x10]
im=[];saved={}
for k,a,b in(('425f50ca',112000,114000),('a77b5c54',70000,72200)):
    x=clip(k)
    for nm,V in(('ulaw',ulaw()),('alaw',alaw()),('u8',U8),('s8',np.roll(U8,128))):
        t=np.convolve(np.pad(V[T],20,mode='edge'),h0,'same')[20:-20];c=ncc(x,t);o=a+np.argsort(-c[a:b])[:3];print(k,nm,'scan header best in window',[(int(i)+14,round(float(c[i]),2)) for i in o],'| whole clip: places above that',int((c>c[o[0]]).sum()),'of',len(c),'| best anywhere',int(c.argmax())+14,round(float(c.max()),2),flush=True)
        if nm!=('ulaw'):continue
        st=int(o[0])+14
        best=None
        for s in range(st,st+1):
            y=x[s:s+6144].copy();P=np.zeros((128,128,3),'u1');h=h0*1.0
            # start from the sign bit
            bt=np.zeros((6144,8),'u1');bt[:,0]=y>0 if V[128]>0 else y<0;P[:]=bt.reshape(128,128,3)
            for it in range(12):
                v=V[bits2bytes(P)]
                if it>1:h=fitfir(v,y,16)
                r=y-np.convolve(v,h,'same');sg=max(r.std(),.03);lo=np.zeros(P.size);BH=[.5,.5,.7,.8][min(it,3)]
                P=np.ascontiguousarray(P);lib.anneal(r.ctypes.data_as(D),6144,h.ctypes.data_as(D),16,V.copy().ctypes.data_as(D),P.ctypes.data_as(B),128,128,3,C.c_double(sg*1.1),C.c_double(BH),C.c_double(BH),C.c_double(0),C.c_double(1.2),150,C.c_double([6,4,3,2][min(it,3)]),C.c_double(.3),None,lo.ctypes.data_as(D))
            sg=r.std();print('  start',s,'left %.3f of %.3f'%(sg,y.std()),'centre of filter %.2f'%h[16],'neighbour agreement Y Cb Cr h',(P[:,1:]==P[:,:-1]).mean((0,1)).round(3),'v',(P[1:]==P[:-1]).mean((0,1)).round(3),'set',P.mean((0,1)).round(3))
        saved[k]=P;saved[k+'_start']=s
        im.append(np.concatenate([np.pad(P[:,:,c]*255,((0,4),(0,4)),constant_values=128) for c in range(3)],1))
np.savez('raw2.npz',**saved);im=np.concatenate(im).astype('u1');Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save('raw2.png')
