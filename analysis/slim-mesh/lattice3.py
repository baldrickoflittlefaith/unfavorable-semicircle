import sys,pickle; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
at,cell,orient,tri,L,lab=pickle.load(open(o+"/join.pkl","rb")); F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); X=rounds(F); K=rounds(cl[:,None])[:,:,0]==0
i=max(at,key=lambda i:len(at[i])); own=np.full(P,-1); cells=list(cell[i]); g2c={g:n for n,c in enumerate(cells) for g in cell[i][c]}; own=np.array([g2c.get(g,-1) for g in lab])
C=np.full((6,len(cells),3),np.nan); N=np.zeros((6,len(cells)),int)
for k in range(6):
    for n in range(len(cells)):
        m=(own==n)&K[k]; N[k,n]=m.sum()
        if m.any(): C[k,n]=np.median(X[k,m],0)
np.savez(o+"/cells.npz",C=C,N=N,cells=np.array(cells)); print("cells with an undisturbed colour, by round",(N>0).sum(1),"with 2 or more",(N>1).sum(1))
x=np.concatenate([C[k][N[k]>1] for k in range(5)]); x=x-x.mean(0); rng=np.random.default_rng(0); gs=rng.uniform(-.35,.35,(400000,3)); gs=gs[(np.linalg.norm(gs,axis=1)>.07)&(np.linalg.norm(gs,axis=1)<.35)]
def pk(x): 
    v=np.concatenate([np.abs(np.exp(2j*np.pi*(gs[a:a+4000]@x.T)).mean(1)) for a in range(0,len(gs),4000)]); j=np.argsort(-v)[:12]; return [(gs[q].round(3).tolist(),round(float(1/np.linalg.norm(gs[q])),2),round(float(v[q]),3)) for q in j]
print("strongest waves (vector, spacing in levels, strength)"); [print("  ",z) for z in pk(x)]; print("blurred by 3 levels:",[z[1:] for z in pk(x+rng.normal(0,3,x.shape))[:4]]); print("points",len(x),"chance level",len(x)**-.5)
c=np.array(cells); d=[np.nanmedian(np.linalg.norm(C[k][:,None]-C[k][None],axis=2)[(np.abs(c[:,None]-c[None]).sum(2)==1)]) for k in range(6)]; print("median colour distance of grid neighbours, by round",np.round(d,1),"of any two",[np.nanmedian(np.linalg.norm(C[k][:400,None]-C[k][None,400:800],axis=2)).round(1) for k in range(6)])
