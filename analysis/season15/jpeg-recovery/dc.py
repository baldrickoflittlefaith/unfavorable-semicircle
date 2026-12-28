# JPEG code tables and helpers shared by the fits
from common import *
import sys
def code(v,ext=0):
    if v==0:return '0'
    n=abs(v).bit_length();a=v if v>0 else v+(1<<n)-1;return '1'*n+'0'+format(a,'0%db'%n)
SYM=[0,1,-1,2,-2,3,-3]
CL=np.array([len(code(s)) for s in SYM],'i4');CV=np.array([int(code(s)[::-1],2) for s in SYM],'i4')
REV=np.array([int(format(b,'08b')[::-1],2) for b in range(256)])
def soft(y,h,K,lo,hi,it=300):
    b=np.zeros(len(y))
    for _ in range(it):b=np.clip(b+np.convolve(y-np.convolve(b,h,'same'),h[::-1],'same')*.8,lo,hi)
    return b
def prior(r,mode,NB=128,p0=None,shift=0):
    """log prior of each symbol for each of 128*128*3 codes. mode 'blind': same everywhere; 'ref': uses refinement bit of this and the previous block of the row"""
    l=np.log;L=np.full((r.shape[0]*r.shape[1],3,7),-99.)
    L[:,1:]=np.array([l(.9998)]+[l(.0001)]*2+[-14]*2+[-16]*2)
    Y=np.array([l(.99),l(.0049),l(.0049),l(1e-4),l(1e-4),l(2e-5),l(2e-5)]);L[:,0]=Y
    if mode=='ref':
        a=np.roll(r.reshape(-1).astype(int),1);b=r.reshape(-1).astype(int)
        same=a==b;up=(a==1)&(b==0);dn=(a==0)&(b==1)   # 1->0: level step +1 needs dU=+1, step -1 needs 0.  0->1: +1 needs 0, -1 needs dU=-1
        L[same,0]=np.array([l(.996),l(.0018),l(.0018),l(1e-4),l(1e-4),l(2e-5),l(2e-5)])
        L[up,0]=np.array([l(.49),l(.49),l(.004),l(.002),l(1e-3),l(2e-4),l(1e-4)])
        L[dn,0]=np.array([l(.49),l(.004),l(.49),l(1e-3),l(.002),l(1e-4),l(2e-4)])
        L[::r.shape[1],0]=np.array([l(.4),l(.2),l(.2),l(.08),l(.08),l(.02),l(.02)])
    return L.reshape(-1,7)
def box(a,m):return np.convolve(a,np.ones(2*m+1)/(2*m+1),'same')/np.convolve(np.ones(len(a)),np.ones(2*m+1)/(2*m+1),'same')
def scan(v,E,V):
    """bytes of the scan ending at E (padded with 1 bits), given all code values; the bits before the clip's start are cut"""
    s=''.join(code(int(a)) for a in v);best=None
    return s
def decode(x,V,E,h,lp,beam=100,s0=.008,iters=3,verbose=0,c0=.35,c2=.1):
    K=len(h)//2;z=V[0];y=(x[:E]-z).copy();V=V-z;n=len(lp)
    sb=soft(y,h,K,min(0,V.min()),V.max());near=c2**2*(y**2+box(y**2,2))
    sig=np.sqrt(s0**2+c0**2*box(y**2,60)+near)
    p=lambda a:a.ctypes.data_as(D);ip=lambda a:a.ctypes.data_as(C.POINTER(C.c_int));lp=np.ascontiguousarray(lp)
    for it in range(iters):
        sig[-6:]*=5   # the headers after E leak into these
        yr=y[::-1].copy();w=(1/(2*sig**2))[::-1].copy();hr=h[::-1].copy();Vr=V[REV].copy();sr=sb[::-1].copy()
        sym=np.zeros(n,'i1');sc=C.c_double();nl=C.c_int()
        lib2.decode(p(yr),p(w),E,p(hr),K,p(Vr),p(sr),7,ip(CL),ip(CV),p(lp),n,8,beam,sym.ctypes.data_as(C.POINTER(C.c_int8)),C.byref(sc),C.byref(nl))
        v=np.zeros(n,int);v[sym>=0]=np.array(SYM)[sym[sym>=0]]
        # rebuild the bytes; the pad is whatever makes the fit best
        s=''.join(code(int(a)) for a in v[nl.value:]);bst=None
        for pad in range(8):
            t=(s+'1'*pad);t=t[len(t)%8:] if len(t)>=E*8 else t.rjust(E*8,'0');t=t[-E*8:];b=np.packbits(np.frombuffer(t.encode(),'u1')-48);r=y-np.convolve(V[b],h,'same');q=(r[:-6]**2/sig[:-6]**2).sum()
            if bst is None or q<bst[0]:bst=(q,pad,r,b)
        q,pad,r,b=bst;sig=np.sqrt(s0**2+box(r**2,60)+near)
        if verbose:print('   pass',it,'score %.0f chi2/n %.2f pad %d rms resid %.4f of %.4f, nonzero %d'%(sc.value,q/E,pad,r[:-6].std(),y.std(),(v!=0).sum()),flush=True)
    return v,nl.value,sc.value,dict(r=r,b=b,sig=sig,pad=pad)
