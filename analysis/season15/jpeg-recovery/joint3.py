from dc import *
lj=C.CDLL('./libjoint3.so');lj.run.restype=C.c_double
I8=C.POINTER(C.c_int8)
PH=np.array([0,2,7,10,14,18,22,26.])
def setup(k,s0=.008,c0=.12,cn=.1,other=None):
    x=clip(k) if other is None else (clip(k)+clip(other))/2
    E,R=LAY[k];V=TAB[k];z=V[0];V=V-z;yy=x-z;wide=box(yy**2,500);near=cn**2*(yy**2+box(yy**2,2))
    sig=np.sqrt(s0**2+c0**2*wide+near);h=np.load('ref_%s1.npz'%k)['h']
    w=1/(2*sig**2);wd=w[:E].copy();wd[-14:]*=np.linspace(1,.02,14);nr=6144;wr=w[R:R+nr].copy()
    if k in('caf5ccfe','b99377a0'):wr[6126:]=0   # this sound has stopped by then
    wr[:8]*=.1
    return dict(y=yy[:E].copy(),w=wd,E=E,yr=yy[R:R+nr].copy(),wr=wr,h=h.copy(),V=V.copy(),sig=sig)
def anneal(d,L,pad,nmove,T0,T1,seed=1,ph=PH,boxr=(0,128,0,128),pc=0.,anchor=0):
    if L.ndim==2:L=np.stack([L,0*L,0*L])
    L=np.ascontiguousarray(L.astype('i1')).copy();pd=C.c_int(pad);out=np.zeros(6);rd=np.zeros(d['E']);rr=np.zeros(len(d['yr']));p=lambda a:a.ctypes.data_as(D)
    e=lj.run(p(d['y']),p(d['w']),d['E'],p(d['yr']),p(d['wr']),len(d['yr']),p(d['h']),len(d['h'])//2,p(d['V']),p(ph),L.ctypes.data_as(I8),C.byref(pd),C.c_long(nmove),C.c_double(T0),C.c_double(T1),C.c_uint64(seed),(C.c_int*4)(*boxr),C.c_double(pc),anchor,p(out),p(rd),p(rr))
    return e,L.astype(int),pd.value,out,rd,rr
def regions(r):
    lab=-np.ones(r.shape,int);sz=[]
    for i in range(128):
        for j in range(128):
            if lab[i,j]<0:
                n=len(sz);st=[(i,j)];lab[i,j]=n;c=0
                while st:
                    a,b=st.pop();c+=1
                    for u,w in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=u<128 and 0<=w<128 and lab[u,w]<0 and r[u,w]==r[a,b]:lab[u,w]=n;st.append((u,w))
                sz.append(c)
    return lab,np.array(sz)
