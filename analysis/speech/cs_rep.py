import sys,glob,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
pre=sys.argv[2]; K=pickle.load(open(R+f"/{pre}_keys.pkl","rb")); z=np.concatenate([np.load(f) for f in sorted(glob.glob(R+f"/out_{pre}_*.npy"))]); O=pickle.load(open(R+"/nonchar.pkl","rb"))
print("tests",len(z)); res=[]
for j in range(len(K)):
    for w in(0,1):
        q=z[(z[:,0]==j)&(z[:,1]==w)]
        if not len(q): continue
        lv=np.log(q[:,3]); b=np.floor((lv-lv.min())/.1).astype(int); s=q[:,5]
        for B in np.unique(b):
            m=b==B; v=s[m]; md=np.median(v); g=np.quantile(v,.9)-md+1e-6   # Gumbel: scale from median->90% (2.2504-0.3665=1.884 beta)
            beta=g/1.884; mu=md-.3665*beta; k=int(v.argmax()); y=(v[k]-mu)/beta; res.append((y,j,w,*q[m][k][2:]))
res.sort(key=lambda r:-r[0]); print("bins",len(res)); n=len(z)
for r in res[:28]: 
    k=K[r[1]]; print("y=%.1f p*tests=%.2g"%(r[0],n*np.exp(-r[0])),k,O[k][:2] if isinstance(k,str) and k in O else "", "white" if r[2] else "raw",AL[int(r[3])],"speed %.3f t=%.2f score %.2f"%r[4:7])
