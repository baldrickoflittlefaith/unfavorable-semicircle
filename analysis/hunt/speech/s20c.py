import sys,csv,pickle,collections,glob; sys.path.insert(0,sys.argv[1]); from lib import *
from math import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); sr=4000; N=1<<21
x=np.fromfile(glob.glob(R+"/pcm/*DELOCK*")[0],np.int16).reshape(-1,2).mean(1); C=Chunk(x,N,sr,(90,1900),0,len(x)); W=Chunk(x,N,sr,(90,1900),1,len(x))
a=O["cd022736"][4]; print("cd022736 len",len(a)/16000,"rms/0.25s",[round(float(a[i:i+4000].std()),3) for i in range(0,len(a),4000)])
b=resamp(a,16000,sr)
for w in (.5,1,2):
    for s in np.arange(0,4.02-w,w/2):
        t=b[int(s*sr):int((s+w)*sr)]; r=C.ncc(np.fft.rfft(t,N),len(t)); q=W.ncc(np.fft.rfft(t,N),len(t)); print("win",w,"at",s,"raw %.2f @%.2f"%(r.max(),r.argmax()/sr),"white %.2f @%.2f"%(q.max(),q.argmax()/sr))
# letters inside every S20 clip, by position
T=templates(sr)
for h,v in O.items():
    if 20 in v[1]:
        c=resamp(v[4],16000,sr); n=1<<16
        res=[]
        for wh in(0,1):
            Q=Chunk(c,n,sr,(90,1700),wh,len(c)); M=np.array([Q.ncc(np.fft.rfft(t,n),len(t)) for t in T]); 
            m=M.max(1); k=np.argsort(-m)[:3]; res.append([(AL[i],round(M[i].argmax()/sr,2),round(float(m[i]),2)) for i in k])
        print(h,v[0],v[2],res)
# order statistics
s=[11,21,7,17,7,10,20,0,17,33,7,7,4,5,5,24,4,11,19,1,23,23,9,23,16,22,11,10,21,22,17,15,11,18,8,17,0,14,0,18,1,7,12,15,10,16,1,6,3,17,24,13,11,16,33,24,6,2,10,0,4,2,0,12,-1,16,16,1,18,14,10,7,20,20,11,10,1,6,-1,10,-1,3,23,12,5,33,22,6,8,16,20,15,17,8,21,22,9,11,8,6,10,21,5,11,1,15,17,9,17,5,1,2,33,21,16,0,-1,8,12,1,19,24,10,7,2,17,15,6,11,9,17,10,17,10,12,6,15,16,20,22,21,9,21,22,16,22,20,3,5,9,33,-1,20,24,10,11,12,16,22,22,17,2,15,8,23,20,14,20,21,12,18,16,12]
c=collections.Counter(s); n=len(s); print("chi2 25df",sum((v-n/26)**2/(n/26) for v in c.values()),"IoC*26",26*sum(v*(v-1) for v in c.values())/n/(n-1))
m=sorted(c,key=lambda q:(q if q>=0 else 25)); print("time order as letters","".join(chr(65+m.index(q)) for q in s))
d=collections.Counter((b-a) for a,b in zip(s,s[1:])); print("adjacent equal",d[0],"expect",(n-1)/26,"next-slice steps",d[1],"prev",d[-1])
bi=collections.Counter(zip(s,s[1:])); print("repeated pairs",[(k,v) for k,v in bi.items() if v>2])
