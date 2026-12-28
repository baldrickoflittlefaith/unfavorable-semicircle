"""F1b: which three corners of a square do FEND's charts send? Every choice made by us and sent through VP8.  nice PYTHON -B charts2.py WORK"""
import sys, itertools, numpy as np; from decode import rgb; from ourvideo import send
np.set_printoptions(precision=2,suppress=True,linewidth=200); W=sys.argv[1]; F=np.concatenate([np.load(f"{W}/fend-{v}-webm.npy")[:50000,:3] for v in range(3)]); r,c=np.divmod(np.arange(9801),99); lo=99*40; n=1500
def fit(T,r,c):
    y=T.reshape(-1,3); p=np.tile(np.arange(3),len(T)); s=np.repeat((c>=3)&(c<96),3); A=np.stack([np.ones(len(y)),np.repeat(r,3),np.repeat(c,3),p==1,p==2],1).astype(float); return np.linalg.lstsq(A[s],y[s],rcond=None)[0]
R=[]; base=[]
for k in range(3):
    T=F[2+29403*k:2+29403*(k+1)].reshape(-1,3,3); s=slice(lo,lo+n); X=fit(T,r,c); R.append(fit(T[s],r[s],c[s])[3:]); m=T.mean(1); base.append((X[1:3],m[s] if k==2 else X[0]+np.outer(r[s],X[1])+np.outer(c[s],X[2])))
    print("chart",k+1,"Y, U, V: a row",X[1],"a column",X[2],"| place 2",X[3],"place 3",X[4],"| in the stretch used",R[-1][0],R[-1][1])
R=np.array(R); C=[(0,0),(1,0),(1,1),(0,1)]; S={"".join(str(i+1) for i in q):[C[i] for i in q] for q in itertools.permutations(range(4),3)}; S["held"]=[(0,0)]*3; S["along the row"]=[(0,-1/3),(0,0),(0,1/3)]; out=[]
for nm,q in S.items():
    G=[]
    for k in range(3): st,b=base[k]; G.append(np.stack([b+a[0]*st[0]+a[1]*st[1] for a in q],1).reshape(-1,3))
    z,kb=send(W+"/c2.webm",rgb(np.concatenate(G)),15); z=z[:,:3].reshape(3,n,3,3); s=slice(lo,lo+n); f=np.array([fit(z[k],r[s],c[s])[3:] for k in range(3)]); out.append((np.sqrt(((f-R)**2).mean()),nm,f,kb))
out.sort(key=lambda t:t[0]); print("corners named: 1 this place, 2 next row, 3 next row and column, 4 next column")
for d,nm,f,kb in out: print("%-14s apart %.3f levels   (%.0f kbit/s)"%(nm,d,kb), "Y shifts, charts 1 2 3:",f[:,:,0].ravel())
print("FEND Y shifts:",R[:,:,0].ravel())
