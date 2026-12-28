import sys,glob,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
K=pickle.load(open(R+"/ls_keys.pkl","rb")); O=pickle.load(open(R+"/nonchar.pkl","rb")); z=np.concatenate([np.load(f) for f in glob.glob(R+"/ls_LOCK*.npy")]); res=[]
for j in range(len(K)):
  for c in(0,1):
    for w in(0,1):
        q=z[(z[:,0]==j)&(z[:,1]==c)&(z[:,2]==w)]; s=q[:,5]; md=np.median(s); b=(np.quantile(s,.9)-md)/1.884+1e-6; k=int(s.argmax()); res.append(((s[k]-md)/b+.3665,K[j],O.get(K[j],("mislabelled 3",))[0],"LR"[c],w,round(q[k,3],2),round(q[k,4],1),round(s[k],3),round(md,3)))
res.sort(key=lambda r:-r[0]); print(len(z)); [print("y=%.1f p*n=%.2g"%(r[0],len(z)*np.exp(-r[0])),r[1:]) for r in res[:12]]
