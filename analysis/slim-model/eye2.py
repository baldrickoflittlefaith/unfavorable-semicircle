"""Test 6, set after test 5: is SLIM's score for a sphere in a sphere more than its raggedness gives?   usage: eye2.py COLLECTION.pkl"""
import sys,pickle; sys.path.insert(0,"analysis/slim-model"); from eye import *; from geometry import euler
rng=np.random.default_rng(6); I=slim(); G=box(I); o=I.min(0)-2
sc=lambda O:np.minimum(np.minimum(O[:,0]/.5,O[:,1]/.4),O[:,2]/.35)
C=np.stack(np.meshgrid(*[np.arange(1,s-1.5,.5) for s in G.shape],indexing="ij"),-1).reshape(-1,3); O=scan(G,C,U); s=sc(O); c0=C[np.argmax(s)]; print("(b) every half box: best",round(s.max(),2),"at",c0+o); left=np.ones(len(C),bool)
for k in range(6): i=np.argmax(np.where(left,s,-1)); print("    centre",k+1,C[i]+o,"score %.2f"%s[i],"A B C",O[i,:3].round(2),"radii",O[i,3:6]); left&=np.linalg.norm(C-C[i],axis=1)>=5
D=np.stack(np.meshgrid(*[np.arange(-1,1.01,.25)]*3,indexing="ij"),-1).reshape(-1,3); real=sc(scan(G,c0+D,U)).max(); P=np.pad(G,12); w=np.rint(c0).astype(int)+12; g=np.argwhere(np.ones((11,)*3))-5; g=g[np.linalg.norm(g,axis=1)<4.75]
def st(p): B=P[tuple(slice(x-5,x+6) for x in p)].astype(int); return B[tuple((g+5).T)].sum(),sum(np.abs(np.diff(B,axis=a)).sum() for a in range(3))
m0=st(w); al=[p for p in np.argwhere(np.ones(np.array(P.shape)-12))+6 if np.linalg.norm(p-w)>=3]; al=[p for p in al if abs(st(p)[0]/m0[0]-1)<.25 and abs(st(p)[1]/m0[1]-1)<.25]; z=[]
for k in range(200):
    p=al[rng.integers(len(al))]; A=AXIS[rng.integers(48)].astype(int); Q=P.copy(); Q[tuple((w+g).T)]=P[tuple((p+g@A.T).T)]; z.append(sc(scan(Q,c0+12+D,U)).max())
z=np.array(z); print("(c) this place: points and squares",m0,"score %.2f; %d other places alike; with their inside put here: median %.2f, 95%% %.2f, best %.2f; three shares met by %.1f%%; SLIM higher than %.1f%%"%(real,len(al),*np.quantile(z,[.5,.95,1]),100*(z>=1).mean(),100*(z<real).mean()),flush=True)
out=[]; S=pickle.load(open(sys.argv[1],"rb")); h0=np.stack(np.meshgrid(*[np.arange(-25,26)]*3,indexing="ij"),-1).reshape(-1,3); seen=set()
for k in rng.permutation(len(S)):
    m=S[k]; sv=(2711/m["vol"])**(1/3)*m["n"]
    if m["fill"]=="points" or m["name"] in seen or sv>48: continue
    H=grid(m); i=np.floor(h0/sv*m["n"]+(m["N"]-1)/2+.5).astype(int); ok=((i>=0)&(i<m["N"])).all(1); q=h0[ok]; J=q[H[tuple(i[ok].T)]>0]
    if len(J)<1500: continue
    r=squares(J)/len(J)**(2/3)
    if not 18<=r<=32 or not 30<=euler(J)[0]<=120: continue
    seen.add(m["name"]); out.append((look(J)["strict"],m["name"]))
    if len(out)==150: break
v=np.array([x[0] for x in out]); print("(a)",len(v),"models as pierced as SLIM: median %.2f, 95%% %.2f, best %.2f; three shares met by %d (%.1f%%); SLIM 1.19 is higher than %.1f%%"%(*np.quantile(v,[.5,.95,1]),(v>=1).sum(),100*(v>=1).mean(),100*(v<1.19).mean())); print("    highest:",[(round(a,2),b[-45:]) for a,b in sorted(out,reverse=True)[:10]])
