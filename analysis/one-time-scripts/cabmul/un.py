import numpy as np,sys
from PIL import Image
S=sys.argv[1];g=np.load(S+"/mulrgb.npy").astype(int);z=np.load(S+"/meta.npz");miss=np.ones(4096,bool);miss[z["mn"]]=0;miss=miss.reshape(64,64)
R=253-g[...,0];B=g[...,2];G1=155-g[...,1];G2=155+g[...,1]
R=R.clip(0,255);G1=G1.clip(0,255);G2=G2.clip(0,255)
# choose G branch: >100 -> only low branch possible; else ambiguous -> the one nearer mean of R,B (rough)
G=np.where((G2>255)|(np.abs(G1-(R+B)/2)<=np.abs(G2-(R+B)/2)),G1,G2)
N=np.stack([R,G,B],-1).astype(np.uint8);N[miss]=(255,0,255)
np.save(S+"/N.npy",N)
a=np.kron(N,np.ones((14,14,1),np.uint8)); Rb=np.stack([R]*3,-1).astype(np.uint8);Bb=np.stack([B]*3,-1).astype(np.uint8)
Rb[miss]=(90,0,90);Bb[miss]=(90,0,90)
Image.fromarray(a).save(S+"/N.png");Image.fromarray(np.kron(np.concatenate([Rb,Bb],1),np.ones((12,12,1),np.uint8))).save(S+"/RB.png")
