"""1a: the letter of each clip of 10 April against the first 200 numbers of its known start.  1b: first channel, the dot's place against the starts that the title leaves.
Use: python3 -B t1ab.py > t1ab.txt   (from the project folder)"""
import csv,sys,numpy as np; sys.path.insert(0,"analysis/mnat-round3"); from net import *
g=np.random.default_rng(3); A,B,bad=coefs(200); print("linear, failures",bad)
def starts(n): lo=-(-n*M//1000000); hi=-(-(n+1)*M//1000000); return np.arange(lo,hi,dtype=np.int64)
def inv(k): return pow(int(A[k]),-1,M)
R=list(csv.DictReader(open("analysis/mnat-repo/first/april-10-cells.tsv"),delimiter="\t")); S=[];L=[]
for r in R:                                              # start = clock + 148804013, known to a few ms by the moment; take the start that gives the title and lies nearest
    h=r["moment_from_the_title_UTC"].split(":")
    if len(h)!=3: continue
    ms=1460246400000+int(round((int(h[0])*3600+int(h[1])*60+float(h[2]))*1000)); c=((starts(int(r["title"]))-B[0])%M).astype(object)*inv(0)%M
    d=np.array([min((int(x)-ms-148804013)%M,(ms+148804013-int(x))%M) for x in c]); j=d.argmin()
    if d[j]<10: S.append(int(c[j])); L.append(r["character"])
S=np.array(S,dtype=object); L=np.array(L); print("1a: starts known for",len(S),"clips")
same=L[:,None]==L[None]; iu=np.triu_indices(len(L),1); same=same[iu]; p=same.mean(); best=[]
for q in (36,37):
    for k in range(200):
        b=((A[k].item()*S+B[k].item())%M*q//M).astype(int); e=(b[:,None]==b[None])[iu]; best.append(((same[e].sum()-p*e.sum())/np.sqrt(e.sum()*p*(1-p)),q,k+1))
best.sort(reverse=True); print("   highest of 400:",[(round(float(x[0]),1),x[1],x[2]) for x in best[:4]])
z=np.load("analysis/layout/tab.npz"); ok=(z["season"]<26)&(z["depth"]>12)&(z["num"]>=0)&(z["num"]<1000000); num=z["num"][ok]; dx=z["dx"][ok]; dy=z["dy"][ok]; print("1b: videos",ok.sum())
import ctypes; so=ctypes.CDLL(sys.argv[1]); K=60; N=int(sys.argv[2]); P=np.ctypeslib.ndpointer
so.score.argtypes=[ctypes.c_int,P(np.int64),P(np.int64),P(np.int64),P(np.int64),P(np.int64),ctypes.c_int,ctypes.c_int64,P(np.float64),P(np.float64)]
def score(num,dx,dy,kt):                                   # for each kx, ky: starts that give the dot's place, minus chance, in standard errors from the scatter between videos
    T=np.zeros((K,K)); V=np.zeros((K,K)); n=len(num); so.score(n,num,dx,dy,A.copy(),B.copy(),kt,inv(kt),T,V)
    m=M/1e6/2500; Z=(T-n*m)/np.sqrt(np.maximum(V-T*T/n,n*m*.5)); Z[np.eye(K,dtype=bool)]=0; return Z
num,dx,dy=(v.astype(np.int64) for v in (num,dx,dy)); sel=np.sort(g.permutation(len(num))[:N])
def show(Z): o=np.argsort(-Z.ravel())[:2]; return [(round(float(Z.ravel()[i]),1),int(i//K+1),int(i%K+1)) for i in o]
s=g.integers(0,M,len(sel)).astype(object); pn=num[sel].copy(); px=dx[sel].copy(); py=dy[sel].copy(); f=np.arange(len(sel))%10==0
u=lambda k:np.array([(A[k].item()*int(v)+B[k].item())%M for v in s],dtype=object); a=(u(2)*1000000//M).astype(np.int64); pn[f]=a[f]; px[f]=(u(4)*50//M).astype(np.int64)[f]; py[f]=(u(5)*50//M).astype(np.int64)[f]
print("   planted, 1 in 10 of",len(sel),": title 3rd, column 5th, row 6th:",show(score(pn,px,py,2)),flush=True)
top=[]; al=[]
for kt in range(K):
    Z=score(num[sel],dx[sel],dy[sel],kt); al.append(Z[~np.eye(K,dtype=bool)]); top+=[(x[0],kt+1,x[1],x[2]) for x in show(Z)]
al=np.concatenate(al); top.sort(reverse=True); print("   real,",len(sel),"videos,",len(al),"orders: spread",round(float(al.std()),2),"highest",top[:5],"; luck reaches about",round(float(np.sqrt(2*np.log(len(al)))),1))
