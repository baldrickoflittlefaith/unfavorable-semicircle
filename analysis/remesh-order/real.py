"""D: the solid worked out from the list, through the real Blender.  PYTHON real.py WORK SHAPE mesh   |   BLENDER blend.py WORK/r-SHAPE.npz WORK/b-SHAPE.npz BLOCKS 7 0.9   |   PYTHON real.py WORK SHAPE compare"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, rule
W,s,what=sys.argv[1:4]; Z=np.load(f"{W}/solid-{s}.npz"); S=Z["S"]>0; n=128
if what=="mesh":
    Q=[]                                                          # a small cube round every inside grid corner; only sides that face the outside are kept
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3; A=np.argwhere(np.diff(S.astype(np.int8),axis=a)!=0); up=S[tuple(A.T)]; o=A+.5; E=np.eye(3); q=np.stack([o+(-1*E[b]-1*E[c])*1+E[b]*0+0,o-E[c],o,o-E[b]],1)
        q[:]+=.5*0; q=np.stack([o+E[b]*u+E[c]*v for u,v in ((0,0),(1,0),(1,1),(0,1))],1); q[...,b]-=1; q[...,c]-=1; q[~up]=q[~up][:,::-1]; Q.append(q)
    Q=np.concatenate(Q); V,F=np.unique(Q.reshape(-1,3),axis=0,return_inverse=True); F=F.reshape(-1,4); t=np.array([[0,0,0],[.1,0,0],[0,.1,0],[0,0,.1]]); k=len(V)
    V=np.r_[V,6.4+t,121.6-t]; T=np.array([[0,2,1,1],[0,1,3,3],[0,3,2,2],[1,2,3,3]])                          # two tiny blocks, inside one grid box each, so that Blender takes the same cube
    G=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]],T[:,:3]+k,T[:,:3][:,::-1]+k+4]); np.savez(f"{W}/r-{s}.npz",V=V,F=G); print(s,"solid of",int(S.sum()),"grid corners,",len(F),"sides")
else:
    R=rule.remesh(7).reshape(-1); B=np.load(f"{W}/b-{s}.npz"); m=B["P"].astype(float).mean(1); f=np.abs(m-np.round(m)); d=np.argmax(f,1); g=np.round(m-.5*np.eye(3)[d]).astype(int); e=((d*n+g[:,0])*n+g[:,1])*n+g[:,2]; print(s,"Blender's faces",len(e),"| off the middle of an edge by at most %.3f"%np.abs(m-g-.5*np.eye(3)[d]).max(),"| in the rule's order at every step:",bool((np.diff(R[e])>0).all()),"| cube",B["org"].round(2),B["side"].round(2))
    L=Z["e"]; pos=np.full(len(R),-1); pos[e]=np.arange(len(e)); q=np.where(L>=0,pos[L.clip(0)],-1); st=np.diff(q); good=(q[1:]>=0)&(q[:-1]>=0)&(st==1); r=np.diff(np.r_[-1,np.nonzero(~good)[0],len(good)]); print("   groups in the list %d | on a face of Blender's %.4f | next group on Blender's next face %.4f | longest run in step %d, middle run (weighted) %d | Blender's faces with no group %.4f"%(len(L),(q>=0).mean(),good.mean(),r.max(),np.sort(np.repeat(r,r))[r.sum()//2],1-len(np.unique(q[q>=0]))/len(e)))
