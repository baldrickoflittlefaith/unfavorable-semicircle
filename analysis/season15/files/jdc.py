# Read the clips caf5ccfe, d7eb3980, 06c77a84 as the first scans of a progressive JPEG (128x128 blocks, 3 components, 4:4:4).
# DC first scan = one Huffman code per component ('0' = no change); DC refinement scan = 1 bit per component.
# usage: python3 jdc.py noise.pkl jdec.so clip outprefix [E R]   (E = clip byte where the DC scan ends, R = where the refinement scan starts)
import sys,functools,pickle,math,ctypes as C,numpy as np,collections
print=functools.partial(print,flush=True)
pkl,so,k,out=sys.argv[1:5]
d=pickle.load(open(pkl,'rb'));x=[v for m,v in d.items() if m.startswith(k)][0]['a'][1600:,0].astype('f8')
def alaw():
    t=[]
    for b in range(256):
        i=b^0x55;m=(i&15)<<4;e=(i&0x70)>>4;v=m+8 if e==0 else (m+0x108)<<(e-1);t.append(v if i&0x80 else -v)
    return np.array(t)/32768
T=(np.arange(256)-128)/128 if k.startswith('caf') else alaw()
Z=T[0];y=(x-Z).copy();V=(T-Z).copy()
LAY={'caf5ccfe':(5978,6162),'d7eb3980':(6005,6189)}
E,R=map(int,sys.argv[5:7]) if len(sys.argv)>6 else LAY[k]
L=10;H0=np.load(__file__.rsplit('/',2)[0]+'/ue4/firbase.npy')[12-L:12+L+1]
lib=C.CDLL(so);D=C.POINTER(C.c_double);I=C.POINTER(C.c_int)
def soft(y,h,n):
    b=np.zeros(n);yy=y[:n]
    for _ in range(300):
        r=yy-np.convolve(b,h,'same');b=np.clip(b+np.convolve(r,h[::-1],'same')*.8,min(0,V.min()),V.max())
    return b
def run(n0,n1,h,sig,codes,NX,start,beam,sb):
    MC=max(len(v) for v in codes.values())+1;cl=np.zeros((3*NX,MC),'i4');cv=cl.copy();cx=cl.copy();cp=np.zeros((3*NX,MC))
    for (c,s),v in codes.items():
        for i,(b,lp,nx) in enumerate(v):cl[c*NX+s,i]=len(b);cv[c*NX+s,i]=int(b,2);cp[c*NX+s,i]=lp;cx[c*NX+s,i]=nx
    oc=np.zeros((n1-n0)*8+99,'i4');ok=oc.copy();sc=C.c_double();ec=C.c_int();h=h.copy()
    p=lambda a:a.ctypes.data_as(D if a.dtype=='f8' else I)
    m=lib.decode(p(y),n0,n1,p(h),L,2,p(V),p(sb),len(sb),C.c_double(sig),beam,NX,MC,p(cl),p(cv),p(cp),p(cx),start,p(oc),p(ok),C.byref(sc),C.byref(ec))
    st=0;r=[]
    for c,q in zip(oc[:m][::-1].tolist(),ok[:m][::-1].tolist()):
        b,_,nx=codes[c,st][q];r.append((c,b));st=nx
    return r,sc.value,ec.value
l=math.log
rc={}
for s in(0,1):
    rc[0,s]=[('1',l(.95 if s else .05),1),('0',l(.05 if s else .95),0)]
    for c in(1,2):rc[c,s]=[('0',l(.97),s),('1',l(.03),s)]
h=H0/H0.sum();sig=.035;n=min(len(y),R+6144)
for it in range(4):
    sb=soft(y,h,n+40);r,sc,ec=run(R,n,h,sig,rc,2,1,60,sb);bits=''.join(b for _,b in r)[:(n-R)*8]
    v=V[[int(bits[i:i+8],2) for i in range(0,len(bits)//8*8,8)]];m=len(v)
    A=np.stack([np.pad(v,(L,L))[L-t:L-t+m] for t in range(-L,L+1)],1)[L:-L];q=y[R+L:R+m-L];h=np.linalg.lstsq(A.T@A+1e-3*np.eye(2*L+1),A.T@q,rcond=None)[0]
    res=(q-A@h).std();print('refine pass',it,'rms',round(res,4),'signal sd',q.std().round(3),'filter centre',h[L-2:L+3].round(3));sig=min(max(res,.012)*1.3,.06)
bits=bits[:len(bits)//3*3];P=np.zeros(49152,int);P[:len(bits)]=[int(c) for c in bits];P=P.reshape(128,128,3);print('refinement bits set: Y %.3f Cb %.3f Cr %.3f'%tuple(P.mean((0,1))))
np.save(out+'_refine.npy',P)
dc={}
for c in range(3):
    p=.985 if c==0 else .994;o=[('0',l(p),0)]
    for n_,w in((1,.8),(2,.15),(3,.05)):
        o+=[('1'*n_+'0'+format(a,'0%db'%n_),l((1-p)*w/2**n_),0) for a in range(2**n_)]
    dc[c,0]=o
sb=soft(y,h,E+60);r,sc,ec=run(0,E,h,sig*1.2,dc,1,7,120,sb)
print('DC scan score %.0f, codes %d = %.2f blocks, non-zero %d'%(sc,len(r),len(r)/3,sum(b!='0' for _,b in r)),'next component',ec)
print(collections.Counter(t for t in r if t[1]!='0').most_common(16));pickle.dump((r,ec,h),open(out+'_dc.pkl','wb'))
