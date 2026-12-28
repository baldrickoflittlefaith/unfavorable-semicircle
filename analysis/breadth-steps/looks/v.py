import sys; A=sys.argv[1]; sys.argv=["",A+"/bp",A+"/bs"]; sys.path[:0]=["analysis/breadth-steps"]
from chain import *
x=np.load(BS+"/fine.npz")["x"]
def ana(x,show=True):
    C,cp,w=chain(x[0],shr=x[1],box=x[2:].reshape(-1,4)); m=common(F,C,len(C)-len(F),300); L=ALL[w]; un=np.ones(len(C),bool); un[m[:,1]]=0; un[:m[0,1]]=0; good=np.unique(L[m[:,1]]); bad=np.setdiff1d(L[un],good); return C,cp,w,m,L,un,good,bad
C,cp,w,m,L,un,good,bad=ana(x); print("list",len(C),"common",len(m),"surplus",un.sum(),"corners only in surplus",len(bad))
pos=np.empty((N,3)); pos[L.ravel()]=C.reshape(-1,3); rb=np.linalg.norm(pos[bad],axis=1); 
print("bad corners: copy, radius, x,y,z"); [print(int(b%n>=NC),round(float(r_),1),np.round(pos[b],2).tolist(), int(b%n%NC)) for b,r_ in sorted(zip(bad,rb),key=lambda t:t[1])[:60]]
uo=np.setdiff1d(np.arange(len(F)),m[:,0]); print("sent, not matched",len(uo),[(int(i),r[i].round(1).tolist(),F[i].round(1).tolist()) for i in uo][:25])
