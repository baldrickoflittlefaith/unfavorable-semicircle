# final DC decoder: backwards from the end of the scan, two-way smoothness. usage: dc2.py clip [refinement clip] [roll rows] [beam]
from dc import *
from PIL import Image
lib3=C.CDLL('./rdec2.so')
def decode2(x,V,E,h,r,fl,beam=600,s0=.008,iters=3,c0=.15,c2=.1,keep=35,pch=-14.,verbose=1,sig=None,fixed=False):
    K=len(h)//2;z=V[0];y=(x[:E]-z).copy();V=V-z;nblk=r.size;n=nblk*3
    sb=soft(y,h,K,min(0,V.min()),V.max());near=c2**2*(y**2+box(y**2,2))
    yl=np.clip(x-z,-9,9);wide=box(yl**2,500)[:E]
    if sig is None:sig=np.sqrt(s0**2+c0**2*wide+near)
    p=lambda a:a.ctypes.data_as(D);ip=lambda a:a.ctypes.data_as(C.POINTER(C.c_int));R=np.ascontiguousarray(r.reshape(-1).astype('u1'));SV=np.array(SYM,'i4')
    for it in range(iters):
        sg=sig.copy()
        if not fixed:sg[-6:]*=10
        yr=y[::-1].copy();w=(1/(2*sg**2))[::-1].copy();hr=h[::-1].copy();Vr=V[REV].copy();sr=sb[::-1].copy()
        sym=np.zeros(n,'i1');Ro=np.zeros(nblk,'u1');sc=C.c_double();nl=C.c_int()
        lib3.decode(p(yr),p(w),E,p(hr),K,p(Vr),p(sr),7,ip(SV),ip(CL),ip(CV),R.ctypes.data_as(B),nblk,p(fl),8,beam,C.c_double(keep),C.c_double(pch),sym.ctypes.data_as(C.POINTER(C.c_int8)),Ro.ctypes.data_as(B),C.byref(sc),C.byref(nl))
        v=np.zeros(n,int);v[sym>=0]=np.array(SYM)[sym[sym>=0]]
        s=''.join(code(int(a)) for a in v[nl.value:]);bst=None
        for pad in range(8):
            t=(s+'1'*pad).rjust(E*8,'0')[-E*8:];b=np.packbits(np.frombuffer(t.encode(),'u1')-48);res=y-np.convolve(V[b],h,'same');q=(res[:-6]**2/sg[:-6]**2).sum()
            if bst is None or q<bst[0]:bst=(q,pad,res,b)
        q,pad,res,b=bst
        if verbose:print('   pass',it,'score %.1f chi2/n %.2f pad %d rms resid %.4f of %.4f, nonzero %d first code %d'%(sc.value,q/E,pad,res[:-6].std(),y.std(),(v!=0).sum(),nl.value),flush=True)
        if fixed:break
        res[-6:]=res[-60:-6].std();sig=np.sqrt(s0**2+box(res**2,150)*1.2+near)
    return v,nl.value,sc.value,dict(r=res,b=b,sig=sg,pad=pad,R=Ro.reshape(r.shape))
def level(v,nl,r):
    Y=v.reshape(-1,3)[:,0];U=np.cumsum(Y);U=U-U[-1];return (U*2).reshape(r.shape)+r
def show(L,f,name,s=4):
    a=L.astype(float);a[:f]=np.nan;lo,hi=np.nanmin(a),np.nanmax(a);im=np.where(np.isnan(a),0,(a-lo)/max(hi-lo,1)*255).astype('u1');Image.fromarray(im).resize((128*s,128*s),0).save(name)
if __name__=='__main__':
    k=sys.argv[1];rk=sys.argv[2] if len(sys.argv)>2 else k;roll=int(sys.argv[3]) if len(sys.argv)>3 else 0;beam=int(sys.argv[4]) if len(sys.argv)>4 else 600
    q=np.load('ref_%s1.npz'%k);r=np.roll(np.load('ref_%s1.npz'%rk)['P'][:,:,0],roll,0);h=q['h'];fl=np.maximum(np.roll(q['fl'],roll,0),.5).reshape(-1).copy();
    if k in('caf5ccfe','b99377a0'):   # this sound stops 16 bytes before the refinement scan ends: those bits are unknown
        r=r.copy();r[127,84:]=r[126,84:];fl[-44:]=.01
    K=10;h=h[len(h)//2-K:len(h)//2+K+1]
    v,nl,sc,d=decode2(clip(k),TAB[k],LAY[k][0],h,r,fl,beam);r0=r;r=d['R'];L=level(v,nl,r.astype(int));f=nl//3//128+1
    print(k,'map of',rk,'moved',roll,'score %.1f'%sc,'levels',dict(zip(*[a.tolist() for a in np.unique(L[f:],return_counts=True)])),'vertical >1: %d'%(abs(np.diff(L[f:],axis=0))>1).sum(),'horizontal >1: %d'%(abs(np.diff(L[f:],axis=1))>1).sum(),'refinement bits changed',int((r!=r0).sum()),'chroma nz',(v.reshape(-1,3)[:,1:]!=0).sum())
    if rk==k and roll==0:np.savez('dc2_%s.npz'%k,v=v,nl=nl,L=L,f=f,sig=d['sig'],h=h,r=r,sc=sc);show(L,f,'dc2_%s.png'%k)
