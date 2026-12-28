"""⊕BELT 0 left, 278.30 to 278.80 s, rows of 8 values at 9,127.7 a second: the moving places. python -B belt0_rows.py"""
from values import *
x=decode(path("BE0"))[0][int(277.5*SR):int(280*SR)].astype(float); R=9127.7/8; n=int(.5*R); A=read(x,SR,32*R,.8,n*32,9000).reshape(n,32); s=A[20:150].std(0); print("spread of the 32 places",np.round(s/s.max(),2)); p=int(np.argmax(s[:16]+s[16:])); j=[(p+q)%32 for q in (6,7,8,9,10,22,23,24,25,26)]; b=np.median(A[:,j],1); V=np.stack([A[:,p]-b,A[:,p+16]-b],1); V/=abs(V).max(); print("places",p,p+16,"second of row 0:",278.3)
for a in range(0,n,8): print("%3d %.3f "%(a,278.3+a/R)," ".join("%+.2f/%+.2f"%tuple(v) for v in V[a:a+8]))
