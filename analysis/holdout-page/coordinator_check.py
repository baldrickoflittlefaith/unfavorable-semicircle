"""Does each noise of HOLDOUT run on into the next letter's noise? A separate check, by linear prediction.   python -B coordinator_check.py WORK   (WORK: letters.npz, kinds.npz, key.npy from analysis/holdout-file/run.sh)
From the last samples of one noise a linear predictor, learnt from all noises, foretells the next 10 samples; from the first samples of the other noise the same is done backwards. The sum of the errors is the misfit of the join.
Rivals: starts inside the SAME second noise, 882 samples further each time. That is exactly 100 values of the 5,000-a-second row and 25 groups of four, so rivals share its clock, kind and loudness, and the clock alone cannot decide.
Mark, set before running: over the 26 pairs of neighbours the average share of rivals that fit as well is at most 0.35 (0.5 by luck; 26 averages of an even spread have a standard error of 0.057), and pairs two letters apart, and pairs in reverse order, stay between 0.36 and 0.64."""
import sys,numpy as np
W=sys.argv[1]+"/"; d=np.load(W+"letters.npz"); key=np.load(W+"key.npy",allow_pickle=True).item(); A=d["avg"].astype(float); pad=int(d["pad"]); pos=d["pos"]; n=len(A); lab=np.load(W+"kinds.npz")["lab"][:len(pos)]
D=np.diff(pos); ok=np.isfinite(D); a,c,D=lab[:-1][ok],lab[1:][ok],D[ok]; r=np.arange(len(D)); X=np.zeros((len(D)+1,2*n)); X[r,a]=1; X[r,n+c]+=1; X[r,n+a]-=1; X[-1,n:]=1
s=np.linalg.lstsq(X,np.r_[D,0],rcond=None)[0]; L=np.round(s[:n]).astype(int); B=np.array([int(round(pad-o+2.32)) for o in s[n:]]); I={key[g]:g for g in key if g<n}
N={k:A[g][B[g]+2:B[g]+L[g]-2] for k,g in I.items()}; P=48; gap=4        # two samples on each side of every cut are left out, so four are missing at a join
def learn(sig,back):
    G=np.zeros((P,P)); H=np.zeros((P,10))
    for x in sig:
        x=x[::-1] if back else x; T=np.lib.stride_tricks.sliding_window_view(x,P+gap+10)[::7]; u,v=T[:,:P],T[:,P+gap:]; G+=u.T@u; H+=u.T@v
    return np.linalg.solve(G+1e-4*np.trace(G)/P*np.eye(P),H)
F,R=learn(N.values(),0),learn(N.values(),1)
def miss(x,y): return ((x[-P:]@F-y[:10])**2).sum()+((y[:P][::-1]@R-x[-10:][::-1])**2).sum()
def share(p,q): x,y=N[p],N[q]; m=miss(x,y); o=np.array([miss(x,y[882*k:]) for k in range(1,49)]); return (o<=m).mean()
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def run(step,name):
    T=[(AL[i],AL[i+step]) for i in range(52) if 0<=i+step<52 and AL[i] in N and AL[i+step] in N]; v=np.array([share(*t) for t in T]); print("%-28s %d pairs, average share %.3f, no rival better in %d"%(name,len(T),v.mean(),(v==0).sum())); return T,v
T,v=run(1,"next letter"); print("   "+"  ".join("%s%s %.2f"%(*t,x) for t,x in zip(T,v)))
for st,nm in ((-1,"previous letter"),(2,"two letters on"),(-2,"two letters back"),(3,"three letters on")): run(st,nm)
