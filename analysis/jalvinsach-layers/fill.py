"""Fills the ticks where every copy reads 0.  python -B fill.py WORK > fill.txt   -> A.npy, B.npy without gaps"""
import sys,numpy as np
W=sys.argv[1]+"/"; r=np.load(W+"r.npy").astype(int); v=np.fromfile(W+"jv.f4","f4"); two=2*np.clip(np.round(v/2),-1,1).astype(int); O=[0,3369744,6781706]; P0,P1,P3=84271,3293715,818016
from filllib import fill,rate
Y2=np.stack([two[P0:P1],two[P0+O[1]:P1+O[1]]]); Y3=np.stack([two[P0+o:P3+o] for o in O]); ca=cb=1.
for it in range(3):
    A,free,bad,m,sp,tie=fill(Y2,ca,cb); b=np.r_[Y2[0]-A,Y2[1]-A]; ca,cb=-np.log(rate(A)),-np.log(rate(b))
print("two copies: %.2f%% of ticks to fill, in %d runs, %d split, %d ties; ticks that fit no state %.4f%%; A jumps at 1 tick in %.1f, B at 1 in %.1f"%(100*free.mean(),m,sp,tie,100*bad.mean(),1/rate(A),1/rate(b)))
for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
    F,fr,_,_,_,_=fill(Y3[[a,b]],ca,cb); k=fr&(np.abs(Y3[c])==2); print("check, copy %d hidden: %d filled ticks fixed by it, right %.3f%%; every tick: %.3f%%"%(c+1,k.sum(),100*np.mean(F[k]==Y3[c][k]//2),100*np.mean(F[np.abs(Y3[c])==2]==Y3[c][np.abs(Y3[c])==2]//2)))
A3,fr3,_,_,_,_=fill(Y3,ca,cb); A[:P3-P0]=A3; print("three copies: %.2f%% of ticks to fill"%(100*fr3.mean()))
full=np.zeros(3369744,"i1"); full[P0:P1]=A; np.save(W+"A.npy",full); n=7776952; B=np.clip(r[:n],-1,1).astype("i1")
for c,o in enumerate(O): e=P3 if c==2 else P1; B[P0+o:e+o]=np.clip(two[P0+o:e+o]-full[P0:e],-1,1)
B[:23]=0; import handshake as H
for a,b in ((930,23789),(7748959,7772512)):
    i,s,k,hp=H.test("",a,b,show=False); g=np.sign(hp[i:i+b-a]); y=r[a:b]; q=np.where(np.abs(y)==2,y//2,np.where(np.abs(y)==1,y,-g)); B[a:b]=q
np.save(W+"B.npy",B); g=lambda x,y:np.mean(x.astype(int)*y); b1,b2=B[P0:P1],B[P0+O[1]:P1+O[1]]
print("B still 0 at %.2f%% of ticks; likeness A-B1 %+.3f, A-B2 %+.3f, B1-B2 %+.3f"%(100*np.mean(B[23:]==0),g(A,b1),g(A,b2),g(b1,b2)))
for nm,x in (("A",A),("B",B[23:])): print(nm,"on the upper level %.1f%% of the time; jumps at 1 tick in %.1f"%(100*np.mean(x>0),1/rate(x)))
