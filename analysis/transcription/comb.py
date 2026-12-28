import numpy as np,sys
sys.argv=[sys.argv[0],sys.argv[1]]
S=sys.argv[1]; src=open(S+"/sheet.py").read().split("for k,s,w")[0]; exec(src)
I=[2,3]+list(range(7,14))+list(range(18,36)); N=[c for c in range(1,50) if c not in I]
def norm(x,lo=1,hi=99):
    a,b=np.percentile(x,[lo,hi]); return np.clip((x-a)/(b-a)*255,0,255)
for k,s,w in (("brother",30,100),("belt",2,365),("rate",1,128)):
    m=np.load(f"{S}/ref7/my_{k}.npy")[::s].astype(float)
    z=m[:,I]; z=np.log1p(z); z=(z-z.mean(0))/z.std(0)
    c=np.corrcoef(z.T); ev,V=np.linalg.eigh(c); pc=z@V[:,-1]; pc*=np.sign(V[:,-1].sum())
    noise=m[:,N]; print(k,"eig",ev[::-1][:4].round(2),"sum of img cols",np.percentile(m[:,I].sum(1),[0,5,50,95,100]),"sum all",np.percentile(m.sum(1),[0,5,50,95,100]),"img col3 values",np.unique(m[:,2],return_counts=True)[0][:12])
    zero=(m[:,I]==0).sum(1)
    out=[norm(m[:,2],0,100),norm(z.mean(1)),norm(pc),norm(-zero.astype(float))]
    q={100:4,365:1,128:3}[w]; png(np.hstack([np.pad(np.repeat(np.repeat(o.reshape(w,w),q,0),q,1),2,constant_values=90) for o in out]),f"{S}/comb_{k}.png")
