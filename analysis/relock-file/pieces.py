import sys; sys.path.insert(0,"."); from lib import *
"""Search pieces: the mean of the two copies of a returned passage, inside one plateau. python -B pieces.py OUT.npy VALUES PIECES_PER_RANGE "((FROM,TO),)" PLATEAUS.npy"""
h=np.load(W+"/h.npy",mmap_mode="r"); r=np.load(W+"/"+(sys.argv[5] if len(sys.argv)>5 else "plat.npy")+""); T=SR/2773.; m=int(sys.argv[2]); per=int(sys.argv[3]); out=[]; info=[]
for lo,hi in eval(sys.argv[4]):
    q=r[(r[:,0]>lo*SR)&(r[:,0]<hi*SR)&(r[:,1]-r[:,0]>=m*T+100)]; print(lo,hi,"long enough",len(q))
    q=q[np.argsort(-(q[:,1]-q[:,0]))][:per]
    for s,e,l in q:
        c0=(s+e)/2-m*T/2; p=[]
        for c in (0,1): p.append([(np.interp(c0+(np.arange(m)+f)*T-int(s)+50,np.arange(e-s+100),h[int(s)-50:int(e)+50,c])+np.interp(c0+(np.arange(m)+f)*T-int(s)+50,np.arange(e-s+100),h[int(s+l)-50:int(e+l)+50,c]))/2 for f in (0,.5)])
        out.append(p); info.append(c0/SR)
np.save(sys.argv[1],np.array(out,"f4")); np.save(sys.argv[1][:-4]+"_t.npy",np.array(info)); print(np.array(out).shape,np.round(info,2))
