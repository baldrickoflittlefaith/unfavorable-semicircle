"""The test shapes as closed meshes, for Blender. Fine net from a turned cube, corners moved onto the surface. Usage: meshes.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh"]
import numpy as np, remesh as R
W=sys.argv[1]; T=R.rot((.3,1,.5),33)
def coral(p):      # a ball with winding holes all through it; the holes repeat every 0.31, which is no whole number of boxes
    k=2*np.pi/.31; q=(p@R.rot((1,2,.5),20))*k; g=(np.sin(q[...,0])*np.cos(q[...,1])+np.sin(q[...,1])*np.cos(q[...,2])+np.sin(q[...,2])*np.cos(q[...,0]))/k; return np.maximum(R.ball(p),-g)
SHAPES={**R.SHAPES,"coral":coral}
if __name__=="__main__":
    for i,(n,f) in enumerate(SHAPES.items()):
        g=lambda p:f(p@T.T); D=8; V,F,_=R.remesh(g,D,"smooth",box=(np.full(3,-1.21),np.full(3,1.17))); side=2.38/.9; org=-.02-side/2; P=(org+V*side)@T.T
        h=1e-4
        for _ in range(8):
            v=f(P); G=np.stack([f(P+h*np.eye(3)[a])-f(P-h*np.eye(3)[a]) for a in range(3)],1)/(2*h); s=np.clip(v/np.maximum((G**2).sum(1),.2),-.004,.004); P=P-s[:,None]*G
        P=P.astype(np.float32); np.savez("%s/in%d.npz"%(W,i),V=P,F=F); e=np.sort(np.stack([F,np.roll(F,-1,1)],-1).reshape(-1,2),1); c=np.unique(e,axis=0,return_counts=True)[1]
        print(n,len(P),"corners",len(F),"faces; largest distance from the surface %.5f, 99%% %.6f"%(np.abs(f(P)).max(),np.quantile(np.abs(f(P)),.99)),"| edges with other than 2 faces:",(c!=2).sum(),"| bounds",P.min(0),P.max(0),flush=True)
