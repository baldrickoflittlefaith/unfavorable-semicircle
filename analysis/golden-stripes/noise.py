"Which X serves best, and do the holes repeat or follow anything?   python -B analysis/golden-stripes/noise.py PICS.npz"
from common import *
rng=np.random.default_rng(2); main=(Y<364)[:,None]&np.ones(len(XS),bool)
def lev(v): return np.clip(np.floor((v-128)/64+.5),0,2).astype(int)
def rule(M): a=lev(M[...,1]); u=lev(M[...,2]+(M[...,1]-M[...,0])/2)>0; return np.where(a==0,0,np.where(a==1,np.where(u,2,1),np.where(u,4,3)))
xs=1152-XS; M=D[Y][:,xs]; P=rule(M)
print("4a. X | colour of lit places right: alternate rows (both halves), blocks (both halves)")
for n,X in [("pixel",D[Y])]+[("smoothed, sd %g"%s,smooth(D[Y],s)) for s in (1,3,10,30)]+[("average of 3 rows",(D[Y-1]+D[Y]+D[Y+1])/3),("right half's average",np.repeat(D[Y][:,386:].mean(1)[:,None],769,1)),("row average",np.repeat(D[Y].mean(1)[:,None],769,1))]:
    p=rule(X[:,xs]); print("  ",n,"|",*["%.4f"%(p[m]==lab[m]).mean() for sp in SPL.values() for m in (main&(lab>0)&sp[:,None],main&(lab>0)&~sp[:,None])])
S=main&(P>0)&(lab>=0); H=((lab==0)&S)*1.; hr=[(NAMES[k],round(H[S&(P==k)].mean(),3),int((S&(P==k)).sum())) for k in range(1,5)]; print("4b. holes %d of %d places the rule lights; by colour"%(H.sum(),S.sum()),hr)
r=[H[i][S[i]].mean() for i in range(len(Y)) if S[i].sum()>150]; n=[S[i].sum() for i in range(len(Y)) if S[i].sum()>150]; p=H[S].mean(); print("   holes per row: %.3f to %.3f, spread %.4f; independent holes would spread %.4f"%(min(r),max(r),np.std(r),np.sqrt(p*(1-p)*np.mean(1/np.array(n)))))
def cen(A,S): m=(A*S).sum(1,keepdims=True)/np.maximum(S.sum(1,keepdims=True),1); return (A-m)*S
def co(a,b,sa,sb): s=sa&sb; return (a*b*s).sum()/np.sqrt(((a*s)**2).sum()*((b*s)**2).sum()+1e-9)
E_=(lab!=P)&S&(lab>0); hc=cen(H,S); W={"holes":(hc,S),"wrong colours":(cen(E_*1.,S&(lab>0)),S&(lab>0))}
for w,(a,s) in W.items():
    o=[]
    for d in range(1,21):
        v=co(a[d:],a[:-d],s[d:],s[:-d]); z=[co(a[d:],np.roll(a[:-d],k,1),s[d:],np.roll(s[:-d],k,1)) for k in rng.integers(3,188,500)] if d<=20 else 0; o.append((d,round(v,3),round(max(z),3)))
    print("  ",w,"against the row d stripes rows below: (d, likeness, best of 500 slides)",o,"| above all slides:",sum(x[1]>x[2] for x in o))
    print("     along the row, 1 to 6 places on:",[round(co(a[:,k:],a[:,:-k],s[:,k:],s[:,:-k]),3) for k in range(1,7)])
print("4c. holes against other pictures at the same place and mirrored; row averages off; best of 500 slides along")
def pic(k):
    A=Z[k].astype(float); return A if A.shape[:2]==(769,769) else None
B={}
for k in ("DUAL",): 
    for i,c in enumerate(("red","green","blue")): B["DUAL "+c+", mirrored"]=D[Y][:,xs,i]; B["DUAL "+c+", as it stands"]=D[Y][:,XS,i]
F=G.sum(2)>72
nb=sum(F[Y+dy][:,np.minimum(XS+dx,768)]*1. for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx); B["GOLDEN's first picture, lit places around"]=nb
g2=G.max(2); rnd=[("top left's second picture",(1,1)),("bottom left's",(387,1)),("bottom right's",(387,387))]
for n,(y0,x0) in rnd:
    v=np.zeros(S.shape); q=(g2[y0:y0+2*S.shape[0]:2,x0:x0+2*S.shape[1]:2]>24)*1.; e=min(len(q),86); off=86-0; v[:min(len(q),len(v))]=q[:len(v),:S.shape[1]]; B[n+" lit"]=v
print("   other 769-wide pictures held:",[k for k in Z.files if Z[k].shape[1]==769])
for n,b in B.items():
    bc=cen(b,S); v=co(hc,bc,S,S); z=[abs(co(hc,cen(np.roll(b,int(k),1),S),S,S)) for k in rng.integers(3,188,500)]; print("   %-45s %.3f (%.3f)%s"%(n,v,max(z)," ABOVE" if abs(v)>max(z) else ""))
