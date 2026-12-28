# does any 1-s piece of one noise clip occur inside another noise clip (or itself again)?
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); A=pickle.load(open(S+"/clips.pkl","rb"))[0]
for p in("4d5ae083","8f19374a"): h=[k for k in A if k.startswith(p)][0]; O[p]=("mislabelled",[15 if p[0]=="4" else 20],0,"",A[h])
sr=4000; n=1<<17; K=[k for k in O if O[k][4].std()>1e-4]; X={k:resamp(O[k][4][:19*16000],16000,sr) for k in K}; B=(60,1950)
Q={k:Chunk(X[k],n,sr,B,0,len(X[k])) for k in K}; H={}; allv=[]
for k in K:
    e=[X[k][i:i+sr].std() for i in range(0,max(len(X[k])-sr,1),sr//2)]
    for j in range(len(e)):
        if e[j]<max(e)*.15: continue
        i=j*sr//2; t=X[k][i:i+sr]; F=np.fft.rfft(t,n)
        for m in K:
            q=Q[m].ncc(F,len(t)); 
            if m==k: q[max(0,i-200):i+200]=0
            z=float(q.max()); allv.append(z)
            if z>.5: H.setdefault((k,m),[]).append((round(i/sr,1),round(int(q.argmax())/sr,2),round(z,2)))
print("tests",len(allv),"quantiles",np.quantile(allv,[.5,.9,.99]).round(2))
for (k,m),v in H.items(): print(k,O[k][0],O[k][1],"->",m,O[m][1],v[:8],"" if len(v)<9 else len(v))
