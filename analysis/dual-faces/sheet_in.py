"""Chart 3's net of 100 x 100 points, each the average of its uses.  PYTHON -B sheet_in.py WORK OLDWORK"""
import sys, numpy as np; from points import fend
W,O=sys.argv[1:3]; T=fend(W)[2+2*29403:2+3*29403].reshape(99,99,3,3); S=np.zeros((100,100,3)); N=np.zeros((100,100,1))
for j,(a,b) in enumerate(((0,1),(1,1),(0,0))): S[a:a+99,b:b+99]+=T[:,:,j]; N[a:a+99,b:b+99]+=1
P=S/np.maximum(N,1); i,j=np.where(N[...,0]==0); P[i,j]=(P[np.clip(i-1,0,99),j]+P[i,np.clip(j-1,0,99)])/2; P[...,0]=np.linspace(0,255,100)[None]; P[...,1]=np.linspace(0,255,100)[:,None]      # red and green are the net itself
print("blue runs",P[...,2].min().round(1),P[...,2].max().round(1),"points without a use",len(i)); np.save(O+"/chart3.npy",np.clip(np.rint(P),0,255))
