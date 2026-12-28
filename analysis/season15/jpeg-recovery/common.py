import numpy as np,ctypes as C,os
Z=np.load(os.path.dirname(os.path.abspath(__file__))+'/clips.npz') if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/clips.npz') else None
import os; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def alaw():
    t=[]
    for b in range(256):
        i=b^0x55;m=(i&15)<<4;e=(i&0x70)>>4;v=m+8 if e==0 else (m+0x108)<<(e-1);t.append(v if i&0x80 else -v)
    return np.array(t)/32768
def ulaw():
    u=[]
    for b in range(256):
        i=~b&255;t=(((i&15)<<3)+0x84)<<((i&0x70)>>4);u.append((0x84-t if i&0x80 else t-0x84)/32768)
    return np.array(u)
U8=(np.arange(256)-128)/128
TAB={'caf5ccfe':U8,'b99377a0':U8,'d7eb3980':alaw(),'c0ac3904':alaw(),'06c77a84':alaw(),'425f50ca':ulaw(),'a77b5c54':None}
LAY={'caf5ccfe':(5978,6162),'d7eb3980':(6005,6189),'06c77a84':(6147,6331)}
LAY['b99377a0']=LAY['caf5ccfe'];LAY['c0ac3904']=LAY['d7eb3980']
def clip(k):return Z[k][1600:].astype(float)
def fitfir(v,x,K,lam=1e-2):
    m=len(v);M=np.stack([np.pad(v,(K,K))[K-t:K-t+m] for t in range(-K,K+1)],1)[K:-K]
    return np.linalg.solve(M.T@M+lam*np.eye(2*K+1),M.T@x[K:m-K])
def bits2bytes(P):return np.packbits(P.reshape(-1).astype('u1'))
D=C.POINTER(C.c_double);B=C.POINTER(C.c_uint8)
