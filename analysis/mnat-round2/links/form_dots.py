"T7. python3 -B form_dots.py form-picture.npy"
import sys,numpy as np
P=np.load(sys.argv[1]).astype(float);H,W,_=P.shape;A=P[:,-100:];print("picture",P.shape)
g=np.median(P[:,60:1600].reshape(-1,3),0) if W>1600 else np.median(P.reshape(-1,3),0);Y,U,V=A[...,0],A[...,1],A[...,2];on=(Y<80.5)|(Y>83.5)
best=max(((np.mean([on[(yy+4*k):, xx+4*(k%2):][::8,::8].mean() for k in range(2)]),yy,xx) for yy in range(8) for xx in range(8)))
print("lattice of 4 rows, alternate rows moved by 4: best start",best[1:],"share of centre pixels filled %.3f"%best[0])
yy,xx=best[1:];L=[]
for k,r in enumerate(range(yy,H-2,4)):
    for c in range(xx+4*(k%2),99,8):
        q=A[max(0,r-1):r+2,max(0,c-1):c+2].reshape(-1,3).mean(0);L.append((r,c,*q))
L=np.array(L);y,u,v=L[:,2]-82,L[:,3]-128,L[:,4]-128
cl=np.where(L[:,2]<55,0,np.where((v>40),1,np.where((u>0)&(v<-15)&(L[:,2]>95),2,3)));names=["dark","pink or red","blue-green","other"]
for a in range(0,100,20):
    m=(L[:,1]>=a)&(L[:,1]<a+20);f=[(cl[m]==i).mean() for i in range(4)];print("columns %d to %d from the left of the strip: %d places;"%(a,a+19,m.sum())," ".join("%s %.2f"%z for z in zip(names,f)))
fill=np.array([on[max(0,int(r)-1):int(r)+2,max(0,int(c)-1):int(c)+2].mean()>.5 for r,c in L[:,:2]]);print("places filled: %.3f of %d in the last 100 columns, last 50: %.3f"%(fill.mean(),len(L),fill[L[:,1]>=50].mean()))
R={}
for r in np.unique(L[:,0]):R[int(r)]=(cl[(L[:,0]==r)&(L[:,1]>=40)]==0).mean()
print("rows of places wholly dark:",sum(v==1 for v in R.values()),"of",len(R),"; partly dark:",sum(0<v<1 for v in R.values()))
