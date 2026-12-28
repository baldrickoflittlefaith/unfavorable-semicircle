# joint byte decode of the shared picture file from caf5ccfe (u8) and d7eb3980 (A-law), or 06c77a84 alone; M-algorithm through FIR
import sys,numpy as np,pickle;sys.path.insert(0,'.')
import clips as C
d=pickle.load(open(C.P,'rb'));g=lambda k:[v for m,v in d.items() if m.startswith(k)][0]['a'][1500:,0].astype('f8')*128
h0=np.load('firbase.npy')
mode=sys.argv[1];n=12420
if mode=='pair':
    a,b=g('caf5ccfe'),g('d7eb3980')
    # find relative shift using energy of deviations
    A=np.abs(a+128)[:13500];Bq=np.abs(b+21.5)[:13500]
    A[13900-1500:]=0
    r=[(np.corrcoef(A[2000:12000],Bq[2000+s:12000+s])[0,1],s) for s in range(-40,41)];print(sorted(r)[::-1][:3]);sh=max(r)[1]
    X=[a[100:100+n],b[100+sh:100+sh+n]];T=[C.TAB['u8']*128,C.TAB['alaw']*128]
else:
    X=[g('06c77a84')[100:100+n]];T=[C.TAB['alaw']*128]
H=[h0.copy() for _ in X];SG=[6.]*len(X);R=5
pad=[np.concatenate([x,np.zeros(40)]) for x in X]
def decode(sg,prior):
    BW=300
    hist=np.zeros((1,2*R),'i2');sc=np.zeros(1);back=[]
    tr=[t.astype('f8') for t in T]
    for i in range(n+R):
        # new byte i; when known, score sample j=i-R using bytes j-R..j+R = i-2R..i
        c=np.arange(256)
        j=i-R
        tot=np.repeat(sc[:,None],256,1)+prior[None]
        if j>=0:
            for x,t,h,s in zip(pad,tr,H,sg):
                f=(t[hist]*h[12-R+np.arange(2*R)[::-1]+1][None]).sum(1) # byte at i-2R+q has lag j-(i-2R+q)=R-q
                y=f[:,None]+t[c][None]*h[12-R]
                tot-=np.minimum((x[j]-y)**2/(2*s*s),12)
            # partial early term for current sample using known past (cheap look-ahead)
        la=0
        for x,t,h,s in zip(pad,tr,H,sg):
            la=la-np.minimum((x[min(i,n)]-(t[hist][:,-1:]*h[13]+t[c][None]*(h[12]+h[11]+h[12-2]+h[12-3])))**2/(2*(28*np.sqrt(1)+0)**2),4)
        q=(tot+la).ravel();k=min(BW,q.size);o=np.argpartition(-q,k-1)[:k]
        # merge states identical in last 2R bytes automatically distinct
        p,cc=o//256,o%256
        sc=tot.ravel()[o];sc-=sc.max();hist=np.c_[hist[p][:,1:],cc];back.append((p.astype('i4'),cc.astype('u1')))
    i=int(sc.argmax());out=[]
    for p,cc in back[::-1]:out.append(cc[i]);i=p[i]
    return np.array(out[::-1][:n],'u1')
pr=np.full(256,-5.5);pr[0]=-1;pr[[0x92,0x49,0x24]]=-2.5
for k in(0x80,0x40,0x20,0x10,8,4,2,1,0xff):pr[k]=-4
for it in range(3):
    b=decode(SG,pr)
    for q,(x,t) in enumerate(zip(X,T)):
        y=t[b];G=12;M=np.array([np.pad(y,(G,G),mode='edge')[G-j:G-j+n] for j in range(-12,13)]).T
        v=np.arange(60,12200);hh=np.linalg.lstsq(np.r_[M[v],np.eye(25)*300],np.r_[x[v],h0*300],rcond=None)[0];r=x[v]-M[v]@hh;H[q]=hh;SG[q]=max(1.,1.48*np.median(abs(r-np.median(r))));print(it,q,'sd %.2f mad %.2f h0 %.3f sum %.3f'%(r.std(),SG[q],hh[12],hh.sum()))
    np.save('j_%s.npy'%mode,b);SG=[max(2.5,s*1.3) for s in SG]
import collections;print(collections.Counter(b[6300:12200].tolist()).most_common(30));print(collections.Counter(b[:6000].tolist()).most_common(20))
