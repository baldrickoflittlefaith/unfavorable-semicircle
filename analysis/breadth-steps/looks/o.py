import numpy as np,sys
BP,BS=sys.argv[1]+"/bp",sys.argv[1]+"/bs"; sys.argv=["",BP,BS]; sys.path[:0]=["analysis/breadth-steps","analysis/breadth-model"]; import path as P
END=[4532,4918,5289,5693,6088,6431,6835,7241,7618,7997,8377,8789,9152,9524,9910,10259,10614]; Q=P.places(); I=[];C=[];Pl=[];M=[];J=[]
for k in range(16):
    X,Y=Q[1:,k],Q[1:,(k+1)%16]; w=[i for i in range(END[k],END[k+1]) if P.inner[i]]
    for h,i in enumerate(w):
        r=P.r[i]; f=lambda A,B:r[0]**2*(2-2*A@P.U[i,0])+r[1]**2*(2-2*B@P.U[i,1]); m=np.minimum(f(X,Y),f(Y,X)); j,c=np.nonzero(m<2.2**2)
        I.append(np.full(len(j),i));C.append(c);J.append(j+1);Pl.append(np.full(len(j),(h+.5)/len(w)));M.append(m[j,c])
I,C,J,Pl,M=map(np.concatenate,(I,C,J,Pl,M)); np.savez(BS+"/dc.npz",I=I,C=C,J=J,Pl=Pl,M=M)
g=np.linspace(0,1,201); mu=np.zeros(386); H=np.zeros(386); L=np.exp(-M/(2*.6**2))
den=np.bincount(I,L,len(P.F))
def peaks(w):
    for c in range(386):
        x=Pl[C==c]; y=w[C==c]; d=(y[None]*np.exp(-(g[:,None]-x)**2/(2*.012**2))).sum(1); b=y.sum()*.012*2.5; o=d.argmax(); mu[c]=g[o]; H[c]=d[o]-b
w=L/den[I]
for it in range(25):
    peaks(w); pr=L*(.002+np.exp(-(Pl-mu[C])**2/(2*.015**2)))*np.maximum(H[C],.05); w=pr/np.bincount(I,pr,len(P.F))[I]
n=np.bincount(C,w,386); print("counts sorted",np.sort(n).round(1).tolist()); ok=n>12; o=np.flatnonzero(ok)[np.argsort(mu[ok])]; print(len(o)); print([(int(c),round(float(mu[c]),3),round(float(n[c]))) for c in o])
top=np.zeros(len(P.F)); np.maximum.at(top,I,w); near=np.abs(Pl-mu[C])<.05; gd=np.bincount(I,w*near*ok[C],len(P.F)); ii=np.unique(I); print("share explained",(gd[ii]>.5).mean(), "of edges in stretches",sum(P.inner[4532:10614]))
np.save(BS+"/order.npy",o); e0=P.e0; print("cube edges with both in",sum(ok[a] and ok[b] for a,b in e0))
np.savez(BS+"/mu.npz",o=o,mu=mu,n=n)
