"""Last look at DUAL's pairs. PYTHON -B dualpairs.py WORK"""
import sys, numpy as np; from place import groups; np.set_printoptions(precision=3,suppress=True,linewidth=170)
T=groups(sys.argv[1],"dual"); big=np.linalg.norm(T-np.roll(T,1,1),axis=2).min(1)>1.2; a,b=T[:-1],T[1:]; m=np.linalg.norm(a[:,:,None]-b[:,None],axis=3)<.6; ok=big[:-1]&big[1:]
S={"23=2'1'":m[:,1,1]&m[:,2,0],"31=1'3'":m[:,2,0]&m[:,0,2],"12=3'2'":m[:,0,2]&m[:,1,1]}; ev=np.where(ok&(S["23=2'1'"]|S["31=1'3'"]|S["12=3'2'"]))[0]; print("sure pairs",len(ev),"of",ok.sum())
d=np.diff(ev); same=(d%2==0); print("(i) distance to the next sure pair, share at an even distance (0.5 = no memory):",[("%d-%d"%(l,h),int(((d>=l)&(d<=h)).sum()),round(float(same[(d>=l)&(d<=h)].mean()),2)) for l,h in ((1,2),(3,4),(5,6),(7,10),(11,20),(21,40),(41,100),(101,400))])
N=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); ax=np.abs(N).argmax(1); sg=np.sign(N[np.arange(len(N)),ax])
for k,s in S.items(): w=s&ok; print("(ii)",k,int(w.sum()),"by axis and sign of the normal",np.array([[(w&(ax==d)&(sg==g)).sum() for g in (1,-1)] for d in range(3)]).tolist())
N2=np.cross(b[:,1]-b[:,0],b[:,2]-b[:,0]); c=(N*N2).sum(1)/np.linalg.norm(N,axis=1)/np.linalg.norm(N2,axis=1); print("(iii) cosine between the two triangles, percentiles 10 25 50 75:",np.percentile(c[ev],[10,25,50,75]))
q={"23=2'1'":(1,2),"31=1'3'":(2,0),"12=3'2'":(0,1)}
for k,s in S.items(): w=s&ok; i,j=q[k]; o=3-i-j; L=np.linalg.norm; di=L(a[w][:,i]-a[w][:,j],axis=1); s1=L(a[w][:,i]-a[w][:,o],axis=1); s2=L(a[w][:,j]-a[w][:,o],axis=1); print("     ",k,"shared side longest in %.0f%% of first triangles; median shared %.2f, others %.2f %.2f levels"%(100*((di>s1)&(di>s2)).mean(),np.median(di),np.median(s1),np.median(s2)))
