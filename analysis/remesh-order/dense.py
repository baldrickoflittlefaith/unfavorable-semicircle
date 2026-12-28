"""A second control as crowded as LOCUS: small four-cornered blocks (tetrahedra) thrown at random into cubes of 4 boxes, for Blender's Remesh. nice PYTHON -B analysis/remesh-order/dense.py OUT COUNT SIZE"""
import sys, numpy as np
o,K,S=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); r=np.random.default_rng(11); g=np.stack(np.meshgrid(*[np.arange(32)]*3,indexing="ij"),-1).reshape(-1,3); c=(g+.5)*4; q=c[(np.linalg.norm((c-64)/[57.6,46,46],axis=1)<1)&(r.random(len(c))<.62)]
b=np.repeat(q,K,0)+r.uniform(-1.6,1.6,(len(q)*K,3)); T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*S; A=np.linalg.qr(r.normal(size=(len(b),3,3)))[0]; A*=np.linalg.det(A)[:,None,None]; V=b[:,None]+np.einsum("ij,njk->nik",T,A); F=(np.arange(len(b))[:,None,None]*4+np.array([[0,1,2],[0,3,1],[0,2,3],[1,3,2]]))
V=np.r_[V.reshape(-1,3),[[6.4,64,64],[121.6,64,64]]]; np.savez(o,V=V[(V[:,0]>-1)],F=F.reshape(-1,3)); print(len(q),"cubes",len(b),"blocks",len(V))
