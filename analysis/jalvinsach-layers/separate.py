"""Splits the values into sound A (shared by the copies) and sound B.  python -B separate.py WORK > separate.txt"""
import sys,json,numpy as np
W=sys.argv[1]+"/"; v=np.fromfile(W+"jv.f4","f4"); C=json.load(open(W+"jclock.json")); F=C["clock"]; n=len(v); r=np.round(v).astype("i1")
# plan: share of ticks at 0, +-1, +-2 in stretches of 450 ticks; class S (silent), 1 (one sound), 2 (two), m (mixed)
cl=[]
for i in range(0,n,450):
    a=np.abs(r[i:i+450]); g=[np.mean(a==k) for k in (0,1,2)]; cl.append("S" if g[0]>.97 else "1" if g[1]>.9 else "2" if g[1]<.15 else "m")
i=0; print("PLAN (video seconds; ticks): S silent, 1 one sound, 2 two sounds, m mixed")
while i<len(cl):
    j=i
    while j<len(cl) and cl[j]==cl[i]: j+=1
    if j-i>=6: print("  %8.1f to %8.1f  %8d %8d  %s"%(i*450/F,min(n,j*450)/F,i*450,min(n,j*450),cl[i]))
    i=j
s16=lambda a,b,m:(np.abs(a)==2)&(np.abs(b)==2)
def contra(d,p,q):
    a,b=r[p:q],r[p+d:q+d]; m=min(len(a),len(b)); a,b=a[:m],b[:m]; k=s16(a,b,0); return k.sum(),np.mean(a[k]!=b[k])
for nm,D,p,q in (("1-2",3609.5226393,95,3520),("2-3",3654.7447175,3705,4480),("1-3",7264.2673577,95,870)):
    d0=D*F; p,q=int(p*F),int(q*F); res=[(contra(int(round(d0))+j,p,q),j) for j in range(-3,4)]; (k,c),j=min(res,key=lambda t:t[0][1]); w=contra(int(round(d0))+j+1000,p,q)
    print("copies %s: distance %.4f +- %.4f ticks; best whole number %d; contradictions %.3f%% of %d ticks; 1,000 ticks wrong %.1f%%; neighbours %s"%(nm,d0,.0005*0+.2/44100*F,round(d0)+j,100*c,k,100*w[1]," ".join("%.1f"%(100*t[0][1]) for t in res)))

# separation: A on the ticks of copy 1; o1.. = start of each copy
O=[0,3369744,6781706]; L=3369744; A=np.zeros(L,"i1"); Y=np.zeros((3,L),"i1")
for c,o in enumerate(O): q=r[o:o+L]; Y[c,:len(q)]=q
p0,p1=84275,3293710            # both sounds playing for certain (edges: edges.py)
for c in range(3):
    e=p1 if c<2 else 818010; q=Y[c,:e]; k=np.abs(q)==2; k[:p0]=False; A[:e][k]=q[k]//2
use=np.arange(p0,p1); three=use<818010; print("A fixed at %.2f%% of ticks where three copies overlap, %.2f%% where two; by one copy alone %.2f%%"%(100*np.mean(A[use[three]]!=0),100*np.mean(A[use[~three]]!=0),100*np.mean(np.abs(Y[0,use])==2)))
np.save(W+"A.npy",A); np.save(W+"r.npy",r)
B=np.zeros(n,"i1"); known=np.zeros(n,bool)
for c,o in enumerate(O):
    e=p1 if c<2 else 818010; k=np.nonzero(A[:e])[0]; k=k[k>=p0]; k=k[k+o<n]; B[k+o]=r[k+o]-A[k]; 
odd=np.mean(np.abs(B[B!=0])!=1); print("B found at %.1f%% of all ticks; not +-1 in %.3f%%"%(100*np.mean(B!=0),100*odd)); np.save(W+"B.npy",B)
for nm,q in (("A",A[p0:p1]),("B, copy 1",B[p0:p1]),("B, copy 2",B[p0+O[1]:p1+O[1]])):
    k=q!=0; print(nm,"share of +1 among known: %.3f"%np.mean(q[k]>0),"; likeness with the next value %.3f"%np.mean((q[1:]*q[:-1])[k[1:]&k[:-1]].astype(float)))
a,b=A[p0:p1].astype(int),[B[p0+o:p1+o].astype(int) for o in O[:2]]; g=lambda x,y:np.mean((x*y)[(x!=0)&(y!=0)]); print("likeness A-B1 %.3f, A-B2 %.3f, B1-B2 %.3f"%(g(a,b[0]),g(a,b[1]),g(*b)))
for a,b in ((23,925),(23795,84265),(3293720,3454005),(6663465,6865970),(7599728,7748955),(7772518,7776951)): B[a:b]=np.clip(r[a:b],-1,1)     # one sound only: B itself
np.save(W+"B.npy",B); print("with the stretches where B plays alone: B known at %.1f%% of all ticks"%(100*np.mean(B[:7776951]!=0)))
